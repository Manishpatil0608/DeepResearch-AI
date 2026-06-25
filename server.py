import asyncio
import logging
import os
import time
import uuid
from contextvars import ContextVar
from pathlib import Path
from typing import List, Dict, Any, Optional

from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from src.graph import run_research
from src.utils.exports import ReportExporter
from src.callbacks import progress_callback, ProgressUpdate, ResearchStage

# Set up logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("server")

app = FastAPI(title="Deep Research Agent API", version="RC1")

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all during local development for reliability
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory database of research jobs
# Format:
# {
#     job_id: {
#         "status": str,
#         "progress": int,
#         "current_stage": str,
#         "logs": List[str],
#         "results": Optional[Dict[str, Any]],
#         "error": Optional[str],
#         "start_time": float
#     }
# }
jobs: Dict[str, Dict[str, Any]] = {}

# Context variable to track the job ID active in the current asyncio task context
current_job_id_var: ContextVar[Optional[str]] = ContextVar("current_job_id", default=None)


def global_progress_listener(update: ProgressUpdate):
    """Listens to progress updates and updates the in-memory job store."""
    job_id = current_job_id_var.get()
    if not job_id:
        # Not run within a tracked job context
        return
        
    if job_id not in jobs:
        logger.warning(f"Received progress update for unknown job {job_id}")
        return

    job = jobs[job_id]
    stage_val = update.stage.value
    message = update.message
    
    # Add to logs
    job["logs"].append(message)
    
    # Update progress percentage if provided
    if update.progress_pct is not None:
        job["progress"] = int(update.progress_pct)
        
    # Map ResearchStage values to the requested stages:
    # planning, search, synthesize, write, export, completed, failed
    if stage_val == "planning":
        job["current_stage"] = "planning"
        job["status"] = "planning"
        job["progress"] = max(job["progress"], 10)
    elif stage_val in ("searching", "extracting"):
        job["current_stage"] = "search"
        job["status"] = "search"
        job["progress"] = max(job["progress"], 35)
    elif stage_val == "synthesizing":
        job["current_stage"] = "synthesize"
        job["status"] = "synthesize"
        job["progress"] = max(job["progress"], 60)
    elif stage_val == "writing":
        job["current_stage"] = "write"
        job["status"] = "write"
        job["progress"] = max(job["progress"], 85)
    elif stage_val == "complete":
        job["current_stage"] = "completed"
        job["status"] = "completed"
        job["progress"] = 100
    elif stage_val == "error":
        job["current_stage"] = "failed"
        job["status"] = "failed"


# Register the callback listener
progress_callback.register(global_progress_listener)


class ResearchRequest(BaseModel):
    topic: str
    mode: str = "balanced"
    report_mode: str = "template"
    formats: List[str] = ["pdf", "html", "markdown"]


async def run_research_background(job_id: str, topic: str, mode: str):
    """Executes the research engine in the background."""
    current_job_id_var.set(job_id)
    jobs[job_id]["start_time"] = time.time()
    
    try:
        logger.info(f"Starting async research for job {job_id} on: {topic} in {mode} mode")
        
        # Invoke the LangGraph workflow
        state = await run_research(topic, mode=mode)
        
        # Check for error returned in state
        error = getattr(state, "error", None) or (state.get("error") if isinstance(state, dict) else None)
        if error:
            jobs[job_id]["status"] = "failed"
            jobs[job_id]["current_stage"] = "failed"
            jobs[job_id]["error"] = error
            jobs[job_id]["logs"].append(f"Error: {error}")
            return
            
        report = getattr(state, "final_report", None) or (state.get("final_report") if isinstance(state, dict) else None)
        if not report:
            jobs[job_id]["status"] = "failed"
            jobs[job_id]["current_stage"] = "failed"
            jobs[job_id]["error"] = "No report content generated"
            jobs[job_id]["logs"].append("Error: No report content generated.")
            return

        # Export phase
        jobs[job_id]["current_stage"] = "export"
        jobs[job_id]["status"] = "export"
        jobs[job_id]["progress"] = 95
        jobs[job_id]["logs"].append("Exporting report files...")
        
        job_dir = Path(".cache") / "jobs" / job_id
        job_dir.mkdir(parents=True, exist_ok=True)
        
        exporter = ReportExporter()
        
        exporter.export(report, str(job_dir / "report.md"), "markdown")
        exporter.export(report, str(job_dir / "report.html"), "html")
        
        try:
            exporter.export(report, str(job_dir / "report.pdf"), "pdf")
        except Exception as pdf_err:
            logger.warning(f"PDF generation failed: {pdf_err}")
            jobs[job_id]["logs"].append(f"Warning: PDF generation failed: {pdf_err}")
            
        duration = time.time() - jobs[job_id]["start_time"]
        
        # Extract findings
        raw_findings = getattr(state, "key_findings", []) or (state.get("key_findings") if isinstance(state, dict) else [])
        findings = []
        for idx, f in enumerate(raw_findings, 1):
            if isinstance(f, dict):
                findings.append({
                    "finding": f.get("finding", ""),
                    "source": f.get("source", "Web Source"),
                    "citation": f.get("citation", f"[{idx}]"),
                    "url": f.get("url", "")
                })
            else:
                findings.append({
                    "finding": str(f),
                    "source": "Web Source",
                    "citation": f"[{idx}]",
                    "url": ""
                })
                
        # Extract sources
        raw_sources = getattr(state, "search_results", []) or (state.get("search_results") if isinstance(state, dict) else [])
        credibility_scores = getattr(state, "credibility_scores", {}) or (state.get("credibility_scores") if isinstance(state, dict) else {})
        sources = []
        for r in raw_sources:
            url = getattr(r, "url", "")
            score_data = credibility_scores.get(url, 85)
            if not isinstance(score_data, dict):
                try:
                    val = int(score_data)
                except (ValueError, TypeError):
                    val = 85
                score_data = {
                    "score": val,
                    "factors": ["Default assessed credibility"],
                    "level": "high" if val >= 70 else "medium" if val >= 40 else "low"
                }
            sources.append({
                "query": getattr(r, "query", ""),
                "title": getattr(r, "title", "Untitled Source"),
                "url": url,
                "snippet": getattr(r, "snippet", "") or getattr(r, "content", "")[:200] or "",
                "credibilityScore": score_data
            })
            
        plan_duration = getattr(state, "plan_duration", 0.0) or (state.get("plan_duration") if isinstance(state, dict) else 0.0)
        search_duration = getattr(state, "search_duration", 0.0) or (state.get("search_duration") if isinstance(state, dict) else 0.0)
        synthesize_duration = getattr(state, "synthesize_duration", 0.0) or (state.get("synthesize_duration") if isinstance(state, dict) else 0.0)
        write_duration = getattr(state, "write_duration", 0.0) or (state.get("write_duration") if isinstance(state, dict) else 0.0)
        
        # Populate results
        jobs[job_id]["results"] = {
            "report_content": report,
            "findings": findings,
            "sources": sources,
            "metrics": {
                "runtime": duration,
                "sourcesCount": len(sources),
                "findingsCount": len(findings),
                "citationsCount": len(findings),
                "planDuration": plan_duration,
                "searchDuration": search_duration,
                "synthesizeDuration": synthesize_duration,
                "writeDuration": write_duration
            }
        }
        
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["current_stage"] = "completed"
        jobs[job_id]["progress"] = 100
        jobs[job_id]["logs"].append("Research completed successfully!")
        logger.info(f"Research job {job_id} completed successfully in {duration:.2f} seconds.")
        
    except Exception as e:
        logger.exception(f"Unhandled exception during job {job_id} execution")
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["current_stage"] = "failed"
        jobs[job_id]["error"] = str(e)
        jobs[job_id]["logs"].append(f"Fatal error: {e}")


@app.get("/api/health")
def health():
    return {"status": "ok", "version": "RC1"}


@app.post("/api/research")
def research(request: ResearchRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    
    # Initialize state in-memory
    jobs[job_id] = {
        "status": "planning",
        "progress": 5,
        "current_stage": "planning",
        "logs": [f"Submitting research job {job_id} for topic: {request.topic}"],
        "results": None,
        "error": None,
        "start_time": time.time()
    }
    
    # Enqueue background execution task
    background_tasks.add_task(
        run_research_background, 
        job_id=job_id, 
        topic=request.topic, 
        mode=request.mode
    )
    
    return {"job_id": job_id, "status": "started"}


@app.get("/api/status/{job_id}")
def status(job_id: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
        
    job = jobs[job_id]
    return {
        "job_id": job_id,
        "status": job["status"],
        "progress": job["progress"],
        "current_stage": job["current_stage"],
        "logs": job["logs"]
    }


@app.get("/api/report/{job_id}")
def report(job_id: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
        
    job = jobs[job_id]
    if job["status"] != "completed":
        raise HTTPException(status_code=400, detail="Job is not completed yet")
        
    return job["results"]


@app.get("/api/download/{job_id}/{format}")
def download(job_id: str, format: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
        
    job = jobs[job_id]
    if job["status"] != "completed":
        raise HTTPException(status_code=400, detail="Job is not completed yet")
        
    fmt = format.lower()
    if fmt == "markdown":
        fmt = "md"
        
    if fmt not in ("pdf", "html", "md"):
        raise HTTPException(status_code=400, detail="Unsupported download format. Use pdf, html, or markdown")
        
    file_path = Path(".cache") / "jobs" / job_id / f"report.{fmt}"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Generated report.{fmt} not found on disk")
        
    media_types = {
        "pdf": "application/pdf",
        "html": "text/html",
        "md": "text/markdown"
    }
    
    return FileResponse(
        path=str(file_path),
        filename=f"report_{job_id[:8]}.{fmt}",
        media_type=media_types[fmt]
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)

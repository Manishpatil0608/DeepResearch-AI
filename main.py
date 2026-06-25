import argparse
import asyncio
import logging
import sys
import time
from pathlib import Path
from src.graph import run_research, get_checkpoint_path
from src.utils.exports import ReportExporter
from src.config import config

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')
if sys.stderr.encoding != 'utf-8':
    sys.stderr.reconfigure(encoding='utf-8')

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

async def validate_startup_cli():
    """Verify system requirements before starting the CLI execution."""
    errors = []
    
    # 1. Ollama reachable
    if config.llm_provider == "ollama":
        import httpx
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                res = await client.get("http://127.0.0.1:11434/api/tags")
                if res.status_code != 200:
                    errors.append(f"Ollama returned status code {res.status_code}")
                else:
                    logger.info("Preloading llama3:latest model...")
                    preload_res = await client.post("http://127.0.0.1:11434/api/chat", json={
                        "model": "llama3:latest",
                        "messages": []
                    })
                    if preload_res.status_code == 200:
                        logger.info("llama3:latest model preloaded successfully.")
                    else:
                        logger.warning(f"Failed to preload model: status code {preload_res.status_code}")
        except Exception as e:
            errors.append(f"Ollama server is unreachable at http://127.0.0.1:11434. Error: {e}")
            
    # 2. Tavily key valid
    if config.search_provider == "tavily":
        if not config.tavily_api_key:
            errors.append("Tavily API key is missing. Please set TAVILY_API_KEY.")
        elif not config.tavily_api_key.startswith("tvly-"):
            errors.append("Tavily API key is invalid (does not start with 'tvly-').")
        else:
            import httpx
            try:
                async with httpx.AsyncClient(timeout=5.0) as client:
                    res = await client.post("https://api.tavily.com/search", json={
                        "api_key": config.tavily_api_key,
                        "query": "ping",
                        "max_results": 1
                    })
                    if res.status_code != 200:
                        errors.append(f"Tavily API key validation failed (status {res.status_code}): {res.text}")
            except Exception as e:
                logger.warning(f"Tavily validation check failed to connect: {e}")
                
    # 3. PDF exporter available
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate
    except ImportError:
        errors.append("PDF Exporter (reportlab) is not installed or available.")
        
    # 4. Database writable & Checkpoint database available
    db_path = get_checkpoint_path()
    try:
        import sqlite3
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS startup_test (id INTEGER PRIMARY KEY);")
        cursor.execute("DROP TABLE startup_test;")
        conn.commit()
        conn.close()
    except Exception as e:
        errors.append(f"Checkpoint database at {db_path} is not writable or available: {e}")
        
    if errors:
        print("\n=== STARTUP VALIDATION FAILED ===")
        for err in errors:
            print(f"❌ {err}")
        print("=================================\n")
        sys.exit(1)

async def main_async(topic: str, output_format: str, mode: str):
    """Core async execution block for the CLI."""
    await validate_startup_cli()
    
    logger.info(f"Starting research on: {topic} in {mode} mode")
    logger.info(f"Using Provider: {config.llm_provider}")
    
    t_pipeline_start = time.time()
    try:
        state = await run_research(topic, mode=mode)
        
        # Handle dicts or objects depending on graph output parsing
        error = getattr(state, "error", None) or (state.get("error") if isinstance(state, dict) else None)
        if error:
            logger.error(f"Research failed: {error}")
            return
            
        report = getattr(state, "final_report", None) or (state.get("final_report") if isinstance(state, dict) else None)
        if not report:
            logger.warning("Workflow completed but no final report was generated.")
            return
            
        export_start = time.time()
        exporter = ReportExporter()
        
        # Export all three formats automatically
        import os
        exporter.export(report, "report.md", "markdown")
        exporter.export(report, ".cache/report.md", "markdown")
        exporter.export(report, "report.html", "html")
        exporter.export(report, ".cache/report.html", "html")
        
        pdf_start = time.time()
        exporter.export(report, "report.pdf", "pdf")
        exporter.export(report, ".cache/report.pdf", "pdf")
        pdf_dur = time.time() - pdf_start
        print(f"[PDF] completed in {pdf_dur:.2f} sec")
        
        # Verify files
        md_ok = "Fail"
        html_ok = "Fail"
        pdf_ok = "Fail"
        status_ok = "Fail"
        
        if os.path.exists("report.md") and os.path.getsize("report.md") > 0:
            md_ok = f"Exists ({os.path.getsize('report.md')} bytes)"
        if os.path.exists("report.html") and os.path.getsize("report.html") > 0:
            html_ok = f"Exists ({os.path.getsize('report.html')} bytes)"
        if os.path.exists("report.pdf") and os.path.getsize("report.pdf") > 0:
            pdf_ok = f"Exists ({os.path.getsize('report.pdf')} bytes)"
            
        if "Exists" in md_ok and "Exists" in html_ok and "Exists" in pdf_ok:
            status_ok = "Success"
            
        logger.info("Research complete. Report exported to report.md, report.html, and report.pdf")
        
        export_dur = time.time() - export_start
        total_duration = time.time() - t_pipeline_start
        
        # Retrieve state durations
        def get_state_field(state_obj, field_name, default_val):
            if isinstance(state_obj, dict):
                return state_obj.get(field_name, default_val)
            return getattr(state_obj, field_name, default_val)

        plan_duration = get_state_field(state, "plan_duration", 0.0)
        search_duration = get_state_field(state, "search_duration", 0.0)
        synthesize_duration = get_state_field(state, "synthesize_duration", 0.0)
        write_duration = get_state_field(state, "write_duration", 0.0)
        
        # Output PIPELINE_METRICS
        print("[PIPELINE_METRICS]")
        print(f"PLAN: {plan_duration:.2f} sec")
        print(f"SEARCH: {search_duration:.2f} sec")
        print(f"SYNTHESIZE: {synthesize_duration:.2f} sec")
        print(f"WRITE: {write_duration:.2f} sec")
        print(f"EXPORT: {export_dur:.2f} sec")
        print(f"TOTAL: {total_duration:.2f} sec")
        print()
        
        # Output EXPORT_METRICS
        print("[EXPORT_METRICS]")
        print(f"Markdown: {md_ok}")
        print(f"HTML: {html_ok}")
        print(f"PDF: {pdf_ok}")
        print(f"Status: {status_ok}")
        print()
        
        # Additional metrics counts
        report_sections = get_state_field(state, "report_sections", [])
        sections_generated = len(report_sections)
        writer_regenerations = get_state_field(state, "writer_regenerations", 0)
        
        key_findings = get_state_field(state, "key_findings", [])
        total_findings = len(key_findings)
        
        search_results = get_state_field(state, "search_results", [])
        total_sources = len({r.url for r in search_results}) if hasattr(search_results, '__iter__') else 0
        
        llm_calls = get_state_field(state, "llm_calls", 0)
        
        print(f"Sections Generated: {sections_generated}")
        print(f"Writer Regenerations: {writer_regenerations}")
        print(f"Total Findings: {total_findings}")
        print(f"Total Sources: {total_sources}")
        print(f"Total LLM Calls: {llm_calls}")
        print()
        
        # Output RC_BENCHMARK
        print("[RC_BENCHMARK]")
        print(f"Topic: {topic}")
        print(f"Mode: {mode}")
        print(f"Runtime: {total_duration:.2f} sec")
        print(f"Sources: {total_sources}")
        print(f"Findings: {total_findings}")
        print(f"Status: {status_ok}")
        
    except Exception as e:
        logger.error(f"An unexpected error occurred during execution: {e}")

def main():
    """CLI Entry Point / Server Launcher."""
    parser = argparse.ArgumentParser(description="Deep Research Agent CLI / Server")
    parser.add_argument("topic", type=str, nargs="?", help="The topic to research")
    parser.add_argument("--format", type=str, default="markdown", choices=["markdown", "html", "txt", "pdf", "all"], help="Output format")
    parser.add_argument("--mode", type=str, default="balanced", choices=["fast", "balanced", "deep"], help="Research depth mode")
    parser.add_argument("--server", action="store_true", help="Start the FastAPI server")
    
    args = parser.parse_args()
    
    if args.server or not args.topic:
        print("Starting FastAPI server on http://127.0.0.1:8000 ...")
        import uvicorn
        uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
        return
        
    topic = args.topic
    if not topic.strip():
        print("Topic cannot be empty. Exiting.")
        return
        
    asyncio.run(main_async(topic, args.format, args.mode))

if __name__ == "__main__":
    main()

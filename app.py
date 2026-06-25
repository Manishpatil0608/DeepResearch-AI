import os
import time
import asyncio
import re
import chainlit as cl
from chainlit.input_widget import Select
from pathlib import Path
from typing import Dict, Any, List

from src.graph import run_research_with_persistence, get_checkpoint_path
from src.state import ResearchState
from src.callbacks import progress_callback, ResearchStage, ProgressUpdate
from src.utils.history import ResearchHistory
from src.utils.exports import ReportExporter
from src.config import config
import logging

logger = logging.getLogger(__name__)

history_mgr = ResearchHistory()
exporter = ReportExporter()

async def validate_startup():
    """Startup validation to verify environmental requirements before research begins."""
    errors = []
    
    # 1. Ollama reachable
    if config.llm_provider == "ollama":
        import httpx
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                res = await client.get("http://127.0.0.1:11434/api/tags")
                if res.status_code != 200:
                    errors.append(f"Ollama returned status code {res.status_code}")
        except Exception as e:
            errors.append(f"Ollama server is unreachable at http://127.0.0.1:11434. Error: {e}")
            
    # 2. Tavily key valid
    if config.search_provider == "tavily":
        if not config.tavily_api_key:
            errors.append("Tavily API key is missing. Please set TAVILY_API_KEY.")
        elif not config.tavily_api_key.startswith("tvly-"):
            errors.append("Tavily API key is invalid (does not start with 'tvly-').")
        else:
            # Quick check if reachable/valid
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
                # If network timeout, don't fail key check immediately, just log warning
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
        raise ValueError("\n".join([f"❌ {err}" for err in errors]))

class EnhancedProgressDisplay:
    """Manages the real-time research progress dashboard and heartbeat keep-alives in Chainlit UI."""
    def __init__(self, topic: str, mode: str):
        self.topic = topic
        self.mode = mode
        self.status_msg = None
        self.checklist_msg = None
        self.stage = ResearchStage.INITIALIZING
        self.start_time = time.time()
        self.last_update_msg = "Initializing..."
        self.active = True
        self.pdf_done = False
        self.completed_stages_count = 0

    def get_checklist_markdown(self) -> str:
        # Map ResearchStage to checkbox stages
        stages = [
            (ResearchStage.PLANNING, "Planning"),
            (ResearchStage.SEARCHING, "Search"),
            (ResearchStage.EXTRACTING, "Extraction"),
            (ResearchStage.SYNTHESIZING, "Synthesis"),
            (ResearchStage.WRITING, "Writing Report"),
            (ResearchStage.COMPLETE, "PDF Export")
        ]
        
        current_idx = -1
        for i, (stg, name) in enumerate(stages):
            if self.stage == stg:
                current_idx = i
                break
        if self.stage == ResearchStage.COMPLETE:
            current_idx = 5
            
        checklist_lines = []
        for i, (stg, name) in enumerate(stages):
            if i < current_idx:
                checklist_lines.append(f"✓ {name}")
            elif i == current_idx:
                if self.stage == ResearchStage.COMPLETE and self.pdf_done:
                    checklist_lines.append(f"✓ {name}")
                else:
                    checklist_lines.append(f"🔄 {name}")
            else:
                checklist_lines.append(f"⏳ {name}")
                
        self.completed_stages_count = current_idx if not self.pdf_done else 6
        if self.completed_stages_count < 0:
            self.completed_stages_count = 0
            
        elapsed = int(time.time() - self.start_time)
        
        md = f"""## 📊 Research Progress Dashboard

* **Research Topic:** {self.topic}
* **Research Mode:** {self.mode.upper()}
* **Elapsed Time:** {elapsed} seconds
* **Current Stage:** {self.stage.value.upper()}
* **Completed Stages:** {self.completed_stages_count}/6

### Checklist
{chr(10).join(checklist_lines)}
"""
        return md

    async def update(self, update: ProgressUpdate):
        self.stage = update.stage
        self.last_update_msg = update.message
        await self.refresh_ui()

    async def refresh_ui(self):
        try:
            checklist_content = self.get_checklist_markdown()
            elapsed = int(time.time() - self.start_time)
            
            # Match user requested messages
            if self.stage == ResearchStage.INITIALIZING:
                status_text = f"Initializing research ({elapsed}s)..."
            elif self.stage == ResearchStage.PLANNING:
                status_text = f"Planning research ({elapsed}s)..."
            elif self.stage == ResearchStage.SEARCHING:
                status_text = f"Searching sources ({elapsed}s)..."
            elif self.stage == ResearchStage.EXTRACTING:
                status_text = f"Extracting webpage content ({elapsed}s)..."
            elif self.stage == ResearchStage.SYNTHESIZING:
                status_text = f"Synthesizing findings ({elapsed}s)..."
            elif self.stage == ResearchStage.WRITING:
                status_text = f"Writing report: {self.last_update_msg} ({elapsed}s)..."
            elif self.stage == ResearchStage.COMPLETE:
                status_text = f"Generating PDF ({elapsed}s)..."
            else:
                status_text = f"Processing: {self.last_update_msg} ({elapsed}s)..."
                
            if not self.checklist_msg:
                self.checklist_msg = cl.Message(content=checklist_content)
                await self.checklist_msg.send()
            else:
                self.checklist_msg.content = checklist_content
                await self.checklist_msg.update()
                
            if not self.status_msg:
                self.status_msg = cl.Message(content=status_text)
                await self.status_msg.send()
            else:
                self.status_msg.content = status_text
                await self.status_msg.update()
                
        except Exception as e:
            # Handle websocket disconnections gracefully to avoid aborting research
            logger.warning(f"Websocket disconnected. Research still running on server. Reconnect to resume progress. Detail: {e}")

    async def keep_alive_loop(self):
        """Heartbeat update every 5 seconds to prevent WebSocket timeout and keep user updated."""
        while self.active:
            await asyncio.sleep(5)
            if self.active:
                await self.refresh_ui()

async def run_research_with_updates(topic: str, thread_id: str, mode: str) -> ResearchState:
    """Runs the LangGraph orchestrator while binding progress updates to UI and sending heartbeats."""
    display = EnhancedProgressDisplay(topic, mode)
    cl.user_session.set("progress_display", display)
    
    async def ui_callback(update: ProgressUpdate):
        await display.update(update)
        
    progress_callback.register_async(ui_callback)
    heartbeat_task = asyncio.create_task(display.keep_alive_loop())
    
    try:
        res = await run_research_with_persistence(topic, thread_id, mode)
        # LangGraph may return dict depending on version/compilation
        state_dict = res if isinstance(res, dict) else res.dict()
        return ResearchState(**state_dict) if isinstance(res, dict) else res
    finally:
        display.active = False
        heartbeat_task.cancel()
        progress_callback.unregister(ui_callback)

def generate_report_preview(report: str, state_dict: Dict) -> str:
    """Extract summary, snippet, and counts for preview pane."""
    # 1. First 500 words
    words = report.split()
    first_500 = " ".join(words[:500]) + ("..." if len(words) > 500 else "")
    
    # 2. Executive Summary (grab introductory text before the first section or early paragraphs)
    summary_match = re.search(r'(?:##|#)\s+(?:Executive Summary|Introduction|Section 1:[^\n]*)\n+(.*?)(?=\n+(?:##|#)|\Z)', report, re.DOTALL | re.IGNORECASE)
    if summary_match and summary_match.group(1).strip():
        exec_summary = summary_match.group(1).strip()[:1000]
    else:
        paragraphs = [p.strip() for p in report.split("\n\n") if p.strip()]
        exec_summary = "\n\n".join(paragraphs[:2])[:1000]
        
    if len(exec_summary) >= 1000:
        exec_summary += "..."
        
    # 3. Citation count
    citations = set(re.findall(r'\[\d+\]', report))
    citation_count = len(citations)
    
    # 4. Source count
    sources = state_dict.get("search_results", [])
    source_count = len(sources)
    
    preview_md = f"""## 📄 Report Preview

### Executive Summary
{exec_summary}

---

### Snippet (First 500 Words)
{first_500}

---

### 📊 Report Metrics
* **Citation Count:** {citation_count} unique citations
* **Source Count:** {source_count} verified sources
"""
    return preview_md

@cl.on_chat_start
async def start():
    """Initializes the UI on application start."""
    settings = await cl.ChatSettings([
        Select(
            id="ResearchMode",
            label="Research Depth",
            values=["fast", "balanced", "deep"],
            initial_index=1,
        )
    ]).send()
    cl.user_session.set("settings", settings)
    
    await cl.Message(content="Welcome to the **Deep Research Agent v2.1**. Please set your research depth in the Chat Settings pane, and enter your topic below.").send()
    
    actions = [
        cl.Action(name="history", payload={}, label="Show History", tooltip="Show History"),
        cl.Action(name="settings", payload={}, label="Show Settings", tooltip="Show Settings")
    ]
    await cl.Message(content="Options:", actions=actions).send()

@cl.on_chat_resume
async def resume(thread: Dict):
    """Resume session and refresh dashboard if websocket reconnects."""
    await cl.Message(content="Welcome back! Reconnecting to your active research session...").send()
    display = cl.user_session.get("progress_display")
    if display:
        await display.refresh_ui()

@cl.on_settings_update
async def setup_agent(settings):
    cl.user_session.set("settings", settings)
    await cl.Message(content=f"Research depth set to: **{settings.get('ResearchMode')}**").send()

@cl.action_callback("history")
async def show_history(action):
    """Callback to render research history."""
    recent = history_mgr.get_recent(5)
    if not recent:
        await cl.Message(content="No research history found.").send()
        return
        
    content = "### Recent Research History\n" + "\n".join([f"- **{h['topic']}** ({h['timestamp'][:10]})" for h in recent])
    await cl.Message(content=content).send()

@cl.action_callback("settings")
async def show_settings(action):
    """Callback to render application settings."""
    current_settings = cl.user_session.get("settings", {})
    mode = current_settings.get("ResearchMode", "balanced")
    settings = f"### Current Settings\n- **Research Mode**: {mode.upper()}\n- **LLM Provider**: {config.llm_provider.upper()}\n- **Search Provider**: {config.search_provider.upper()}"
    await cl.Message(content=settings).send()

@cl.action_callback("download_pdf")
async def download_pdf(action):
    state_dict = cl.user_session.get("current_state")
    if state_dict:
        # Load from disk if it was already generated
        path = Path("report.pdf")
        if not path.exists():
            path = exporter.export(state_dict["final_report"], "report.pdf", "pdf")
        with open(path, "rb") as f:
            content = f.read()
        elements = [cl.File(name="report.pdf", content=content)]
        await cl.Message(content="Here is your PDF report:", elements=elements).send()

@cl.action_callback("download_md")
async def download_md(action):
    state_dict = cl.user_session.get("current_state")
    if state_dict:
        path = Path("report.md")
        if not path.exists():
            path = exporter.export(state_dict["final_report"], "report.md", "markdown")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        elements = [cl.File(name="report.md", content=content.encode("utf-8"))]
        await cl.Message(content="Here is your Markdown report:", elements=elements).send()

@cl.action_callback("download_html")
async def download_html(action):
    state_dict = cl.user_session.get("current_state")
    if state_dict:
        path = Path(".cache/report.html")
        exporter.export(state_dict["final_report"], str(path), "html")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        elements = [cl.File(name="report.html", content=content.encode("utf-8"))]
        await cl.Message(content="Here is your HTML report:", elements=elements).send()

@cl.action_callback("view_findings")
async def view_findings(action):
    state_dict = cl.user_session.get("current_state")
    if state_dict:
        findings = state_dict.get("key_findings", [])
        findings_formatted = []
        for f in findings:
            if isinstance(f, dict):
                finding_text = f.get("finding", "")
                citation = f.get("citation", "")
                source = f.get("source", "")
                ref = f" (Source: {source})" if source and source != "Unknown" else ""
                cit_str = f" {citation}" if citation else ""
                findings_formatted.append(f"- {finding_text}{cit_str}{ref}")
            else:
                findings_formatted.append(f"- {f}")
        content = "### Key Findings\n" + "\n".join(findings_formatted)
        await cl.Message(content=content).send()

@cl.action_callback("view_sources")
async def view_sources(action):
    state_dict = cl.user_session.get("current_state")
    if state_dict:
        results = state_dict.get("search_results", [])
        content = "### Sources\n"
        for r in results:
            content += f"- [{r.get('title', 'Link')}]({r.get('url', '#')})\n"
        await cl.Message(content=content).send()

@cl.on_message
async def start_research(message: cl.Message):
    """Main entrypoint triggered by user chat input."""
    topic = message.content
    
    # 0. Startup validation checks (fail fast)
    try:
        await validate_startup()
    except Exception as e:
        await cl.Message(content=f"⚠️ **Startup Validation Failed**\n\n{e}\n\nPlease fix the environment errors above and restart research.").send()
        return
        
    thread_id = str(int(time.time()))
    current_settings = cl.user_session.get("settings", {})
    mode = current_settings.get("ResearchMode", "balanced")
    
    history_mgr.add_research(topic)
    
    await cl.Message(content=f"Initializing research sequence for: **{topic}** in **{mode}** mode").send()
    
    state = await run_research_with_updates(topic, thread_id, mode)
    
    err = getattr(state, "error", None) or (state.get("error") if isinstance(state, dict) else None)
    if err:
        await cl.Message(content=f"❌ Research failed: {err}").send()
        return
        
    state_dict = state.dict() if hasattr(state, "dict") else state
    cl.user_session.set("current_state", state_dict)
    
    report = getattr(state, "final_report", None) or (state.get("final_report") if isinstance(state, dict) else "No report generated.")
    
    # Generate final exports automatically (and log [PDF] metric)
    pdf_start = time.time()
    exporter.export(report, ".cache/report.pdf", "pdf")
    exporter.export(report, ".cache/report.md", "markdown")
    exporter.export(report, "report.pdf", "pdf")
    exporter.export(report, "report.md", "markdown")
    pdf_duration = time.time() - pdf_start
    print(f"[PDF] completed in {pdf_duration:.2f} sec")
    
    # Mark PDF done in progress display so checklist gets updated to final checklist checkmark
    display = cl.user_session.get("progress_display")
    if display:
        display.pdf_done = True
        await display.refresh_ui()
        
    # Render preview pane first
    preview = generate_report_preview(report, state_dict)
    await cl.Message(content=preview).send()
    
    # Render Download Center buttons
    actions = [
        cl.Action(name="download_pdf", payload={}, label="Download PDF", tooltip="Download PDF"),
        cl.Action(name="download_md", payload={}, label="Download Markdown", tooltip="Download Markdown"),
        cl.Action(name="download_html", payload={}, label="Download HTML", tooltip="Download HTML"),
        cl.Action(name="view_sources", payload={}, label="View Sources", tooltip="View Sources")
    ]
    await cl.Message(content="### Download Center", actions=actions).send()

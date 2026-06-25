import logging
from typing import Dict, Any, Optional
from contextlib import contextmanager, asynccontextmanager

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from src.state import ResearchState
from src.agents import ResearchPlanner, ResearchSearcher, ResearchSynthesizer, ReportWriter

logger = logging.getLogger(__name__)

# Singletons removed to avoid side-effects on import

def should_continue_after_plan(state: ResearchState) -> str:
    """Validate planning output and route appropriately."""
    import datetime
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[TIMING-CHECKPOINT] Entering should_continue_after_plan at {now_str}")
    
    if state.error:
        logger.error(f"Planning failed: {state.error}")
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[TIMING-CHECKPOINT] Exiting should_continue_after_plan (error) at {now_str}")
        return END
    
    if not state.plan or not state.plan.search_queries:
        logger.error("No search queries generated in plan")
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[TIMING-CHECKPOINT] Exiting should_continue_after_plan (no plan/queries) at {now_str}")
        return END
        
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[TIMING-CHECKPOINT] Exiting should_continue_after_plan (routing to search) at {now_str}")
    return "search"

def should_continue_after_search(state: ResearchState) -> str:
    if state.error or not state.search_results:
        return END
    return "synthesize"

def should_continue_after_synthesize(state: ResearchState) -> str:
    if state.error or not state.key_findings:
        return END
    return "write_report"

def should_continue_after_report(state: ResearchState) -> str:
    return END

def create_research_graph(checkpointer=None) -> StateGraph:
    """Create the LangGraph workflow."""
    planner = ResearchPlanner()
    searcher = ResearchSearcher()
    synthesizer = ResearchSynthesizer()
    writer = ReportWriter()
    
    workflow = StateGraph(ResearchState)
    
    # Nodes
    workflow.add_node("plan", planner.plan)
    workflow.add_node("search", searcher.search)
    workflow.add_node("synthesize", synthesizer.synthesize)
    workflow.add_node("write_report", writer.write_report)
    
    # Entry
    workflow.set_entry_point("plan")
    
    # Edges
    workflow.add_conditional_edges(
        "plan",
        should_continue_after_plan,
        {"search": "search", END: END}
    )
    workflow.add_conditional_edges(
        "search",
        should_continue_after_search,
        {"synthesize": "synthesize", END: END}
    )
    workflow.add_conditional_edges(
        "synthesize",
        should_continue_after_synthesize,
        {"write_report": "write_report", END: END}
    )
    workflow.add_conditional_edges(
        "write_report",
        should_continue_after_report,
        {END: END}
    )
    
    return workflow.compile(checkpointer=checkpointer, debug=True)

def get_checkpoint_path() -> str:
    import os
    db_path = os.path.join(".cache", "checkpoints.sqlite")
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return db_path

@asynccontextmanager
async def create_sqlite_checkpointer():
    """Create an async SQLite checkpointer as a context manager."""
    db_path = get_checkpoint_path()
    async with AsyncSqliteSaver.from_conn_string(str(db_path)) as checkpointer:
        yield checkpointer

@contextmanager
def create_memory_checkpointer():
    """Create an in-memory checkpointer."""
    yield MemorySaver()

async def run_research(topic: str, mode: str = "balanced") -> ResearchState:
    """Run research workflow end-to-end without persistence."""
    graph = create_research_graph()
    initial_state = ResearchState(research_topic=topic, research_mode=mode)
    res = await graph.ainvoke(initial_state)
    return res

async def run_research_with_persistence(topic: str, thread_id: str, mode: str = "balanced") -> ResearchState:
    """Run research workflow with SQLite persistence."""
    async with create_sqlite_checkpointer() as checkpointer:
        graph = create_research_graph(checkpointer=checkpointer)
        initial_state = {"research_topic": topic, "research_mode": mode}
        config = {"configurable": {"thread_id": thread_id}}
        res = await graph.ainvoke(initial_state, config=config)
        return res

async def resume_research(thread_id: str) -> ResearchState:
    """Resume a halted or paused research workflow."""
    async with create_sqlite_checkpointer() as checkpointer:
        graph = create_research_graph(checkpointer=checkpointer)
        config = {"configurable": {"thread_id": thread_id}}
        res = await graph.ainvoke(None, config=config)
        return res

async def get_workflow_state(thread_id: str):
    """Fetch current state of a workflow thread."""
    async with create_sqlite_checkpointer() as checkpointer:
        graph = create_research_graph(checkpointer=checkpointer)
        config = {"configurable": {"thread_id": thread_id}}
        return await graph.aget_state(config)

def list_research_threads() -> list[str]:
    """List all persisted research threads."""
    import sqlite3
    import os
    db_path = get_checkpoint_path()
    if not os.path.exists(db_path):
        return []
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT thread_id FROM checkpoints")
            rows = cursor.fetchall()
            return [row[0] for row in rows]
    except Exception as e:
        logger.error(f"Failed to list threads: {e}")
        return []

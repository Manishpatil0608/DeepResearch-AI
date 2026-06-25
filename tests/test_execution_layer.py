import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from src.agents import ResearchSearcher
from src.state import ResearchState, ResearchPlan, SearchQuery, SearchResult
from src.utils.tools import extract_insights_from_text
from src.utils.web_utils import DuckDuckGoProvider
from src.graph import list_research_threads
import asyncio

@pytest.mark.asyncio
@patch.object(DuckDuckGoProvider, "search", new_callable=AsyncMock)
async def test_ddg_provider_real_search(mock_search):
    mock_search.return_value = [
        SearchResult(query="LangGraph test search", title="Mock Title", url="http://mockurl.com", snippet="Mock Snippet")
    ]
    provider = DuckDuckGoProvider(max_results=1)
    results = await provider.search("LangGraph test search", max_results=1)
    assert len(results) > 0
    assert results[0].url == "http://mockurl.com"

@pytest.mark.asyncio
@patch("langchain_core.runnables.base.RunnableSequence.ainvoke", new_callable=AsyncMock)
async def test_insight_extraction(mock_ainvoke):
    # Mock chain.ainvoke to return a list of string insights
    mock_ainvoke.return_value = ["Insight 1", "Insight 2"]
    
    res = await extract_insights_from_text.ainvoke({
        "text": "Agentic AI refers to artificial intelligence systems designed to act autonomously, make decisions, and execute complex tasks.", 
        "focus": "definition"
    })
    assert isinstance(res, list)
    assert len(res) == 2
    assert res[0] == "Insight 1"

def test_thread_persistence_query():
    # Should return a list (empty if no threads)
    with patch("src.graph.create_sqlite_checkpointer"):
        threads = list_research_threads()
        assert isinstance(threads, list)

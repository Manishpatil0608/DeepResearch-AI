import pytest
import json
import re
from unittest.mock import AsyncMock, patch, MagicMock
from src.state import ResearchState, ResearchPlan, SearchQuery, SearchResult
from src.agents import ResearchPlanner, ResearchSearcher, ResearchSynthesizer, ReportWriter

@pytest.mark.asyncio
@patch("src.agents.ChatPromptTemplate")
async def test_planner(mock_prompt):
    planner = ResearchPlanner()
    mock_chain = MagicMock()
    mock_chain.ainvoke = AsyncMock(return_value=json.dumps({
        "topic": "test",
        "objectives": ["obj1"],
        "search_queries": [{"query": "q1", "purpose": "p1", "completed": False}],
        "report_outline": ["sec1"]
    }))
    
    mock_prompt.from_messages.return_value.__or__.return_value.__or__.return_value = mock_chain
    
    state = ResearchState(research_topic="test topic")
    res = await planner.plan(state)
    
    assert "plan" in res
    assert res["plan"].topic == "test"
    assert len(res["plan"].search_queries) == 1

@pytest.mark.asyncio
@patch("src.utils.tools.web_search")
@patch("src.utils.tools.extract_webpage_content")
async def test_searcher(mock_extract, mock_search):
    searcher = ResearchSearcher()
    
    # Mock web search to return a list of items
    mock_search.ainvoke = AsyncMock(return_value=[
        {"title": "title", "url": "http://example.com", "snippet": "snippet"}
    ])
    # Mock webpage extraction
    mock_extract.ainvoke = AsyncMock(return_value="webpage content")
    
    plan = ResearchPlan(
        topic="t",
        objectives=[],
        search_queries=[SearchQuery(query="q", purpose="p", completed=False)],
        report_outline=[]
    )
    state = ResearchState(research_topic="test topic", plan=plan)
    
    res = await searcher.search(state)
    assert "search_results" in res
    assert len(res["search_results"]) == 1
    assert res["search_results"][0].url == "http://example.com"
    assert res["search_results"][0].content == "webpage content"

@pytest.mark.asyncio
async def test_synthesizer():
    synthesizer = ResearchSynthesizer()
    
    state = ResearchState(
        research_topic="test",
        search_results=[SearchResult(query="q", title="t", url="u", snippet="s", content="c")]
    )
    res = await synthesizer.synthesize(state)
    
    assert "key_findings" in res
    assert res["key_findings"] == [{"finding": "c", "source": "t", "citation": "[1]", "url": "u"}]

@pytest.mark.asyncio
@patch("src.agents.ChatPromptTemplate")
async def test_writer(mock_prompt):
    import os
    writer = ReportWriter()
    mock_chain = MagicMock()
    mock_chain.ainvoke = AsyncMock(return_value="section content")
    mock_prompt.from_messages.return_value.__or__.return_value.__or__.return_value = mock_chain
    
    plan = ResearchPlan(topic="t", objectives=[], search_queries=[], report_outline=["sec1"])
    state = ResearchState(research_topic="test", plan=plan, key_findings=["finding1"], search_results=[])
    
    with patch.dict(os.environ, {"REPORT_MODE": "llm"}):
        res = await writer.write_report(state)
    assert "report_sections" in res
    assert "final_report" in res
    assert len(res["report_sections"]) == 1
    assert res["report_sections"][0].content == "section content"

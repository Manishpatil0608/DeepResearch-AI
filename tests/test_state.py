import pytest
from src.state import (
    SearchQuery,
    SearchResult,
    ReportSection,
    ResearchPlan,
    ResearchState
)

def test_search_query_initialization():
    query = SearchQuery(query="Quantum computing", purpose="Find basic definitions")
    assert query.query == "Quantum computing"
    assert query.purpose == "Find basic definitions"
    assert query.completed is False

def test_search_result_initialization():
    result = SearchResult(
        query="AI agents",
        title="Agentic Workflows",
        url="https://example.com",
        snippet="A snippet",
    )
    assert result.content is None
    assert result.url == "https://example.com"

def test_report_section_initialization():
    section = ReportSection(
        title="Introduction",
        content="This is the introduction."
    )
    assert section.title == "Introduction"
    assert section.sources == []
    
def test_research_plan_initialization():
    plan = ResearchPlan(
        topic="AI",
        objectives=["Understand AI"],
        search_queries=[SearchQuery(query="AI", purpose="Learn AI")],
        report_outline=["Introduction", "Conclusion"]
    )
    assert len(plan.objectives) == 1
    assert len(plan.search_queries) == 1
    
def test_research_state_initialization():
    state = ResearchState(research_topic="Test Topic")
    assert state.research_topic == "Test Topic"
    assert state.plan is None
    assert state.current_stage == "planning"
    assert state.iterations == 0
    assert state.search_results == []
    assert state.llm_calls == 0

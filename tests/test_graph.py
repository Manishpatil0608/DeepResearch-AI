import pytest
from src.state import ResearchState, ResearchPlan, SearchQuery
from src.graph import (
    should_continue_after_plan,
    should_continue_after_search,
    should_continue_after_synthesize,
    should_continue_after_report,
    END
)

def test_routing_logic():
    # Plan routing
    state = ResearchState(research_topic="test", error="Failed")
    assert should_continue_after_plan(state) == END
    
    state = ResearchState(research_topic="test") # No plan
    assert should_continue_after_plan(state) == END
    
    state.plan = ResearchPlan(topic="t", objectives=[], search_queries=[SearchQuery(query="q", purpose="p")], report_outline=[])
    assert should_continue_after_plan(state) == "search"
    
    # Search routing
    state.search_results = []
    assert should_continue_after_search(state) == END
    state.search_results = [{"url": "abc"}]
    assert should_continue_after_search(state) == "synthesize"
    
    # Synthesize routing
    state.key_findings = []
    assert should_continue_after_synthesize(state) == END
    state.key_findings = ["finding 1"]
    assert should_continue_after_synthesize(state) == "write_report"
    
    # Report routing
    assert should_continue_after_report(state) == END

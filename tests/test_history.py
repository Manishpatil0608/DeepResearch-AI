import pytest
from src.utils.history import ResearchHistory

def test_history_tracking(tmp_path):
    history_file = tmp_path / "history.json"
    history = ResearchHistory(history_file)
    
    history.add_research("AI Agents", output_file="out.md", quality_score=95)
    
    recent = history.get_recent(5)
    assert len(recent) == 1
    assert recent[0]['topic'] == "AI Agents"
    
    stats = history.get_stats()
    assert stats['total_researches'] == 1
    
    found = history.search_history("ai")
    assert len(found) == 1
    
    history.clear_history()
    assert len(history.get_recent()) == 0

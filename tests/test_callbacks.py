import pytest
from src.callbacks import ProgressCallback, ResearchStage

def test_progress_callback():
    callback_manager = ProgressCallback()
    callback_manager.reset()
    
    events = []
    def handler(update):
        events.append(update)
        
    callback_manager.register(handler)
    
    callback_manager.emit_planning_start()
    assert len(events) == 1
    assert events[0].stage == ResearchStage.PLANNING
    
    callback_manager.emit_complete()
    assert len(events) == 2
    assert events[1].stage == ResearchStage.COMPLETE
    assert events[1].progress_pct == 100.0
    
    callback_manager.unregister(handler)
    callback_manager.emit_error("test")
    assert len(events) == 2  # Unregistered, so not called

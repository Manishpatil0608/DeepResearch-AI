import pytest
from src.llm_tracker import LLMCallTracker, estimate_tokens, track_llm_call

def test_estimate_tokens():
    text = "This is a test of the token estimator."
    tokens = estimate_tokens(text)
    assert tokens == len(text) // 4
    
def test_tracker_logic():
    tracker = LLMCallTracker()
    tracker.track_call("agent1", "plan", "gpt-4", 100, 50, 2.5)
    
    stats = tracker.get_summary()
    assert stats['total_calls'] == 1
    assert stats['total_input_tokens'] == 100
    assert stats['total_output_tokens'] == 50

@pytest.mark.asyncio
async def test_decorator():
    @track_llm_call("test_agent", "test_op")
    def sync_func(a, b):
        return "result"
        
    res = sync_func(1, 2)
    assert res == "result"
    
    @track_llm_call("test_agent", "test_async")
    async def async_func(a):
        return "async result"
        
    res = await async_func(1)
    assert res == "async result"

import time
import asyncio
from typing import List, Dict, Any, Callable
from functools import wraps
from datetime import datetime

def estimate_tokens(text: str) -> int:
    """Estimate token count for text (rough approximation: 1 token ≈ 4 chars)."""
    if not text:
        return 0
    return max(1, len(str(text)) // 4)

class LLMCallTracker:
    """Track LLM calls and token usage."""
    
    def __init__(self):
        self.calls = []
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        
    def track_call(self, agent: str, operation: str, model: str, input_tokens: int, output_tokens: int, duration: float):
        call_info = {
            'agent': agent,
            'operation': operation,
            'model': model,
            'input_tokens': input_tokens,
            'output_tokens': output_tokens,
            'duration': duration,
            'timestamp': datetime.now().isoformat()
        }
        self.calls.append(call_info)
        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        
    def get_summary(self) -> Dict[str, Any]:
        return {
            'total_calls': len(self.calls),
            'total_input_tokens': self.total_input_tokens,
            'total_output_tokens': self.total_output_tokens,
            'total_tokens': self.total_input_tokens + self.total_output_tokens,
        }
        
    def get_calls(self) -> List[Dict]:
        return self.calls

# Singleton tracker
tracker = LLMCallTracker()

def track_llm_call(agent_name: str, operation: str, model: str = ""):
    """Decorator to track LLM calls."""
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            
            # Estimate input tokens from kwargs/args
            input_text = str(args) + str(kwargs)
            input_tokens = estimate_tokens(input_text)
            
            result = func(*args, **kwargs)
            
            duration = time.time() - start_time
            output_tokens = 0
            if isinstance(result, str):
                output_tokens = estimate_tokens(result)
            elif hasattr(result, 'content'):
                output_tokens = estimate_tokens(result.content)
                
            tracker.track_call(agent_name, operation, model, input_tokens, output_tokens, duration)
            return result
            
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            start_time = time.time()
            
            input_text = str(args) + str(kwargs)
            input_tokens = estimate_tokens(input_text)
            
            result = await func(*args, **kwargs)
            
            duration = time.time() - start_time
            output_tokens = 0
            if isinstance(result, str):
                output_tokens = estimate_tokens(result)
            elif hasattr(result, 'content'):
                output_tokens = estimate_tokens(result.content)
                
            tracker.track_call(agent_name, operation, model, input_tokens, output_tokens, duration)
            return result
            
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        return wrapper
    return decorator

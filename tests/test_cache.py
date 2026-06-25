import pytest
from pathlib import Path
from src.utils.cache import ResearchCache

def test_cache_set_get(tmp_path):
    cache_dir = tmp_path / "cache"
    cache = ResearchCache(cache_dir)
    
    topic = "Quantum Computing"
    data = {"result": "success"}
    
    cache.set(topic, data)
    
    cached = cache.get(topic)
    assert cached == data
    
    # Check stats
    stats = cache.get_stats()
    assert stats['total_entries'] == 1
    
    cache.clear()
    assert cache.get(topic) is None
    assert cache.get_stats()['total_entries'] == 0

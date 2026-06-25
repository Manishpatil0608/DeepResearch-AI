import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class ResearchCache:
    """Simple file-based cache for research results."""
    
    def __init__(self, cache_dir: Path = Path(".cache/research")):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.cache_file = self.cache_dir / "research_cache.json"
        self.cache_ttl_days = 7
        self._cache = self._load_cache()
    
    def _load_cache(self) -> Dict[str, Any]:
        """Load cache from disk."""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, "r", encoding="utf-8") as f:
                    cache = json.load(f)
                    
                    # Filter expired entries
                    now = datetime.now()
                    valid_cache = {}
                    for key, value in cache.items():
                        cached_time = datetime.fromisoformat(value.get('timestamp', '2000-01-01'))
                        if (now - cached_time).days < self.cache_ttl_days:
                            valid_cache[key] = value
                    return valid_cache
            except Exception as e:
                logger.error(f"Failed to load cache: {e}")
                return {}
        return {}
    
    def _save_cache(self):
        """Save cache to disk."""
        try:
            with open(self.cache_file, "w", encoding="utf-8") as f:
                json.dump(self._cache, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save cache: {e}")
    
    def _get_key(self, topic: str) -> str:
        """Generate cache key from topic."""
        # Normalize topic (lowercase, strip whitespace)
        normalized = topic.lower().strip()
        return hashlib.md5(normalized.encode()).hexdigest()
    
    def get(self, topic: str) -> Optional[Dict[str, Any]]:
        """Get cached research for a topic."""
        key = self._get_key(topic)
        if key in self._cache:
            entry = self._cache[key]
            return entry.get('data')
        return None
    
    def set(self, topic: str, data: Dict[str, Any]):
        """Cache research result for a topic."""
        key = self._get_key(topic)
        self._cache[key] = {
            'topic': topic,
            'data': data,
            'timestamp': datetime.now().isoformat()
        }
        self._save_cache()
        
    def clear(self):
        """Clear the cache."""
        self._cache = {}
        self._save_cache()
        
    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics."""
        return {
            'total_entries': len(self._cache),
            'cache_dir': str(self.cache_dir),
            'cache_file': str(self.cache_file)
        }

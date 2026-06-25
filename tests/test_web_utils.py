import pytest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock

from src.utils.web_utils import (
    CircuitBreaker,
    CircuitState,
    is_valid_url,
    WebSearchTool,
    DuckDuckGoProvider,
    ContentExtractor,
    HTTPClientManager,
)
from src.exceptions import CircuitOpenError, RateLimitError
from src.state import SearchResult

def test_circuit_breaker_flow():
    cb = CircuitBreaker("test", failure_threshold=2, reset_timeout=0.1)
    
    assert cb.state == CircuitState.CLOSED
    assert cb.can_execute() is True
    
    cb.record_failure()
    assert cb.state == CircuitState.CLOSED
    
    cb.record_failure()
    assert cb.state == CircuitState.OPEN
    assert cb.can_execute() is False
    
    # Wait for timeout
    import time
    time.sleep(0.15)
    
    assert cb.state == CircuitState.HALF_OPEN
    assert cb.can_execute() is True
    
    cb.record_success()
    assert cb.state == CircuitState.CLOSED

def test_is_valid_url():
    assert is_valid_url("https://example.com") is True
    assert is_valid_url("http://example.com/path") is True
    assert is_valid_url("ftp://example.com") is False
    assert is_valid_url("javascript:alert(1)") is False
    assert is_valid_url("https://localhost") is False
    assert is_valid_url("https://127.0.0.1") is False

@pytest.mark.asyncio
async def test_web_search_tool_fallback():
    mock_provider1 = AsyncMock()
    mock_provider1.name = "provider1"
    mock_provider1.search.side_effect = CircuitOpenError("provider1", 60.0)
    
    mock_provider2 = AsyncMock()
    mock_provider2.name = "provider2"
    mock_provider2.search.return_value = [SearchResult(query="test", title="t", url="u", snippet="s")]
    
    tool = WebSearchTool(max_results=5, providers=[mock_provider1, mock_provider2])
    
    results = await tool.search_async("test query")
    
    assert len(results) == 1
    assert mock_provider1.search.called
    assert mock_provider2.search.called

@pytest.mark.asyncio
async def test_content_extractor_parse():
    extractor = ContentExtractor()
    html = '''
    <html>
    <body>
        <nav>Should remove this</nav>
        <article>
            <h1>Main Content</h1>
            <p>This is the test body.</p>
        </article>
        <div class="sidebar">Ads</div>
    </body>
    </html>
    '''
    text = extractor._parse_html(html)
    assert text is not None
    assert "Main Content" in text
    assert "This is the test body." in text
    assert "Should remove this" not in text
    assert "Ads" not in text

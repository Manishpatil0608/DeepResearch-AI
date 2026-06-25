import pytest
from unittest.mock import AsyncMock, patch
from main import main_async

@patch("main.validate_startup_cli", new_callable=AsyncMock)
@patch("main.run_research", new_callable=AsyncMock)
@patch("main.ReportExporter.export")
@pytest.mark.asyncio
async def test_main_async_success(mock_export, mock_run, mock_validate):
    class DummyState:
        error = None
        final_report = "Test content"
        def get(self, key):
            return getattr(self, key, None)
            
    mock_run.return_value = DummyState()
    mock_export.return_value = "report.md"
    
    await main_async("test topic", "markdown", "balanced")
    
    mock_run.assert_called_once_with("test topic", mode="balanced")
    assert mock_export.called

@patch("main.validate_startup_cli", new_callable=AsyncMock)
@patch("main.run_research", new_callable=AsyncMock)
@patch("main.logger.error")
@pytest.mark.asyncio
async def test_main_async_error(mock_logger, mock_run, mock_validate):
    class DummyStateError:
        error = "Search failed"
        final_report = None
        def get(self, key):
            return getattr(self, key, None)
            
    mock_run.return_value = DummyStateError()
    
    await main_async("test topic", "markdown", "balanced")
    
    mock_run.assert_called_once_with("test topic", mode="balanced")
    assert mock_logger.called
    call_args = mock_logger.call_args[0][0]
    assert "Search failed" in call_args


import pytest
import chainlit as cl
from unittest.mock import AsyncMock, patch, MagicMock

class MockUserSession:
    def __init__(self):
        self.store = {}
    def set(self, key, value):
        self.store[key] = value
    def get(self, key, default=None):
        return self.store.get(key, default)

@pytest.fixture(autouse=True)
def mock_chainlit_session(monkeypatch):
    session = MockUserSession()
    monkeypatch.setattr(cl, "user_session", session)
    
    mock_settings = MagicMock()
    mock_settings.send = AsyncMock(return_value={"ResearchMode": "balanced"})
    monkeypatch.setattr(cl, "ChatSettings", MagicMock(return_value=mock_settings))

@patch("chainlit.Message")
@pytest.mark.asyncio
async def test_start(mock_msg):
    # Mock cl.Message().send()
    mock_msg_instance = MagicMock()
    mock_msg_instance.send = AsyncMock()
    mock_msg.return_value = mock_msg_instance

    from app import start
    await start()
    assert mock_msg.called

@patch("app.run_research_with_updates", new_callable=AsyncMock)
@patch("chainlit.Message")
@pytest.mark.asyncio
async def test_start_research(mock_msg, mock_run):
    # Mock cl.Message().send()
    mock_msg_instance = MagicMock()
    mock_msg_instance.send = AsyncMock()
    mock_msg.return_value = mock_msg_instance

    from app import start_research
    
    class DummyState:
        def __init__(self):
            self.error = None
            self.final_report = "Test report"
        def dict(self):
            return {"final_report": self.final_report}
            
    mock_run.return_value = DummyState()
    
    msg = cl.Message(content="Quantum Computing")
    await start_research(msg)
    
    assert mock_run.called
    assert mock_msg.called

@patch("app.run_research_with_updates", new_callable=AsyncMock)
@patch("chainlit.Message")
@pytest.mark.asyncio
async def test_start_research_error(mock_msg, mock_run):
    # Mock cl.Message().send()
    mock_msg_instance = MagicMock()
    mock_msg_instance.send = AsyncMock()
    mock_msg.return_value = mock_msg_instance

    from app import start_research
    
    class DummyStateError:
        def __init__(self):
            self.error = "Mocked failure"
            
    mock_run.return_value = DummyStateError()
    
    msg = cl.Message(content="Fail Topic")
    await start_research(msg)
    
    assert mock_run.called
    assert mock_msg.called

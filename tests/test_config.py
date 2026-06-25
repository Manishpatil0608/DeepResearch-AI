import os
import pytest
from pydantic import ValidationError
from src.config import ResearchConfig

def test_default_config(monkeypatch):
    # Ensure a clean environment and mock keys
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    # Clear other env vars that might interfere
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.delenv("SEARCH_PROVIDER", raising=False)
    monkeypatch.delenv("TAVILY_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    
    config = ResearchConfig(_env_file=None)
    assert config.llm_provider == "openai"
    assert config.search_provider == "duckduckgo"
    assert config.max_search_results_per_query == 5
    assert config.report_format == "markdown"

def test_tavily_validation(monkeypatch):
    # Clear existing keys first
    monkeypatch.delenv("TAVILY_API_KEY", raising=False)
    monkeypatch.setenv("SEARCH_PROVIDER", "tavily")
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    
    # No API key provided for tavily should raise validation error
    with pytest.raises(ValidationError, match="tavily_api_key"):
        ResearchConfig(_env_file=None, search_provider="tavily")

    # With API key it should succeed
    config = ResearchConfig(_env_file=None, search_provider="tavily", tavily_api_key="valid-key")
    assert config.search_provider == "tavily"

def test_llm_provider_validation(monkeypatch):
    # Clear existing keys first
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    
    with pytest.raises(ValidationError, match="google_api_key"):
        ResearchConfig(_env_file=None)
        
    config = ResearchConfig(_env_file=None, google_api_key="gemini-key")
    assert config.llm_provider == "gemini"

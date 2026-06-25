from typing import Literal, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, model_validator

class ResearchConfig(BaseSettings):
    """Global configuration for the Deep Research Agent."""
    
    # LLM Settings
    llm_provider: Literal["openai", "gemini", "ollama"] = Field(
        default="openai", description="The LLM provider to use"
    )
    model_name: str = Field(default="gpt-4o", description="Primary model name")
    summarization_model: Optional[str] = Field(default=None, description="Model for cheap summarization")
    temperature: float = Field(default=0.7, description="Default temperature")
    
    # Provider API Keys
    openai_api_key: Optional[str] = None
    google_api_key: Optional[str] = None
    
    # Search Settings
    search_provider: Literal["duckduckgo", "tavily"] = Field(default="duckduckgo")
    tavily_api_key: Optional[str] = None
    max_search_results_per_query: int = Field(default=5)
    
    # Reporting Settings
    report_format: Literal["markdown", "html", "txt"] = Field(default="markdown")
    citation_style: Literal["apa", "mla", "chicago", "ieee"] = Field(default="apa")
    report_mode: Literal["llm", "template", "hybrid"] = Field(
        default="template", description="Report generation mode (llm, template, or hybrid)"
    )
    
    # Cache & History
    cache_ttl_days: int = Field(default=7)
    history_limit: int = Field(default=100)
    
    # LangSmith / Telemetry
    langchain_tracing_v2: bool = Field(default=False)
    langchain_api_key: Optional[str] = None
    langchain_project: str = Field(default="deep-research-agent")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
    
    @model_validator(mode='after')
    def validate_providers(self):
        if self.search_provider == 'tavily' and not self.tavily_api_key:
            raise ValueError("tavily_api_key is required when search_provider is 'tavily'")
        if self.llm_provider == 'openai' and not self.openai_api_key:
            raise ValueError("openai_api_key is required when llm_provider is 'openai'")
        if self.llm_provider == 'gemini' and not self.google_api_key:
            raise ValueError("google_api_key is required when llm_provider is 'gemini'")
        return self

# Singleton instance
config = ResearchConfig()

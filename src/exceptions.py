"""Custom exceptions for the Deep Research Agent."""

class DeepResearchError(Exception):
    """Base exception for all Deep Research Agent errors."""
    pass

class SearchError(DeepResearchError):
    """Raised when a search operation fails."""
    def __init__(self, message: str, details: str = ""):
        self.details = details
        super().__init__(f"{message}: {details}" if details else message)

class RateLimitError(DeepResearchError):
    """Raised when an API rate limit is hit."""
    def __init__(self, message: str, retry_after: float = 60.0, service: str = "unknown"):
        self.retry_after = retry_after
        self.service = service
        super().__init__(message)

class ContentExtractionError(DeepResearchError):
    """Raised when content extraction from a webpage fails."""
    def __init__(self, message: str, url: str = "", status_code: int = 0):
        self.url = url
        self.status_code = status_code
        super().__init__(f"{message} (URL: {url}, Status: {status_code})")

class CircuitOpenError(DeepResearchError):
    """Raised when a circuit breaker prevents execution."""
    def __init__(self, service_name: str, retry_after: float):
        self.service_name = service_name
        self.retry_after = retry_after
        super().__init__(f"Circuit breaker open for '{service_name}'. Retry after {retry_after:.1f}s")

class PlanningError(DeepResearchError):
    """Raised when the planning agent fails to generate a valid plan."""
    pass

class SynthesisError(DeepResearchError):
    """Raised when the synthesizer agent fails to generate valid findings."""
    pass

class ReportGenerationError(DeepResearchError):
    """Raised when the report writer agent fails to generate the report."""
    pass

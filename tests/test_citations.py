import pytest
from src.utils.citations import CitationFormatter
from src.state import SearchResult

def test_citation_formatting():
    formatter = CitationFormatter()
    
    url = "https://example.com"
    title = "Example Title"
    author = "John Doe"
    date = "2024"
    
    apa = formatter.format_apa(url, title, author, date)
    assert "John Doe (2024). Example Title. Retrieved from https://example.com" in apa
    
    mla = formatter.format_mla(url, title, author, date)
    assert 'John Doe. "Example Title." 2024. https://example.com.' in mla
    
def test_references_section():
    formatter = CitationFormatter()
    urls = ["https://example.com"]
    results = [SearchResult(query="test", title="Example", url="https://example.com", snippet="")]
    
    section = formatter.format_references_section(urls, style="apa", search_results=results)
    assert "## References" in section
    assert "1. Example. Retrieved from https://example.com" in section
    
def test_update_report_citations():
    formatter = CitationFormatter()
    content = "This is a report.\n\n## References\n\nOld refs."
    results = [SearchResult(query="test", title="New Example", url="https://example.com", snippet="")]
    
    updated = formatter.update_report_citations(content, style="apa", search_results=results)
    assert "New Example. Retrieved from" in updated
    assert "Old refs" not in updated

from typing import List, Optional, Any
from langchain_core.tools import tool
from src.utils.web_utils import WebSearchTool, ContentExtractor

from src.config import config
from src.utils.web_utils import TavilyProvider, DuckDuckGoProvider

_extractor = ContentExtractor()

def get_search_tool():
    """Get configured search tool."""
    if config.search_provider == "tavily":
        return WebSearchTool(providers=[TavilyProvider(api_key=config.tavily_api_key, max_results=config.max_search_results_per_query)])
    return WebSearchTool(providers=[DuckDuckGoProvider(max_results=config.max_search_results_per_query)])

@tool
async def web_search(query: str, max_results: int = 5) -> List[dict]:
    """Search the web for information based on a query."""
    print(f"\n[DEBUG-TOOL] INVOKING web_search | Query: {query}")
    search_tool = get_search_tool()
    results = await search_tool.search_async(query)
    output = [{"title": r.title, "url": r.url, "snippet": r.snippet} for r in results]
    print(f"[DEBUG-TOOL] web_search DONE | Content Len: {len(str(output))} | URL Count: {len(output)}")
    return output

@tool
async def extract_webpage_content(url: str) -> Optional[str]:
    """Extract full content from a given URL."""
    print(f"\n[DEBUG-TOOL] INVOKING extract_webpage_content | URL: {url}")
    res = await _extractor.extract_content_async(url)
    print(f"[DEBUG-TOOL] extract_webpage_content DONE | Content Len: {len(res) if res else 0} | URL Count: 1")
    return res

@tool
async def extract_insights_from_text(text: str, focus: str = "") -> List[str]:
    """Extract insights from large text based on a focus area."""
    try:
        from src.agents import get_llm
        from langchain_core.prompts import PromptTemplate
        from langchain_core.output_parsers import JsonOutputParser
        
        llm = get_llm(temperature=0.1)
        prompt = PromptTemplate.from_template(
            "Extract 3-5 key insights from the following text focusing on {focus}.\n"
            "Return ONLY a JSON array of strings.\n\nText:\n{text}"
        )
        chain = prompt | llm | JsonOutputParser()
        truncated_text = text[:15000] if text else ""
        result = await chain.ainvoke({"focus": focus, "text": truncated_text})
        
        if isinstance(result, list):
            return [str(r) for r in result]
        return [str(result)]
    except Exception as e:
        return [f"Failed to extract insights: {str(e)}"]

def get_research_tools(agent_type: str = "search") -> List:
    """Get research tools for a specific agent type."""
    if agent_type == "search":
        return [web_search, extract_webpage_content]
    elif agent_type == "synthesis":
        return [extract_insights_from_text]
    return [web_search]

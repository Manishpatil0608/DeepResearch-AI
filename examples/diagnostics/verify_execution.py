import asyncio
import os

from src.utils.tools import web_search, extract_webpage_content, extract_insights_from_text
from src.graph import run_research, list_research_threads

async def main():
    with open("runtime_execution_report.md", "w") as f:
        f.write("# Runtime Execution Report\n\n")
        
        # 1. web_search
        f.write("## 1. web_search\n")
        results = []
        try:
            results = await web_search.ainvoke({"query": "LangGraph"})
            f.write(f"Results Count: {len(results)}\n")
            if len(results) > 0:
                f.write(f"First URL: {results[0].get('url')}\n")
                f.write(f"Is example.com? {'example.com' in results[0].get('url')}\n")
        except Exception as e:
            f.write(f"Error: {e}\n")
            
        # 2. extract_webpage_content
        f.write("\n## 2. extract_webpage_content\n")
        content = ""
        try:
            url = "https://python.langchain.com/"
            if len(results) > 0:
                url = results[0].get('url')
            content = await extract_webpage_content.ainvoke({"url": url})
            f.write(f"Content Length: {len(content) if content else 0}\n")
            if content:
                f.write(f"Snippet: {content[:100]}...\n")
        except Exception as e:
            f.write(f"Error: {e}\n")
            
        # 3. extract_insights_from_text
        f.write("\n## 3. extract_insights_from_text\n")
        try:
            insights = await extract_insights_from_text.ainvoke({"text": content or "No content", "focus": "purpose"})
            f.write(f"Insights: {insights}\n")
        except Exception as e:
            f.write(f"Error: {e}\n")
            
        # 4. list_research_threads
        f.write("\n## 4. list_research_threads\n")
        try:
            threads = list_research_threads()
            f.write(f"Threads: {threads}\n")
        except Exception as e:
             f.write(f"Error: {e}\n")

if __name__ == "__main__":
    asyncio.run(main())

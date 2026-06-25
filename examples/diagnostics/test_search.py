
import asyncio
from dotenv import load_dotenv
load_dotenv()
from src.utils.tools import web_search

async def test_search():
    try:
        res = await web_search.ainvoke({"query": "LangGraph"})
        with open("search_validation_report.md", "w", encoding="utf-8") as f:
            f.write("# Search Validation Report\n\n")
            f.write(f"Results Count: {len(res)}\n")
            for i, r in enumerate(res):
                f.write(f"\n### Result {i+1}\n")
                f.write(f"- **URL**: {r.get('url')}\n")
                f.write(f"- **Title**: {r.get('title')}\n")
    except Exception as e:
        with open("search_validation_report.md", "w", encoding="utf-8") as f:
            f.write(f"# Search Validation Report\n\nError: {e}")

asyncio.run(test_search())

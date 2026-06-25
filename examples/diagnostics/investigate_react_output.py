import os
import asyncio
from pprint import pformat
import json

from langchain_core.language_models import FakeListChatModel
from langchain_core.messages import AIMessage, ToolCall

# We patch get_llm to return a fake model that invokes web_search
import src.agents
from src.utils.tools import get_research_tools
from langgraph.prebuilt import create_react_agent
from src.prompts import SEARCHER_SYSTEM_PROMPT

async def main():
    tool_call = ToolCall(name="web_search", args={"query": "test", "max_results": 1}, id="call_123")
    mock_llm = FakeListChatModel(responses=[AIMessage(content="", tool_calls=[tool_call]), "Search completed"])
    
    tools = get_research_tools("search")
    agent = create_react_agent(mock_llm, tools=tools)
    
    with open("react_message_analysis.md", "w", encoding="utf-8") as f:
        f.write("# ReAct Message Structure Analysis\n\n")
        try:
            res = await agent.ainvoke({"messages": [("user", "search for test")]})
            messages = res.get("messages", [])
            
            for msg in messages:
                if getattr(msg, "type", "") == "tool":
                    f.write(f"**type(message):** {type(msg)}\n")
                    f.write(f"**message.__class__.__name__:** {msg.__class__.__name__}\n")
                    f.write(f"**message.name:** {msg.name}\n")
                    f.write(f"**message.tool_call_id:** {msg.tool_call_id}\n")
                    f.write(f"**message.content type:** {type(msg.content)}\n")
                    f.write(f"**message.content:**\n```json\n{msg.content}\n```\n")
                    f.write(f"**full message dump:**\n```python\n{pformat(msg.dict())}\n```\n")
                    
                    # Determine parsing strategy
                    f.write("\n## Parsing Strategy\n")
                    f.write("ToolMessage content is returned as a JSON-encoded string representing a list of dicts.\n")
                    f.write("We must parse it using `json.loads(msg.content)` to extract the list of dictionaries, then iterate to populate `SearchResult` objects.\n")
                    break
        except Exception as e:
            f.write(f"Error during agent execution: {e}\n")

if __name__ == "__main__":
    asyncio.run(main())

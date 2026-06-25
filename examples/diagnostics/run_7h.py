import asyncio
import time
from langchain_core.messages import SystemMessage, HumanMessage
from src.agents import get_llm, SEARCHER_SYSTEM_PROMPT, SEARCHER_USER_TEMPLATE
from src.utils.tools import web_search, extract_webpage_content
from langgraph.prebuilt import create_react_agent

async def main():
    llm = get_llm()
    tools = [web_search, extract_webpage_content]
    
    system_prompt = SEARCHER_SYSTEM_PROMPT.format(
        max_searches=5, max_results_per_search=5, expected_total_results=5
    )
    user_msg = SEARCHER_USER_TEMPLATE.format(
        topic="What is Agentic AI?",
        objectives="- Define agentic AI\n- Identify implementations",
        queries="- agentic AI architecture\n- agentic AI implementations",
        min_sources=3,
        expected_total_results=5
    )
    
    print("\n--- TEST 1: DIRECT ChatOllama ---")
    start = time.time()
    try:
        response = await asyncio.wait_for(
            llm.ainvoke([SystemMessage(content=system_prompt), HumanMessage(content=user_msg)]), 
            timeout=60
        )
        dur = time.time() - start
        print(f"Response Received: YES")
        print(f"Duration: {dur:.2f}s")
        print(f"Output Type: {type(response)}")
        print(f"Tool Calls: {response.tool_calls}")
    except Exception as e:
        print(f"Response Received: NO (Exception: {e})")

    print("\n--- TEST 2: create_react_agent ---")
    agent = create_react_agent(llm, tools=tools, prompt=system_prompt)
    start = time.time()
    try:
        response = await asyncio.wait_for(
            agent.ainvoke({"messages": [("user", user_msg)]}), 
            timeout=120
        )
        dur = time.time() - start
        print(f"Response Received: YES")
        print(f"Duration: {dur:.2f}s")
        print(f"Output Messages: {len(response.get('messages', []))}")
    except Exception as e:
        dur = time.time() - start
        print(f"Response Received: NO (Exception: {e})")
        print(f"Duration: {dur:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())

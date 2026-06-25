import time
import asyncio
from langchain_ollama import ChatOllama
import subprocess
from langchain_core.messages import HumanMessage, SystemMessage

def get_versions():
    res = {}
    for pkg in ["langchain-ollama", "langchain", "langchain-core", "langgraph"]:
        try:
            out = subprocess.check_output(["pip", "show", pkg], text=True)
            for line in out.splitlines():
                if line.startswith("Version:"):
                    res[pkg] = line.split(":", 1)[1].strip()
                    break
        except Exception:
            res[pkg] = "Not found"
            
    try:
        out = subprocess.check_output([r"C:\Users\manis\AppData\Local\Programs\Ollama\ollama.exe", "--version"], text=True)
        res["ollama"] = out.strip()
    except Exception as e:
        res["ollama"] = str(e)
    return res

async def main():
    llm = ChatOllama(model="qwen3:8b")
    
    print("=== VERSIONS ===")
    versions = get_versions()
    for k, v in versions.items():
        print(f"{k}: {v}")
    
    print("\n=== SHORT PROMPT ===")
    short_prompt = "What is Agentic AI?"
    
    print("\n--- SYNC SHORT ---")
    start = time.time()
    try:
        res = llm.invoke(short_prompt)
        dur = time.time() - start
        print(f"Status: SUCCESS\nDuration: {dur:.2f}s\nLength: {len(res.content)}")
    except Exception as e:
        print(f"Status: FAILED ({type(e).__name__}: {e})")
        
    print("\n--- ASYNC SHORT ---")
    start = time.time()
    try:
        res = await asyncio.wait_for(llm.ainvoke(short_prompt), timeout=60)
        dur = time.time() - start
        print(f"Status: SUCCESS\nDuration: {dur:.2f}s\nLength: {len(res.content)}")
    except Exception as e:
        print(f"Status: FAILED ({type(e).__name__}: {e})")
        
    print("\n=== LARGE PROMPT ===")
    
    from src.agents import SEARCHER_USER_TEMPLATE
    large_prompt = SEARCHER_USER_TEMPLATE.format(
        topic="What is Agentic AI?",
        objectives="- Define agentic AI\n- Identify implementations\n- Compare architecture\n- Document challenges\n- Analyze market trajectory",
        queries="- agentic AI architecture\n- agentic AI implementations\n- agentic vs traditional AI\n- agentic AI adoption challenges\n- agentic AI market adoption trends",
        min_sources=3,
        expected_total_results=5
    )
    dummy_results = "\n\nSearch Results:\n" + "\n".join(
        [f"Result {i}: This is a detailed snippet about Agentic AI. " * 50 for i in range(10)]
    )
    large_prompt += dummy_results
    
    print("\n--- SYNC LARGE ---")
    start = time.time()
    try:
        res = llm.invoke(large_prompt)
        dur = time.time() - start
        print(f"Status: SUCCESS\nDuration: {dur:.2f}s\nLength: {len(res.content)}")
    except Exception as e:
        print(f"Status: FAILED ({type(e).__name__}: {e})")
        
    print("\n--- ASYNC LARGE ---")
    start = time.time()
    try:
        res = await asyncio.wait_for(llm.ainvoke(large_prompt), timeout=120)
        dur = time.time() - start
        print(f"Status: SUCCESS\nDuration: {dur:.2f}s\nLength: {len(res.content)}")
    except Exception as e:
        print(f"Status: FAILED ({type(e).__name__}: {e})")

if __name__ == "__main__":
    asyncio.run(main())

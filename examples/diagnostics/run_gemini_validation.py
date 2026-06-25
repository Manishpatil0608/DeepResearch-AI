import os
import time
import asyncio
import subprocess
from dotenv import load_dotenv

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

async def run_tavily_test():
    load_dotenv()
    from src.utils.tools import get_search_tool
    tool = get_search_tool()
    
    try:
        results = await tool.search_async("Agentic AI Frameworks 2026")
        urls = [r.url for r in results]
        
        with open("tavily_test_evidence.txt", "w", encoding="utf-8") as f:
            f.write(f"Query: Agentic AI Frameworks 2026\n")
            f.write(f"Results Count: {len(results)}\n")
            f.write(f"URLs: {urls}\n")
            f.write("API Errors: None\n")
            f.write(f"Provider Used: {type(tool.providers[0]).__name__}\n")
    except Exception as e:
        with open("tavily_test_evidence.txt", "w", encoding="utf-8") as f:
            f.write(f"API Errors: {str(e)}\n")

def main():
    load_dotenv()
    
    # STEP 1
    res1 = run('python -c "from src.config import config; print(\'LLM=\', config.llm_provider); print(\'SEARCH=\', config.search_provider)"')
    
    # STEP 2
    res2 = run('python -c "from src.agents import get_llm; print(type(get_llm()).__name__)"')
    
    # STEP 3
    asyncio.run(run_tavily_test())
    with open("tavily_test_evidence.txt", "r", encoding="utf-8") as f:
        tavily_evidence = f.read()
        
    # STEP 4
    res4 = run('python main.py "What is Agentic AI?"')
    report_len = 0
    if os.path.exists("report.md"):
        with open("report.md", "r", encoding="utf-8") as f:
            report_len = len(f.read())
            
    # STEP 5
    try:
        proc = subprocess.Popen(["chainlit", "run", "app.py", "-w"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        started = False
        url = ""
        port = ""
        logs = []
        start_wait = time.time()
        while time.time() - start_wait < 15:
            if proc.poll() is not None:
                break
            line = proc.stdout.readline()
            if line:
                logs.append(line.strip())
            if "Your app is available at" in line:
                started = True
                url = line.split("at")[-1].strip()
                port = url.split(":")[-1].replace("/", "")
                break
        
        proc.kill()
        chainlit_evidence = f"Started: {started}\nPort: {port}\nURL: {url}\nLogs:\n" + "\n".join(logs)
    except Exception as e:
        chainlit_evidence = f"Chainlit exception: {e}"
        
    with open("gemini_validation_results.md", "w", encoding="utf-8") as f:
        f.write("# Gemini Validation Results\n\n")
        f.write(f"## STEP 1\nSTDOUT: {res1.stdout.strip()}\nSTDERR: {res1.stderr.strip()}\n\n")
        f.write(f"## STEP 2\nSTDOUT: {res2.stdout.strip()}\nSTDERR: {res2.stderr.strip()}\n\n")
        f.write(f"## STEP 3\n{tavily_evidence}\n\n")
        f.write(f"## STEP 4\nSTDOUT:\n```\n{res4.stdout.strip()}\n```\nSTDERR:\n```\n{res4.stderr.strip()}\n```\nReport Length: {report_len}\n\n")
        f.write(f"## STEP 5\n{chainlit_evidence}\n\n")

if __name__ == "__main__":
    main()

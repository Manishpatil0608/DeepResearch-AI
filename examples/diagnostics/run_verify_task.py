import time
import os
import sys
import subprocess
from dotenv import load_dotenv
import asyncio

load_dotenv()
from src.graph import run_research

async def run_agent():
    print("Running Agent...")
    start_time = time.time()
    try:
        state = await run_research("What is Agentic AI?")
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Handle state (could be object or dict depending on LangGraph return)
        if hasattr(state, "plan"):
            plan = state.plan
            search_results = state.search_results
            key_findings = state.key_findings
            report = state.final_report
        else:
            plan = state.get("plan")
            search_results = state.get("search_results", [])
            key_findings = state.get("key_findings", [])
            report = state.get("final_report", "")
            
        plan_desc = getattr(plan, "goal", "No plan") if plan else "No plan"
        if plan and hasattr(plan, "search_queries"):
            queries = [getattr(q, "query", q) for q in plan.search_queries]
        else:
            queries = []
            
        urls = []
        if search_results:
            urls = [getattr(r, "url", r.get("url") if isinstance(r, dict) else "") for r in search_results]
            
        with open("single_query_evidence.md", "w", encoding="utf-8") as f:
            f.write(f"# Runtime Evidence\n\n")
            f.write(f"**Execution Time:** {execution_time:.2f} seconds\n\n")
            f.write(f"**Research Plan Goal:** {plan_desc}\n\n")
            f.write(f"**Search Queries Generated:** {queries}\n\n")
            f.write(f"**Source URLs:** {urls}\n\n")
            f.write(f"**Key Findings Count:** {len(key_findings)}\n")
            for finding in key_findings:
                f.write(f"- {finding}\n")
            f.write(f"\n**Final Report Length:** {len(report)} characters\n")
        print("Agent run complete. Evidence saved to single_query_evidence.md")
    except Exception as e:
        print(f"Agent run failed: {e}")

def run_chainlit():
    print("Testing Chainlit Boot...")
    try:
        proc = subprocess.Popen(["chainlit", "run", "app.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        # Wait up to 10 seconds for the server to start
        started = False
        url = ""
        port = ""
        start_wait = time.time()
        while time.time() - start_wait < 15:
            if proc.poll() is not None:
                # Process exited early
                break
            line = proc.stdout.readline()
            if "Your app is available at" in line:
                started = True
                url = line.split("at")[-1].strip()
                port = url.split(":")[-1].replace("/", "")
                break
        
        # Kill the chainlit process
        proc.kill()
        
        with open("chainlit_boot_evidence.md", "w", encoding="utf-8") as f:
            f.write(f"# Chainlit Boot Evidence\n\n")
            f.write(f"**Server Starts:** {'Yes' if started else 'No'}\n")
            if started:
                f.write(f"**Port Number:** {port}\n")
                f.write(f"**Browser-accessible URL:** {url}\n")
                f.write(f"**No startup exceptions:** Yes\n")
            else:
                _, err = proc.communicate()
                f.write(f"**No startup exceptions:** No (Server failed to start or timed out)\n")
                f.write(f"**Error Log:**\n```\n{err}\n```\n")
        print("Chainlit test complete. Evidence saved to chainlit_boot_evidence.md")
    except Exception as e:
        print(f"Chainlit boot failed: {e}")

if __name__ == "__main__":
    asyncio.run(run_agent())
    run_chainlit()

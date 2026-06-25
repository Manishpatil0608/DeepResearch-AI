import os
import subprocess
from dotenv import load_dotenv

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

def main():
    load_dotenv()
    
    with open("gemini_validation_6d.txt", "w", encoding="utf-8") as f:
        # STEP 1
        res1 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name); print(\'Search:\', config.search_provider)"')
        f.write("=== STEP 1 ===\n")
        f.write("STDOUT:\n" + res1.stdout + "\nSTDERR:\n" + res1.stderr + "\n\n")
        
        # STEP 2
        res2 = run('python -c "from src.agents import get_llm; llm=get_llm(); print(type(llm).__name__); print(llm.model)"')
        f.write("=== STEP 2 ===\n")
        f.write("STDOUT:\n" + res2.stdout + "\nSTDERR:\n" + res2.stderr + "\n\n")
        
        # STEP 3
        res3 = run('python -c "from src.graph import create_research_graph; create_research_graph(); print(\'GRAPH_OK\')"')
        f.write("=== STEP 3 ===\n")
        f.write("STDOUT:\n" + res3.stdout + "\nSTDERR:\n" + res3.stderr + "\n\n")
        
        # STEP 4
        res4 = run('python main.py "What is Agentic AI?"')
        f.write("=== STEP 4 ===\n")
        f.write("STDOUT:\n" + res4.stdout + "\nSTDERR:\n" + res4.stderr + "\n\n")
        
        # STEP 5
        res5 = run('python -c "from src.utils.tools import get_search_tool; tool=get_search_tool(); print(type(tool.providers[0]).__name__)"')
        f.write("=== STEP 5 ===\n")
        f.write("STDOUT:\n" + res5.stdout + "\nSTDERR:\n" + res5.stderr + "\n\n")

if __name__ == "__main__":
    main()

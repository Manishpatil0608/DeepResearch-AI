import os
import subprocess
from dotenv import load_dotenv

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

def main():
    load_dotenv()
    
    with open("ollama_verification.txt", "w", encoding="utf-8") as f:
        # STEP 1
        res1 = run("ollama --version")
        f.write("=== ollama --version ===\n")
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        # STEP 2
        res2 = run("ollama list")
        f.write("=== ollama list ===\n")
        f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
        
        # STEP 3
        res3 = run("pip show langchain-ollama")
        f.write("=== pip show langchain-ollama ===\n")
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # STEP 4
        res4 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name)"')
        f.write("=== config validation ===\n")
        f.write("STDOUT:\n" + res4.stdout.strip() + "\nSTDERR:\n" + res4.stderr.strip() + "\n\n")
        
        # STEP 5
        res5 = run('python -c "from src.agents import get_llm; llm=get_llm(); print(type(llm).__name__)"')
        f.write("=== factory validation ===\n")
        f.write("STDOUT:\n" + res5.stdout.strip() + "\nSTDERR:\n" + res5.stderr.strip() + "\n\n")
        
        # STEP 6
        res6 = run('python main.py "What is Agentic AI?"')
        f.write("=== main.py execution ===\n")
        f.write("STDOUT:\n" + res6.stdout.strip() + "\nSTDERR:\n" + res6.stderr.strip() + "\n\n")

if __name__ == "__main__":
    main()

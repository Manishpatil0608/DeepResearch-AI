import os
import subprocess
import time
from dotenv import load_dotenv

OLLAMA_EXE = r"C:\Users\manis\AppData\Local\Programs\Ollama\ollama.exe"

def run(cmd, timeout=30):
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return res
    except subprocess.TimeoutExpired as e:
        class FakeRes:
            stdout = e.stdout if e.stdout else ""
            stderr = (e.stderr + f"\nTIMEOUT EXPIRED AFTER {timeout}s") if e.stderr else f"TIMEOUT EXPIRED AFTER {timeout}s"
        return FakeRes()

def main():
    load_dotenv()
    
    with open("qwen3_8b_report.txt", "w", encoding="utf-8") as f:
        # Step 1
        res1 = run(f'"{OLLAMA_EXE}" list')
        f.write("=== OLLAMA LIST ===\n" + res1.stdout.strip() + "\n\n")
        
        # Step 2
        res2 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name)"')
        f.write("=== CONFIG ===\n" + res2.stdout.strip() + "\n\n")
        
        # Step 3
        res3 = run('python -c "from src.agents import get_llm; print(type(get_llm()).__name__)"')
        f.write("=== FACTORY ===\n" + res3.stdout.strip() + "\n\n")
        
        # Step 4
        res4 = run('pip show h2')
        f.write("=== H2 PACKAGE ===\n" + res4.stdout.strip() + "\n\n")
        
        # EXECUTION
        f.write("=== EXECUTION ===\n")
        start = time.time()
        res5 = run('python -u main.py "What is Agentic AI?"', timeout=600)
        dur = time.time() - start
        f.write(f"RUNTIME: {dur:.2f}s\n")
        f.write("STDOUT:\n" + res5.stdout.strip() + "\n")
        f.write("STDERR:\n" + res5.stderr.strip() + "\n")

if __name__ == "__main__":
    main()

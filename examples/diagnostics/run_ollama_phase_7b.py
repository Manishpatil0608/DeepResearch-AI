import os
import subprocess
from dotenv import load_dotenv

OLLAMA_EXE = r"C:\Users\manis\AppData\Local\Programs\Ollama\ollama.exe"

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

def main():
    load_dotenv()
    
    with open("ollama_7b_verification.txt", "w", encoding="utf-8") as f:
        # STEP 1: Check list
        res1 = run(f'"{OLLAMA_EXE}" list')
        f.write("=== ollama list ===\n")
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        has_llama3 = "llama3" in res1.stdout
        
        if has_llama3:
            # STEP 2: Run prompt
            res2 = run(f'"{OLLAMA_EXE}" run llama3 "What is Agentic AI?"')
            f.write("=== ollama run llama3 ===\n")
            f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
            
        # STEP 3: Config check
        res3 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name)"')
        f.write("=== config validation ===\n")
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # STEP 4: Factory check
        res4 = run('python -c "from src.agents import get_llm; llm=get_llm(); print(type(llm).__name__)"')
        f.write("=== factory validation ===\n")
        f.write("STDOUT:\n" + res4.stdout.strip() + "\nSTDERR:\n" + res4.stderr.strip() + "\n\n")
        
        # STEP 5: main.py
        if has_llama3:
            res5 = run('python main.py "What is Agentic AI?"')
            f.write("=== main.py execution ===\n")
            f.write("STDOUT:\n" + res5.stdout.strip() + "\nSTDERR:\n" + res5.stderr.strip() + "\n\n")

if __name__ == "__main__":
    main()

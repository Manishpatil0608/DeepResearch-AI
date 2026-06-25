import os
import subprocess
from dotenv import load_dotenv

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

def main():
    load_dotenv()
    
    with open("gemini_validation_6g.txt", "w", encoding="utf-8") as f:
        # STEP 1
        res1 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name)"')
        f.write("=== STEP 1 ===\n")
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        # STEP 2
        res2 = run('python -c "from src.agents import get_llm; llm=get_llm(); print(type(llm).__name__); print(llm.model)"')
        f.write("=== STEP 2 ===\n")
        f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
        
        # STEP 3
        res3 = run('python main.py "What is Agentic AI?"')
        f.write("=== STEP 3 ===\n")
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # Check report
        if os.path.exists("report.md"):
            with open("report.md", "r", encoding="utf-8") as r:
                f.write(f"REPORT LENGTH: {len(r.read())}\n")
        else:
            f.write("REPORT LENGTH: 0\n")

if __name__ == "__main__":
    main()

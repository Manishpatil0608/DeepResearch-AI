import os
import subprocess
from dotenv import load_dotenv

def run(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res

def main():
    load_dotenv()
    
    with open("gemini_routing_verification.txt", "w", encoding="utf-8") as f:
        # VERIFICATION 1
        res1 = run('python -c "from src.config import config; print(config.model_name)"')
        f.write("=== VERIFICATION 1 ===\n")
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        # VERIFICATION 2
        res2 = run('python -c "from src.agents import get_llm; llm=get_llm(); print(type(llm).__name__); print(llm.model)"')
        f.write("=== VERIFICATION 2 ===\n")
        f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
        
        # END-TO-END TEST
        res3 = run('python main.py "What is Agentic AI?"')
        f.write("=== END-TO-END TEST ===\n")
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # Check report
        if os.path.exists("report.md"):
            with open("report.md", "r", encoding="utf-8") as r:
                f.write(f"REPORT LENGTH: {len(r.read())}\n")
        else:
            f.write("REPORT LENGTH: 0\n")

if __name__ == "__main__":
    main()

import os
import subprocess
import time
from dotenv import load_dotenv

def run(cmd, timeout=30):
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return res
    except subprocess.TimeoutExpired as e:
        class FakeRes:
            stdout = e.stdout if e.stdout else ""
            stderr = (e.stderr + "\nTIMEOUT EXPIRED") if e.stderr else "TIMEOUT EXPIRED"
        return FakeRes()

def main():
    load_dotenv()
    
    with open("qwen3_validation_7c.txt", "w", encoding="utf-8") as f:
        # STEP 1: Config
        f.write("=== config validation ===\n")
        res1 = run('python -c "from src.config import config; print(\'Provider:\', config.llm_provider); print(\'Model:\', config.model_name)"')
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        # STEP 2: Factory
        f.write("=== factory validation ===\n")
        res2 = run('python -c "from src.agents import get_llm; print(type(get_llm()).__name__)"')
        f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
        
        # STEP 3: main.py execution
        f.write("=== main.py execution ===\n")
        start_time = time.time()
        res3 = run('python main.py "What is Agentic AI?"', timeout=180)
        duration = time.time() - start_time
        f.write(f"DURATION: {duration:.2f} seconds\n")
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # Check report
        if os.path.exists("report.md"):
            with open("report.md", "r", encoding="utf-8") as r:
                f.write(f"REPORT LENGTH: {len(r.read())}\n")
        else:
            f.write("REPORT LENGTH: 0\n")

if __name__ == "__main__":
    main()

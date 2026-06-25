import os
import subprocess
import urllib.request
import urllib.error
from dotenv import load_dotenv

OLLAMA_EXE = r"C:\Users\manis\AppData\Local\Programs\Ollama\ollama.exe"

def run(cmd):
    try:
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        return res
    except subprocess.TimeoutExpired as e:
        class FakeRes:
            stdout = ""
            stderr = "TIMEOUT EXPIRED"
        return FakeRes()

def check_port():
    try:
        req = urllib.request.Request("http://127.0.0.1:11434/")
        with urllib.request.urlopen(req, timeout=5) as response:
            return f"Port 11434 responding: {response.read().decode('utf-8')}"
    except Exception as e:
        return f"Port 11434 error: {e}"

def main():
    load_dotenv()
    
    with open("ollama_investigation_7b.txt", "w", encoding="utf-8") as f:
        # Check port
        f.write("=== Port 11434 Status ===\n")
        f.write(check_port() + "\n\n")
        
        # ollama list
        f.write("=== ollama list ===\n")
        res1 = run(f'"{OLLAMA_EXE}" list')
        f.write("STDOUT:\n" + res1.stdout.strip() + "\nSTDERR:\n" + res1.stderr.strip() + "\n\n")
        
        # Factory check
        f.write("=== Factory Check ===\n")
        res2 = run('python -c "from src.agents import get_llm; print(type(get_llm()).__name__)"')
        f.write("STDOUT:\n" + res2.stdout.strip() + "\nSTDERR:\n" + res2.stderr.strip() + "\n\n")
        
        # Run main.py
        f.write("=== main.py execution ===\n")
        res3 = run('python main.py "What is Agentic AI?"')
        f.write("STDOUT:\n" + res3.stdout.strip() + "\nSTDERR:\n" + res3.stderr.strip() + "\n\n")
        
        # Check report
        if os.path.exists("report.md"):
            with open("report.md", "r", encoding="utf-8") as r:
                f.write(f"REPORT LENGTH: {len(r.read())}\n")
        else:
            f.write("REPORT LENGTH: 0\n")

if __name__ == "__main__":
    main()

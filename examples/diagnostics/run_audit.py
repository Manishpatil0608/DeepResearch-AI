import subprocess
import os
import time
from dotenv import load_dotenv

def run(cmd):
    print(f"\n=============================\nRunning: {cmd}\n=============================")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print("STDOUT:\n" + res.stdout)
    if res.stderr:
        print("STDERR:\n" + res.stderr)
    return res

def main():
    # 1. Verify dependencies
    run("pip show langchain-openai tavily-python chainlit")
    run('python -c "import langchain_openai, tavily, chainlit; print(\'IMPORTS OK\')"')
    
    # 2. Verify environment loading
    run('python -c "import os; from dotenv import load_dotenv; load_dotenv(); print(\'LLM_PROVIDER:\', os.getenv(\'LLM_PROVIDER\')); print(\'SEARCH_PROVIDER:\', os.getenv(\'SEARCH_PROVIDER\'))"')
    
    # Load env vars so subprocesses inherit them
    load_dotenv()

    # 3. Verify OpenAI provider routing
    run('python main.py "What is Agentic AI?"')

    # 5. Verify Chainlit startup
    print("\n=============================\nRunning: chainlit run app.py -w\n=============================")
    try:
        proc = subprocess.Popen(["chainlit", "run", "app.py", "-w"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        time.sleep(10)
        proc.kill()
        out, err = proc.communicate()
        print("STDOUT:\n" + out)
        if err:
            print("STDERR:\n" + err)
    except Exception as e:
        print(f"Chainlit failed: {e}")

if __name__ == "__main__":
    main()

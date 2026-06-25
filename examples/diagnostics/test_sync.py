import time
from langchain_ollama import ChatOllama

def main():
    llm = ChatOllama(model="qwen3:8b")
    short_prompt = "What is Agentic AI?"
    print("\n--- SYNC SHORT ---")
    start = time.time()
    try:
        res = llm.invoke(short_prompt)
        dur = time.time() - start
        print(f"Status: SUCCESS\nDuration: {dur:.2f}s\nLength: {len(res.content)}")
    except Exception as e:
        print(f"Status: FAILED ({type(e).__name__}: {e})")

if __name__ == "__main__":
    main()

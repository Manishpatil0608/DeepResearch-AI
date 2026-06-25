import time
import requests
from langchain_ollama import ChatOllama
import sys

MODEL = "qwen3:8b"
URL = "http://127.0.0.1:11434/api/generate"

def test_raw_ollama(prompt, label):
    print(f"\n--- RAW OLLAMA: {label} ---")
    start = time.time()
    try:
        response = requests.post(URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }, timeout=180)
        dur = time.time() - start
        if response.status_code == 200:
            print(f"SUCCESS | Dur: {dur:.2f}s | Len: {len(response.json().get('response', ''))}")
        else:
            print(f"FAILED (Status {response.status_code})")
    except Exception as e:
        print(f"FAILED (Exception: {type(e).__name__}: {e})")

def test_chat_ollama(prompt, label):
    print(f"\n--- CHATOLLAMA: {label} ---")
    llm = ChatOllama(model=MODEL)
    start = time.time()
    try:
        # Wrap with a custom timeout using concurrent.futures to prevent indefinite hang
        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor() as executor:
            future = executor.submit(llm.invoke, prompt)
            res = future.result(timeout=180)
        dur = time.time() - start
        print(f"SUCCESS | Dur: {dur:.2f}s | Len: {len(res.content)}")
    except concurrent.futures.TimeoutError:
        print(f"FAILED (Timeout after 180s)")
    except Exception as e:
        print(f"FAILED (Exception: {type(e).__name__}: {e})")

def main():
    short_prompt = "What is Agentic AI?"
    med_prompt = "Explain Agentic AI in detail. " * 50
    large_prompt = "Explain Agentic AI in detail. " * 500
    
    test_raw_ollama(short_prompt, "Short Prompt")
    test_chat_ollama(short_prompt, "Short Prompt")
    
    test_raw_ollama(med_prompt, "Medium Prompt")
    test_chat_ollama(med_prompt, "Medium Prompt")
    
    test_raw_ollama(large_prompt, "Large Prompt")
    test_chat_ollama(large_prompt, "Large Prompt")

if __name__ == "__main__":
    main()

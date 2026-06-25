import time
import subprocess
import requests

def test_1():
    print("=== TEST 1: RAW OLLAMA CLI ===")
    start = time.time()
    try:
        res = subprocess.run([
            r"C:\Users\manis\AppData\Local\Programs\Ollama\ollama.exe", 
            "run", "llama3", "Hello"
        ], capture_output=True, text=True, timeout=120)
        dur = time.time() - start
        print(f"Duration: {dur:.2f}s")
        print(f"Output Length: {len(res.stdout.strip())}")
        print(f"Response Received? {'Yes' if res.stdout.strip() else 'No'}")
        print(f"Sample: {res.stdout.strip()[:100]}")
    except Exception as e:
        print(f"FAILED: {e}")

def test_2():
    print("\n=== TEST 2: RAW OLLAMA REST API ===")
    start = time.time()
    try:
        payload = {
            "model": "llama3",
            "prompt": "Hello",
            "stream": False
        }
        resp = requests.post("http://127.0.0.1:11434/api/generate", json=payload, timeout=120)
        dur = time.time() - start
        print(f"Duration: {dur:.2f}s")
        print(f"Status Code: {resp.status_code}")
        if resp.status_code == 200:
            data = resp.json()
            response_text = data.get("response", "")
            print(f"Full Response Length: {len(response_text)}")
            print(f"Sample: {response_text[:100]}")
        else:
            print(f"Full Response: {resp.text[:200]}")
    except Exception as e:
        print(f"FAILED: {e}")

if __name__ == "__main__":
    test_1()
    test_2()

import requests
import time

def test_model(model):
    print(f"Testing {model}...")
    start = time.time()
    try:
        response = requests.post("http://127.0.0.1:11434/api/generate", json={
            "model": model,
            "prompt": "Hello",
            "stream": False
        }, timeout=300)
        dur = time.time() - start
        print(f"{model} Status: {response.status_code} | Dur: {dur:.2f}s")
        if response.status_code == 200:
            print(f"Response: {response.json().get('response')[:50]}")
    except Exception as e:
        print(f"{model} FAILED: {e}")

test_model("llama3:latest")
test_model("qwen3:8b")
test_model("qwen3:4b")

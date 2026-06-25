import requests
import time

payload = {
    "model": "qwen3:4b",
    "messages": [{"role": "user", "content": "Respond with a JSON object: {\"test\": 123}"}],
    "stream": False
}

start = time.time()
resp = requests.post("http://127.0.0.1:11434/api/chat", json=payload, timeout=600)
dur = time.time() - start
print(f"Dur: {dur:.2f}s")
print(resp.json())

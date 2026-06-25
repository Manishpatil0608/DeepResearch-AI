import time
from langchain_ollama import ChatOllama

print("=== TEST 3: LANGCHAIN ONLY ===")
start = time.time()
try:
    llm = ChatOllama(model="llama3")
    res = llm.invoke("Hello")
    dur = time.time() - start
    print(f"Duration: {dur:.2f}s")
    print(f"Response Received? Yes")
    print(f"Output Length: {len(res.content)}")
    print(f"Sample: {res.content[:100]}")
except Exception as e:
    dur = time.time() - start
    print(f"Duration before failure: {dur:.2f}s")
    print(f"FAILED: {e}")

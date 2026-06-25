import os
import requests
from dotenv import load_dotenv

def main():
    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("No GOOGLE_API_KEY found.")
        return
    
    # Check 1: List models
    print("=== Model List Test ===")
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    resp = requests.get(url)
    if resp.status_code == 200:
        data = resp.json()
        models = [m['name'] for m in data.get('models', [])]
        print(f"Authentication SUCCESS. Found {len(models)} models.")
        if "models/gemini-2.0-flash" in models:
            print("models/gemini-2.0-flash is available in the list.")
        else:
            print("models/gemini-2.0-flash is MISSING from the list.")
            print("Available models:", [m for m in models if 'gemini' in m])
    else:
        print(f"Authentication FAILED or API disabled. Status: {resp.status_code}")
        print(resp.text)
        return

    # Check 2: Try a basic generation request to gemini-2.0-flash
    print("\n=== Generation Test (gemini-2.0-flash) ===")
    generate_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": "Hello"}]}]
    }
    resp2 = requests.post(generate_url, json=payload)
    if resp2.status_code == 200:
        print("Generation SUCCESS. Quota is available.")
    else:
        print(f"Generation FAILED. Status: {resp2.status_code}")
        print("Error Details:")
        print(resp2.text)

    # Check 3: Try generation request to gemini-1.5-flash
    print("\n=== Generation Test (gemini-1.5-flash) ===")
    generate_url_15 = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
    resp3 = requests.post(generate_url_15, json=payload)
    if resp3.status_code == 200:
        print("Generation SUCCESS for gemini-1.5-flash. Quota is available.")
    else:
        print(f"Generation FAILED for gemini-1.5-flash. Status: {resp3.status_code}")
        print("Error Details:")
        print(resp3.text)

if __name__ == "__main__":
    main()

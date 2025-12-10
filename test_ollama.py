# test_ollama.py - Test Ollama connectivity
from ollama import chat
import json
import time

def test_ollama():
    print("Testing Ollama connection...")
    
    try:
        # Simple test
        start = time.time()
        resp = chat(
            model="llama3.2:3b", 
            messages=[{"role": "user", "content": "Say 'hello' in JSON format"}],
            options={"temperature": 0}
        )
        elapsed = time.time() - start
        
        print(f"[OK] Ollama responded in {elapsed:.2f}s")
        print(f"Response: {resp['message']['content']}")
        
        # Test JSON parsing
        try:
            json.loads(resp['message']['content'])
            print("[OK] JSON parsing works")
        except:
            print("[FAIL] JSON parsing failed")
            
    except Exception as e:
        print(f"[FAIL] Ollama test failed: {e}")

if __name__ == "__main__":
    test_ollama()
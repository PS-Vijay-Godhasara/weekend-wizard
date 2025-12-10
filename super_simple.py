# super_simple.py - Absolute minimal test
print("Starting...")

print("Testing imports...")
import requests
print("requests imported")

import ollama
print("ollama imported")

print("Testing weather...")
r = requests.get('https://httpbin.org/get', timeout=5)
print(f"HTTP test: {r.status_code}")

print("Testing ollama...")
resp = ollama.chat(model='llama3.2:3b', messages=[{'role': 'user', 'content': 'hi'}])
print(f"Ollama test: {resp['message']['content'][:20]}...")

print("All tests passed!")
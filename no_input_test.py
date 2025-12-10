# no_input_test.py - Test without user input
import requests
from ollama import chat
import sys

def main():
    print("Testing without user input...")
    
    # Skip input, use hardcoded question
    user_input = "What's the temperature?"
    print(f"Question: '{user_input}'")
    
    print("Step 1: Weather API...")
    sys.stdout.flush()
    try:
        r = requests.get('https://api.open-meteo.com/v1/forecast', 
            params={'latitude': 37.7749, 'longitude': -122.4194, 'current': 'temperature_2m', 'timezone': 'auto'}, 
            timeout=5)
        weather = r.json()
        temp = weather.get('current', {}).get('temperature_2m', 'unknown')
        print(f"Weather: {temp}°C")
    except Exception as e:
        print(f"Weather failed: {e}")
        temp = "unknown"
    
    print("Step 2: Ollama...")
    sys.stdout.flush()
    try:
        messages = [
            {"role": "system", "content": "Be brief."},
            {"role": "user", "content": f"Temperature is {temp}°C. {user_input}"}
        ]
        resp = chat(model='llama3.2:3b', messages=messages, options={"temperature": 0.1})
        answer = resp['message']['content']
        print(f"Answer: {answer}")
    except Exception as e:
        print(f"Ollama failed: {e}")
    
    print("Complete!")

if __name__ == "__main__":
    main()
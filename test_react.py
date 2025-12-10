# test_react.py - Test ReAct loop specifically
from ollama import chat
import json

SYSTEM = (
    "You are a helpful assistant with access to tools. You MUST use tools to get real data.\n"
    "Available tools: get_weather, city_to_coords, book_recs, random_joke, random_dog, trivia\n"
    "For weather questions, you MUST call get_weather tool first.\n"
    "To call a tool, respond with JSON: {\"action\":\"tool_name\",\"args\":{...}}\n"
    "To give final answer, respond with JSON: {\"action\":\"final\",\"answer\":\"...\"}\n"
    "Never make up data - always use tools for real information."
)

def test_react():
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "What's the temperature now at (37.7749, -122.4194)? Keep it brief"}
    ]
    
    print("Testing ReAct response...")
    resp = chat(model="llama3.2:3b", messages=messages, options={"temperature": 0.2})
    txt = resp["message"]["content"]
    
    print(f"Raw response:\n{txt}")
    print("\n" + "="*50)
    
    try:
        parsed = json.loads(txt)
        print(f"Parsed JSON: {parsed}")
        return parsed
    except Exception as e:
        print(f"JSON parse failed: {e}")
        return None

if __name__ == "__main__":
    test_react()
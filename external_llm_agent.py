# external_llm_agent.py - Using free external LLM
import requests
import json
import sys

def call_free_llm(prompt):
    try:
        url = "https://api-inference.huggingface.co/models/google/flan-t5-small"

        payload = {
            "inputs": prompt
        }

        headers = {"Content-Type": "application/json"}

        print(f"[DEBUG] Calling external LLM with: {prompt}")
        response = requests.post(url, headers=headers, json=payload, timeout=15)

        response.raise_for_status()
        result = response.json()
        print(f"[DEBUG] LLM response: {result}")

        if isinstance(result, list) and len(result) > 0:
            return result[0].get('generated_text', 'No response')
        return str(result)

    except Exception as e:
        print(f"[DEBUG] LLM call failed: {e}")
        raise e


def simple_llm_fallback(prompt):
    """Simple rule-based responses as fallback"""
    prompt_lower = prompt.lower()
    
    if "weather" in prompt_lower:
        return "I'd need to check a weather API for current conditions. Try asking about weekend plans instead!"
    elif "hello" in prompt_lower or "hi" in prompt_lower:
        return "Hello! I'm your weekend planning assistant. How can I help you plan a great weekend?"
    elif "book" in prompt_lower:
        return "For books, I'd recommend checking your local library or bookstore for the latest releases!"
    elif "joke" in prompt_lower:
        return "Why don't scientists trust atoms? Because they make up everything!"
    else:
        return f"You asked about: {prompt}. I'm a simple weekend planner - try asking about weekend activities, books, or weather!"

def main():
    print("=== External LLM Weekend Wizard ===")
    print("Using free external LLM API...")
    
    while True:
        try:
            print("\n" + "="*50)
            user_input = "hello"
            print(f"[DEBUG] Received: '{user_input}'")
            
            if not user_input:
                continue
                
            if user_input.lower() in {"exit", "quit", "q", "bye"}:
                print("Goodbye!")
                break
            
            print("[DEBUG] Processing request...")
            
            # Try external LLM first, fallback to simple responses
            try:
                response = call_free_llm(user_input)
                print(f"\nAgent (External LLM): {response}")
            except:
                print("[DEBUG] External LLM failed, using fallback...")
                response = simple_llm_fallback(user_input)
                print(f"\nAgent (Fallback): {response}")
                
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"[DEBUG] Error: {e}")
            continue

if __name__ == "__main__":
    main()
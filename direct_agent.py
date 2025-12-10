# direct_agent.py - Direct API calls without MCP
import requests
from ollama import chat

def get_weather_direct(lat, lon):
    """Call weather API directly"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,weather_code,wind_speed_10m",
        "timezone": "auto",
    }
    r = requests.get(url, params=params, timeout=20)
    return r.json().get("current", {})

def main():
    print("Direct API Agent (no MCP)")
    
    while True:
        user_input = input("\nYou: ").strip()
        if not user_input or user_input.lower() in {"exit", "quit"}:
            break
            
        try:
            # Get weather data directly
            print("Getting weather...")
            weather = get_weather_direct(37.7749, -122.4194)
            print(f"Weather received: {weather}")
            temp = weather.get("temperature_2m", "unknown")
            print(f"Temperature: {temp}")
            
            # Call LLM with weather data
            print("Calling LLM...")
            messages = [
                {"role": "system", "content": "You are a helpful assistant. Be brief."},
                {"role": "user", "content": f"The temperature is {temp}°C. {user_input}"}
            ]
            print(f"Messages: {messages}")
            
            resp = chat(model="llama3.2:3b", messages=messages, options={"temperature": 0.1})
            print(f"LLM response received")
            answer = resp["message"]["content"]
            
            print(f"\nAgent: {answer}")
            
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    main()
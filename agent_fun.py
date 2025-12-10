# agent_fun.py
import asyncio, json, sys
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from ollama import chat

def safe_input(prompt):
    """Windows-compatible input function"""
    try:
        print(prompt, end='', flush=True)
        return sys.stdin.readline().strip()
    except (UnicodeDecodeError, KeyboardInterrupt):
        return ""

async def main():
    exit_stack = AsyncExitStack()
    stdio = await exit_stack.enter_async_context(
        stdio_client(StdioServerParameters(command="python", args=["server_fun.py"]))
    )
    r_in, w_out = stdio
    session = await exit_stack.enter_async_context(ClientSession(r_in, w_out))
    await session.initialize()

    tools = (await session.list_tools()).tools
    print("Connected tools:", [t.name for t in tools])

    try:
        while True:
            user_input = safe_input("\nYou: ")
            if not user_input or user_input.lower() in {"exit", "quit"}:
                break
            
            try:
                # Handle different types of requests
                if "temperature" in user_input.lower() or "weather" in user_input.lower():
                    result = await session.call_tool("get_weather", {"latitude": 37.7749, "longitude": -122.4194})
                    weather_data = json.loads(result.content[0].text)
                    temp = weather_data.get("temperature_2m", "unknown")
                    context = f"The current temperature is {temp}°C."
                    
                elif "joke" in user_input.lower():
                    result = await session.call_tool("random_joke", {})
                    joke_data = json.loads(result.content[0].text)
                    context = f"Here's a joke: {joke_data.get('joke', '')}"
                    
                elif "dog" in user_input.lower():
                    result = await session.call_tool("random_dog", {})
                    dog_data = json.loads(result.content[0].text)
                    context = f"Here's a dog photo: {dog_data.get('message', '')}"
                    
                else:
                    context = "I'm a helpful weekend assistant."
                
                # Generate response
                messages = [
                    {"role": "system", "content": "You are a cheerful weekend helper. Be brief and friendly."},
                    {"role": "user", "content": f"{context} User asked: {user_input}"}
                ]
                
                resp = chat(model="llama3.2:3b", messages=messages, options={"temperature": 0.3})
                print(f"\nAgent: {resp['message']['content']}")
                
            except Exception as e:
                print(f"\nAgent: Sorry, I encountered an error: {e}")
                
    finally:
        await exit_stack.aclose()

if __name__ == "__main__":
    asyncio.run(main())
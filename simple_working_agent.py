# simple_working_agent.py - Simplified working version
import asyncio, json
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from ollama import chat

async def main():
    # Setup MCP connection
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
            user_input = input("\nYou: ").strip()
            if not user_input or user_input.lower() in {"exit", "quit"}:
                break
            
            # Step 1: Get weather data
            print("Getting weather data...")
            try:
                result = await session.call_tool("get_weather", {"latitude": 37.7749, "longitude": -122.4194})
                weather_json = result.content[0].text
                weather_data = json.loads(weather_json)
                temp = weather_data.get("temperature_2m", "unknown")
                print(f"Temperature: {temp}°C")
            except Exception as e:
                print(f"Weather error: {e}")
                temp = "unknown"
            
            # Step 2: Generate response with LLM
            print("Generating response...")
            try:
                messages = [
                    {"role": "system", "content": "You are a helpful weather assistant. Be brief and friendly."},
                    {"role": "user", "content": f"The current temperature is {temp}°C. User asked: {user_input}"}
                ]
                
                resp = chat(model="llama3.2:3b", messages=messages, options={"temperature": 0.3})
                answer = resp["message"]["content"]
                print(f"\nAgent: {answer}")
                
            except Exception as e:
                print(f"LLM error: {e}")
                print(f"\nAgent: The current temperature is {temp}°C.")
                
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await exit_stack.aclose()

if __name__ == "__main__":
    asyncio.run(main())
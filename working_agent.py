# working_agent.py - Fixed version with better input handling
import asyncio, json, sys
from typing import Dict, Any, List
from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from ollama import chat

SYSTEM = (
    "You are a helpful assistant with access to tools. You MUST use tools to get real data.\n"
    "Available tools: get_weather(latitude, longitude), city_to_coords(city), book_recs(topic), random_joke(), random_dog(), trivia()\n"
    "For weather questions, you MUST call get_weather tool first with latitude and longitude parameters.\n"
    "To call a tool, respond with JSON: {\"action\":\"tool_name\",\"args\":{...}}\n"
    "To give final answer, respond with JSON: {\"action\":\"final\",\"answer\":\"...\"}\n"
    "After calling a tool, you MUST give a final answer based on the tool result.\n"
    "Never make up data - always use tools for real information."
)

def safe_input(prompt):
    """Safe input function that handles encoding issues"""
    try:
        print(prompt, end='', flush=True)
        return sys.stdin.readline().strip()
    except (UnicodeDecodeError, KeyboardInterrupt):
        return ""

def llm_json(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    try:
        resp = chat(model="llama3.2:3b", messages=messages, options={"temperature": 0.1})
        txt = resp["message"]["content"]
        print(f"[DEBUG] LLM returned: {txt}")
        return json.loads(txt)
    except json.JSONDecodeError as e:
        print(f"[DEBUG] JSON parse failed: {e}")
        print(f"[DEBUG] Raw text: {txt}")
        return {"action": "final", "answer": "Sorry, I had trouble processing that request."}
    except Exception as e:
        print(f"[DEBUG] LLM error: {e}")
        return {"action": "final", "answer": f"Error: {e}"}

async def main():
    server_path = sys.argv[1] if len(sys.argv) > 1 else "server_fun.py"
    exit_stack = AsyncExitStack()
    
    try:
        stdio = await exit_stack.enter_async_context(
            stdio_client(StdioServerParameters(command="python", args=[server_path]))
        )
        r_in, w_out = stdio
        session = await exit_stack.enter_async_context(ClientSession(r_in, w_out))
        await session.initialize()

        tools = (await session.list_tools()).tools
        tool_index = {t.name: t for t in tools}
        print("Connected tools:", list(tool_index.keys()))

        history = [{"role": "system", "content": SYSTEM}]
        
        while True:
            user = safe_input("\nYou: ")
            if not user or user.lower() in {"exit", "quit"}:
                break
                
            history.append({"role": "user", "content": user})

            for step in range(4):
                # Keep only recent history to avoid context overflow
                recent_history = history[-10:] if len(history) > 10 else history
                decision = llm_json(recent_history)
                
                if decision.get("action") == "final":
                    answer = decision.get("answer", "")
                    print(f"\nAgent: {answer}")
                    history.append({"role": "assistant", "content": answer})
                    break
                
                print(f"[DEBUG] Decision: {decision}")

                tname = decision.get("action")
                args = decision.get("args", {})
                
                if tname not in tool_index:
                    history.append({"role": "assistant", "content": f"(unknown tool {tname})"})
                    continue

                # Fix parameter names
                if tname == "get_weather":
                    if "lat" in args: args["latitude"] = args.pop("lat")
                    if "lon" in args: args["longitude"] = args.pop("lon")

                try:
                    print(f"[DEBUG] Calling tool: {tname} with {args}")
                    result = await session.call_tool(tname, args)
                    payload = result.content[0].text if result.content else result.model_dump_json()
                    print(f"[DEBUG] Tool result: {payload[:100]}...")
                    
                    # Parse the weather data to extract temperature
                    if tname == "get_weather":
                        try:
                            weather_data = json.loads(payload)
                            temp = weather_data.get("temperature_2m", "unknown")
                            simplified_result = f"Current temperature: {temp}°C"
                        except:
                            simplified_result = payload
                    else:
                        simplified_result = payload
                    
                    history.append({"role": "assistant", "content": f"[tool:{tname}] {simplified_result}"})
                except Exception as e:
                    print(f"[DEBUG] Tool error: {e}")
                    history.append({"role": "assistant", "content": f"[tool:{tname}] Error: {e}"})
                    
    except Exception as e:
        print(f"Error: {e}")
    finally:
        await exit_stack.aclose()

if __name__ == "__main__":
    asyncio.run(main())
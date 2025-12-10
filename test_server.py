# test_server.py - Test MCP server tools directly
import asyncio
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_server():
    print("Testing MCP server...")
    
    exit_stack = AsyncExitStack()
    try:
        stdio = await exit_stack.enter_async_context(
            stdio_client(StdioServerParameters(command="python", args=["server_fun.py"]))
        )
        print("[OK] Server started")
        
        r_in, w_out = stdio
        session = await exit_stack.enter_async_context(ClientSession(r_in, w_out))
        await session.initialize()
        print("[OK] Session initialized")

        tools = (await session.list_tools()).tools
        print(f"[OK] Found {len(tools)} tools: {[t.name for t in tools]}")
        
        # Test weather tool with your coordinates
        try:
            result = await session.call_tool("get_weather", {"latitude": 37.7749, "longitude": -122.4194})
            payload = result.content[0].text if result.content else result.model_dump_json()
            print(f"[OK] Weather tool works: {payload[:100]}...")
        except Exception as e:
            print(f"[FAIL] Weather tool failed: {e}")
            
    except Exception as e:
        print(f"[FAIL] Server test failed: {e}")
    finally:
        await exit_stack.aclose()

if __name__ == "__main__":
    asyncio.run(test_server())
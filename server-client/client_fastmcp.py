import asyncio
from fastmcp import Client

async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        if client.is_connected:
            print("Connected to koyel's MCP server")

        # 🔍 List available tools
        tools = await client.list_tools()
        print("\n--- Available Tools ---")
        for t in tools:
            print(f"{t.name}: {t.description}")

         # 📡 Call the "add" tool
        response = await client.call_tool("add", {"a": 15, "b": 17})
        print("\n--- Tool Response ---")
        print("15 + 17 =", response)

if __name__ == "__main__":
    asyncio.run(main())
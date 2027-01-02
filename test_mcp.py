import asyncio
from mcp import Client
from mcp_server import mcp

async def main():
    async with Client(mcp) as client:
        result = await client.call_tool("get_blocked_sessions", {})
        print(result.content[0].text)

asyncio.run(main())
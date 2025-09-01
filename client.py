import asyncio
from fastmcp import Client

client = Client("main.py")

async def call_tool(state: str):
    async with client:
        result = await client.call_tool("get_alerts", {"state": state})
        print(result)

asyncio.run(call_tool("NY"))

import asyncio
from fastmcp import Client

client = Client("http://localhost:8000/mcp")

async def call_tool(state: str):
    async with client:
        result = await client.call_tool("get_alerts", {"state": state})
        # result = await client.call_tool("get_forecast", {"latitude":{latitude}, "longitude":{longitude}})
        print(result)

asyncio.run(call_tool("PL"))

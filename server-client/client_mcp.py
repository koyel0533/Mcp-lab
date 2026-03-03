import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

#async-->enables a program to run multiple tasks concurrently within a single thread
async def main():
    #mcp do not use any localhost only use port number
    url="http://127.0.0.1:8000/mcp"
    #with uses file read
    async with streamable_http_client(url) as (read,write,get_session_id):
        async with ClientSession(read,write) as session:
            print("Before connected",get_session_id())
           #await--->This keyword is used inside an async def function to pause its execution until the awaited task (which must be an "awaitable" object) is complete. While paused, the event loop can switch to other active tasks.
            await session.initialize()
            sid=get_session_id()
            print("After connected",sid)
            result=await session.call_tool("add",{"a":11,"b":12})
            print("server result",result)

if __name__ == "__main__":
      asyncio.run(main())

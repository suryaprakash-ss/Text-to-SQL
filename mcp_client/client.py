# mcp_client/client.py

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import asyncio

client = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.7,
    api_key="YOUR_GROQ_API_KEY"
)

import os
server_params = StdioServerParameters(
    command="python",
    args=[os.path.abspath("C:/Users/VH0000805/Downloads/Training/08-10-2025 (Text-to-SQL)/mcp_server/server.py")],
)

async def run_agent(user_input: str):
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_react_agent(client, tools)
            agent_response = await agent.ainvoke({
                "messages": [
                    {"type": "human", "content": user_input}
                ]
            })
            return agent_response

if __name__ == "__main__":
    query = input("Ask your question: ")
    result = asyncio.run(run_agent(query))
    print(result)
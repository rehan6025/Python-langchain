""" Goal of this is to start a agent that calls tools from like the prev maths tools from a local mcp server running on same machine
"""

from langchain_google_genai import ChatGoogleGenerativeAI
import os
from langchain_mcp_adapters.client import MultiServerMCPClient
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from dotenv import load_dotenv
import asyncio



load_dotenv()


curr_dir = os.path.dirname(os.path.abspath(__file__))
server_path = os.path.join(curr_dir,"mcp_math_server.py")

server_params = StdioServerParameters(
    command="python",
    # Make sure to update to the full absolute path to your math_server.py file
    args=[server_path],
)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # Get tools
            tools = await load_mcp_tools(session)

            # Create and run the agent
            agent = create_agent(llm, tools)
            agent_response = await agent.ainvoke({"messages": "what's (3 + 5) x 12?"})
            print(agent_response)
            
    

if __name__ == "__main__":
    asyncio.run(main())

    # client = MultiServerMCPClient(
    #     {
    #         "math":{
    #             "command": "python",
    #             "args":[server_path],
    #             "transport":"stdio"
    #         }
    #     }
    # )
import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

load_dotenv()

# simple mathematical tools
@tool
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@tool
def sub(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b

@tool
def mul(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@tool
def div(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

tools = [add, sub, mul, div]

# 2. Initialize Gemini 
# It will automatically look for GOOGLE_API_KEY or GEMINI_API_KEY in your environment
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# 3. Create the tool-calling agent using LangGraph
agent = create_agent(llm, tools)

# 4. Execute the agent
if __name__ == "__main__":
    # A complex math query that forces the LLM to use the tools
    question = "If I have 15 apples, multiply that by 4, subtract 10, and then divide by 2, what is the result?"
    
    print(f"Question: {question}\n")
    print("Agent is thinking and calling tools...\n")
    
    # Invoke the agent with the user's message
    response = agent.invoke({"messages": [("user", question)]})
    
    # The final answer is the content of the last message in the chain
    final_answer = response["messages"][-1].content
    print(f"Final Answer: {final_answer}")
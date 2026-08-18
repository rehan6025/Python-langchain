# math_server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def sub(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b

@mcp.tool()
def mul(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
def div(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

if __name__ == "__main__":
    mcp.run(transport="stdio")
from fastmcp import FastMCP, Client

mcp = FastMCP(
    name="mcp_server"
)

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

### transport => stdio, http
mcp.run(transport="streamable-http")
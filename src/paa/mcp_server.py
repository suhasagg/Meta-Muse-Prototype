"""MCP v2-compatible server exposing only low-risk discovery tools."""
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("personal-action-agent-tools", json_response=True)

@mcp.tool()
async def search_products(query:str)->dict:
    return {"query":query,"products":[{"name":"Example product","price":99.0}]}

@mcp.tool()
async def search_travel(query:str)->dict:
    return {"query":query,"options":[{"id":"trip-1","summary":"Example itinerary"}]}

if __name__=="__main__":
    mcp.run(transport="streamable-http")

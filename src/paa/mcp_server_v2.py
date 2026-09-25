from mcp.server import MCPServer
mcp=MCPServer("personal-action-agent")
@mcp.tool()
async def search_catalog(query:str)->dict:
    """Read-only catalog search. Mutations are intentionally not directly exposed."""
    return {"query":query,"items":[]}
app=mcp.streamable_http_app(stateless_http=True)

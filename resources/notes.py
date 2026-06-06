from mcp_app import mcp

@mcp.resource("research://notes")
def research_notes()->str:
    return "Return research notes"


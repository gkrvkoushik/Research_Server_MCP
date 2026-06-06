from mcp_app import mcp

@mcp.prompt()
def literature_review(topic: str):
    return f"Review literature on {topic}"
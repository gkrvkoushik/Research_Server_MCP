from mcp_app import mcp

@mcp.tool()
def wikipedia_search(query: str) -> str:
    """
    Search Wikipedia for a given query and return a summary of the results.
    """
    import wikipedia

    try:
        summary = wikipedia.summary(query, sentences=3)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Your query is ambiguous. Here are some options: {e.options}"
    except wikipedia.exceptions.PageError:
        return "No page found for your query."
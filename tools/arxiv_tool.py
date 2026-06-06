from mcp_app import mcp

@mcp.tool()
def arxiv_search(query: str) -> str:
    """
    Search arXiv papers and return titles, authors, and summaries.
    """
    import arxiv

    search = arxiv.Search(
        query=query,
        max_results=3,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    client = arxiv.Client()

    papers = []

    for paper in client.results(search):
        papers.append(
            f"""
                Title: {paper.title}
                Authors: {', '.join(author.name for author in paper.authors)}
                Published: {paper.published.strftime('%Y-%m-%d')}
                Summary: {paper.summary[:800]}
                Link: {paper.entry_id}
            """
        )

    return "\n\n".join(papers)
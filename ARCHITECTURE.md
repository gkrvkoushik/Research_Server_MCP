# Architecture Diagram

```mermaid
flowchart TD
    User(["👤 User"])

    subgraph Client ["client.py — MCP Client"]
        Input["User Query Input"]
        GeminiSelector["Gemini — Tool Selector\ngemini-2.5-flash"]
        ToolCall["MCP Tool Caller"]
        GeminiFinal["Gemini — Answer Synthesizer\ngemini-2.5-flash"]
        Output["Final Answer Output"]
    end

    subgraph Server ["server.py — MCP Server (FastMCP @ 127.0.0.1:8888)"]
        direction TB

        subgraph Tools ["tools/"]
            ArxivTool["arxiv_tool.py\narxiv_search()"]
            WikiTool["wikipedia_tool.py\nwikipedia_search()"]
        end

        subgraph Prompts ["prompts/"]
            ReviewPrompt["review.py\nliterature_review()"]
        end

        subgraph Resources ["resources/"]
            Notes["notes.py\nresearch_notes()"]
        end
    end

    subgraph External ["External APIs"]
        ArxivAPI["arXiv API"]
        WikiAPI["Wikipedia API"]
    end

    subgraph LLM ["llm.py"]
        Gemini["Google Gemini Client\ngoogle-genai"]
    end

    User --> Input
    Input --> GeminiSelector
    GeminiSelector -->|"Picks best tool"| ToolCall
    ToolCall -->|"HTTP streamable-http\nPOST /mcp"| Server
    ArxivTool -->|"queries"| ArxivAPI
    WikiTool -->|"queries"| WikiAPI
    Server -->|"tool result"| GeminiFinal
    GeminiFinal --> Output
    Output --> User
    GeminiSelector & GeminiFinal --> Gemini
```

## Component Breakdown

| Component | File | Role |
|-----------|------|------|
| MCP Server | `server.py` + `mcp_app.py` | Hosts all tools, prompts, and resources over HTTP |
| MCP Client | `client.py` | Orchestrates the query → tool → answer pipeline |
| Tool Selector | `client.py` (Gemini call 1) | Decides which tool fits the user query |
| Answer Synthesizer | `client.py` (Gemini call 2) | Turns raw tool output into a human answer |
| arXiv Tool | `tools/arxiv_tool.py` | Fetches 3 latest matching papers from arXiv |
| Wikipedia Tool | `tools/wikipedia_tool.py` | Returns a 3-sentence Wikipedia summary |
| Literature Review Prompt | `prompts/review.py` | MCP prompt template for topic review |
| Research Notes Resource | `resources/notes.py` | MCP resource endpoint for stored notes |
| LLM Client | `llm.py` | Shared Google Gemini `genai.Client` instance |

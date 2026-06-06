# MCP Research Agent

An AI-powered research assistant built on the **Model Context Protocol (MCP)**. It exposes research tools (arXiv & Wikipedia) as MCP tools, and uses **Google Gemini** to intelligently select the right tool and synthesize a final answer based on user queries.

---

## How It Works

```
User Query → Gemini selects tool → MCP server calls tool → Gemini synthesizes answer
```

- The **MCP server** exposes two research tools over HTTP (`streamable-http` transport)
- The **client** asks Gemini which tool to use, calls it via MCP, then asks Gemini again to form a final response

---

## Project Structure

```
research/
├── server.py           # Starts the MCP server
├── client.py           # CLI client — takes user input and returns AI answer
├── mcp_app.py          # FastMCP app instance (host: 127.0.0.1, port: 8888)
├── llm.py              # Google Gemini client setup
├── tools/
│   ├── arxiv_tool.py       # Searches arXiv for recent papers
│   └── wikipedia_tool.py   # Searches Wikipedia for summaries
├── prompts/
│   └── review.py           # MCP prompt: literature review template
├── resources/
│   └── notes.py            # MCP resource: research notes endpoint
└── requirements.txt
```

---

## Installation

**1. Clone and navigate to the project**
```bash
git clone https://github.com/gkrvkoushik/Research_Server_MCP
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # macOS/Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**

Create a `.env` file:
```env
google_api_key=YOUR_GEMINI_API_KEY
```

> Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

---

## Usage

**Step 1 — Start the MCP server**
```bash
python server.py
```
Server runs at `http://127.0.0.1:8888/mcp`

**Step 2 — Run the client** (in a separate terminal)
```bash
python client.py
```

**Step 3 — Ask a question**
```
Ask a question > What is Retrieval Augmented Generation?
```

Gemini will pick the best tool (arXiv or Wikipedia), fetch results, and return a synthesized answer.

---

## Available MCP Tools

| Tool | Description |
|------|-------------|
| `arxiv_search` | Fetches the 3 most recent arXiv papers matching a query |
| `wikipedia_search` | Returns a 3-sentence Wikipedia summary for a topic |

---

## Requirements

- Python 3.9+
- Google Gemini API key
- Internet connection (for arXiv and Wikipedia lookups)

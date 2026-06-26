# ResearchAgent

A local AI research agent powered by [Ollama](https://ollama.com) (LLaMA 3.2) with tool-use capabilities: web search, math evaluation, and file reading.

## Features

- **Web search** — live results via the [Tavily](https://tavily.com) API
- **Calculator** — safe math expression evaluator (supports `math` module functions)
- **File reader** — read local text/markdown files
- **Persistent conversation memory** — full history across turns in a session
- **Rich terminal UI** — formatted output with panels and colours

## Project Structure

```
ResearchAgent/
├── agent/
│   ├── __init__.py        # Public API: run_agent, Memory
│   ├── core.py            # Agent loop (Ollama via OpenAI-compat API)
│   ├── memory.py          # Conversation history management
│   └── tools/
│       ├── __init__.py    # TOOLS registry + TOOL_DEFINITIONS
│       ├── web_search.py  # Tavily web search
│       ├── calculator.py  # Safe math evaluator
│       └── file_reader.py # Local file reader
├── main.py                # CLI entry point
├── pyproject.toml
└── .env                   # API keys (not committed)
```

## Prerequisites

- [Ollama](https://ollama.com) running locally with `llama3.2:3b` pulled
- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

## Setup

1. **Clone the repo and install dependencies:**
   ```bash
   git clone <your-repo-url>
   cd ResearchAgent
   uv sync
   ```

2. **Pull the model:**
   ```bash
   ollama pull llama3.2:3b
   ```

3. **Create a `.env` file** with your Tavily API key:
   ```
   TAVILY_API_KEY=tvly-...
   ```

4. **Run:**
   ```bash
   uv run python main.py
   ```

## Configuration

Override defaults via environment variables (in `.env` or shell):

| Variable | Default | Description |
|---|---|---|
| `TAVILY_API_KEY` | — | Required. Tavily API key |
| `OLLAMA_BASE_URL` | `http://localhost:11434/v1` | Ollama API base URL |
| `OLLAMA_MODEL` | `llama3.2:3b` | Model to use |

## Usage

```
AI Agent ready! Type 'quit' to exit or 'clear' to reset memory.

You: What is the GDP of Japan in 2024?
You: What is 1234 * 5678?
You: clear
You: quit
```

## Adding a New Tool

1. Create `agent/tools/my_tool.py` with a function `my_tool(**kwargs) -> str`.
2. Import it in `agent/tools/__init__.py`, add it to `TOOLS` and `TOOL_DEFINITIONS`.
3. Update `SYSTEM_PROMPT` in `agent/core.py` to mention the new tool.

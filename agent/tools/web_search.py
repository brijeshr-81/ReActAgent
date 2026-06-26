import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

_api_key = os.getenv("TAVILY_API_KEY")
if not _api_key:
    raise ValueError("TAVILY_API_KEY is not set in environment variables.")

_client = TavilyClient(api_key=_api_key)


def web_search(query: str) -> str:
    """Search the web using Tavily and return formatted results."""
    results = _client.search(query, max_results=3)
    output = []
    for r in results["results"]:
        output.append(f"Title: {r['title']}\nURL: {r['url']}\nSummary: {r['content']}\n")
    return "\n".join(output)

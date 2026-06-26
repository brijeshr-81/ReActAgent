from dotenv import load_dotenv
import os

load_dotenv()

anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

print("Anthropic API Key:", "Set" if anthropic_api_key else "Not set")
print("Tavily API Key:", "Set" if tavily_api_key else "Not set")
    
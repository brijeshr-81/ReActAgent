import json
import os
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from agent.tools import TOOLS, TOOL_DEFINITIONS
from agent.memory import Memory

console = Console()

client = OpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
    api_key="ollama",
)

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

SYSTEM_PROMPT = """You are a helpful AI research agent. You have access to these tools:
- web_search: search the web for current information
- calculator: evaluate math expressions
- read_file: read local files

Think step by step. Use tools when needed. When you have enough information, give a clear final answer."""

_OPENAI_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": t["name"],
            "description": t["description"],
            "parameters": t["input_schema"],
        },
    }
    for t in TOOL_DEFINITIONS
]


def run_agent(user_input: str, memory: Memory) -> str:
    """Run the agent loop until a final answer is reached."""
    memory.add_user_message(user_input)
    console.print(Panel(f"[bold blue]User:[/bold blue] {user_input}"))

    while True:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + memory.get_history(),
            tools=_OPENAI_TOOLS,
            tool_choice="auto",
        )

        message = response.choices[0].message
        stop_reason = response.choices[0].finish_reason

        tool_calls_payload = [
            {
                "id": tc.id,
                "type": "function",
                "function": {"name": tc.function.name, "arguments": tc.function.arguments},
            }
            for tc in (message.tool_calls or [])
        ]

        memory.add_assistant_message(
            content=message.content or "",
            tool_calls=tool_calls_payload or None,
        )

        if stop_reason == "stop" or not message.tool_calls:
            final_answer = message.content or "No response generated."
            console.print(Panel(f"[bold green]Agent:[/bold green] {final_answer}"))
            return final_answer

        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            tool_input = json.loads(tool_call.function.arguments)

            console.print(f"\n[yellow]→ Calling tool:[/yellow] [bold]{tool_name}[/bold]")
            console.print(f"  [dim]Input: {tool_input}[/dim]")

            tool_fn = TOOLS.get(tool_name)
            result = tool_fn(**tool_input) if tool_fn else f"Error: tool '{tool_name}' not found"

            preview = result[:200] + "..." if len(result) > 200 else result
            console.print(f"  [dim]Result: {preview}[/dim]")

            memory.add_tool_result(tool_call.id, result)

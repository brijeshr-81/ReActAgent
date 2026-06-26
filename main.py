from agent.core import run_agent
from agent.memory import Memory
from rich.console import Console

console = Console()


def main():
    memory = Memory()
    console.print("\n[bold purple]AI Agent ready! Type 'quit' to exit or 'clear' to reset memory.[/bold purple]\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            console.print("[dim]Goodbye![/dim]")
            break

        if user_input.lower() == "clear":
            memory.clear()
            console.print("[dim]Memory cleared.[/dim]\n")
            continue

        run_agent(user_input, memory)
        print()


if __name__ == "__main__":
    main()
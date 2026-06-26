class Memory:
    """Tracks the full conversation history for the agent."""

    def __init__(self):
        self.history: list[dict] = []

    def add_user_message(self, content: str):
        self.history.append({"role": "user", "content": content})

    def add_assistant_message(self, content: str, tool_calls: list | None = None):
        entry: dict = {"role": "assistant", "content": content}
        if tool_calls:
            entry["tool_calls"] = tool_calls
        self.history.append(entry)

    def add_tool_result(self, tool_call_id: str, result: str):
        self.history.append({
            "role": "tool",
            "tool_call_id": tool_call_id,
            "content": result,
        })

    def get_history(self) -> list[dict]:
        return self.history

    def clear(self):
        self.history = []

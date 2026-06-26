from agent.tools.web_search import web_search
from agent.tools.calculator import calculator
from agent.tools.file_reader import read_file

TOOLS = {
    "web_search": web_search,
    "calculator": calculator,
    "read_file": read_file,
}

TOOL_DEFINITIONS = [
    {
        "name": "web_search",
        "description": "Search the web for current information on any topic.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "calculator",
        "description": "Evaluate a mathematical expression. Use standard Python math syntax.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "A valid Python math expression e.g. '2 ** 10' or '(3.14 * 5**2)'"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "read_file",
        "description": "Read the contents of a local file by its filepath.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path to the file, e.g. 'data/notes.txt'"
                }
            },
            "required": ["filepath"]
        }
    }
]

def read_file(filepath: str) -> str:
    """Read a local text or markdown file."""
    try:
        with open(filepath, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: file '{filepath}' not found."
    except Exception as e:
        return f"Error: {e}"

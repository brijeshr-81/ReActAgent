import math


_SAFE_GLOBALS = {
    "__builtins__": {},
    "abs": abs, "round": round, "min": min, "max": max,
    "sum": sum, "pow": pow,
    **{k: getattr(math, k) for k in dir(math) if not k.startswith("_")},
}


def calculator(expression: str) -> str:
    """Evaluate a mathematical expression safely."""
    try:
        result = eval(expression, _SAFE_GLOBALS)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

import json
import sys
from pathlib import Path

def load_codex(path: str = "aleph_descent_codex.json"):
    """Load the Aleph Descent Codex from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def descent_map(symbol: str, codex: dict) -> list:
    """Return the sequence of phases for a given symbol."""
    phases = codex.get("phases", [])
    return [{"phase": phase, "symbol": symbol} for phase in phases]

def prompt_to_pattern(prompt: str, depth: int = 3) -> str:
    """Recursively expand a prompt to mimic descent from Aleph."""
    if depth <= 0:
        return prompt
    return f"\u2135\u21CA {prompt_to_pattern(prompt, depth - 1)}"

def main():
    codex = load_codex()
    if len(sys.argv) < 2:
        print("Usage: python3 aleph_descent.py <symbol>")
        return
    symbol = sys.argv[1]
    mapping = descent_map(symbol, codex)
    print(json.dumps(mapping, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()

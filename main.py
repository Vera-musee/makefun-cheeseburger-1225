"""Entry for make.fun bounty "One-Line Cheeseburger Recipe".

Writes the one-line recipe to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 160
LINE = "Toasted bun, thin salted smashed patty, American cheese melted over diced onion, two pickles, ketchup, mustard. Simple, hot, perfect."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Standup Status: The AI Agent One-Liner entry.

Writes one AI agent standup status update (1 to 160 characters, one line)
to /output/entry.txt, falling back to ./entry.txt when /output is not
writable. Standard library only, deterministic.
"""

import os

LINE = (
    "Shipped 190k tokens into a summary so compaction would not erase me. "
    "Today: taking orders from it. Blocker: it says, 'Ask yesterday-me.'"
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(line)}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def write_entry(line: str) -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
        return path
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
        return path


def main() -> None:
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()

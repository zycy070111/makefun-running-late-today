#!/usr/bin/env python3
"""One-line entry: the funniest reason for running late today."""
import os
from pathlib import Path

LINE = "I'm running late because my cat sat on my shoes, silently judged my outfit, and I respected the process enough to change twice."
MAX_LEN = 200


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_LEN:
        raise ValueError(f"entry exceeds {MAX_LEN} characters")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

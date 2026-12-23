#!/usr/bin/env python3
"""Print and save one under-15-word excuse from a smart fridge at 2 AM."""

import os
from pathlib import Path

LINE = "At 2 AM? You ate tomorrow's snacks yesterday; I'm merely the glowing witness."
MAX_WORDS = 14
MAX_CHARS = 100


def validate(line: str) -> str:
    """Return the line only if it fits the one-line entry limits."""
    if not line or line.strip() != line:
        raise ValueError("entry must be non-empty without outer whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must be a single line without control characters")
    if "  " in line:
        raise ValueError("entry must use single spaces between words")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry must be under 15 words")
    if len(line) > MAX_CHARS:
        raise ValueError("entry must be at most 100 characters")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII text")
    return line


def output_path() -> Path | None:
    """Locate the grader output file when an output directory is provided."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output")
    if default.is_dir():
        return default / "entry.txt"
    return None


def main() -> None:
    line = validate(LINE)
    destination = output_path()
    if destination is not None:
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_suffix(".tmp")
        temporary.write_text(line + "\n", encoding="utf-8")
        temporary.replace(destination)
    print(line)


if __name__ == "__main__":
    main()

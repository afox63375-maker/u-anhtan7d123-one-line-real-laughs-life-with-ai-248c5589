#!/usr/bin/env python3
"""One-line entry: a small, true-to-life joke about living with an AI assistant."""

import os
from pathlib import Path

# The whole entry is this single line. The joke works because the
# assistant, asked to soften an email, reached for the most passive-
# aggressive phrase in office life and dragged its human down with it.
LINE = (
    "I asked my AI to make my email sound less angry; it replied, "
    "'Per my last message,' so now we're both in trouble with HR."
)

MAX_CHARS = 140


def check_line(text):
    """Enforce the bounty gate: one non-blank line, 1-140 characters."""
    if not text.strip():
        raise ValueError("entry line must not be blank or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    return text


def output_path():
    """Resolve entry.txt inside MAKEFUN_OUTPUT_DIR, falling back to /output."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main():
    line = check_line(LINE)
    # UTF-8, single line, no trailing newline games: just the joke itself.
    output_path().write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

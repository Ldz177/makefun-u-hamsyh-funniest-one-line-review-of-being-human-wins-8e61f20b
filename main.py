#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Being human means saying goodbye, walking the same direction "
    "six blocks, then saying it again: 2/5 stars, one per goodbye."
)


def write_entry(entry: str) -> str:
    """Write *entry* plus a trailing newline, returning the path used.

    Prefer the grading location ``/output/entry.txt`` (creating the
    directory if needed) and fall back to ``./entry.txt`` in the
    current working directory when ``/output`` is not writable,
    so local runs still produce a checkable artifact.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    return path


MAX_WORDS: int = 25
MAX_CHARS: int = 180


def validate_entry(entry: str) -> None:
    """Fail fast if *entry* breaks the one-line review rules.

    The entry must be a single sentence (exactly one terminal
    punctuation mark, at the end, with no embedded newlines),
    at most 25 words and at most 180 characters.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    word_count = len(entry.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry is {word_count} words, limit is {MAX_WORDS}")
    terminators = sum(entry.count(mark) for mark in ".!?")
    if terminators != 1 or entry[-1:] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

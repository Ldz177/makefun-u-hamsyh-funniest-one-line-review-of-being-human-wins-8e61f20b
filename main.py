#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Being human means saying goodbye, walking the same direction "
    "six blocks, then saying it again: 2/5 stars, one per goodbye."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

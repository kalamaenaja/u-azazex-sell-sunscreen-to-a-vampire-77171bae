#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun bounty entry.

Writes a single line of sunscreen copy, pitched at a vampire,
to /output/entry.txt (the file the make.fun grader reads).
"""

from pathlib import Path

LINE = "You're a 600-year-old vampire terrified of wrinkles \u2014 good news: SPF 100 is the only anti-aging cream that works on someone who stopped aging in 1423."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

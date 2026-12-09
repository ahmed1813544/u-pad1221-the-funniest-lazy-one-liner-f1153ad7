#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt.
Deterministic: the same line every run, no network, no randomness.
"""

import os

LINE = "I hired a personal trainer, but he quit after I treated the warm-up as a nap and the cool-down as a career."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-200 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

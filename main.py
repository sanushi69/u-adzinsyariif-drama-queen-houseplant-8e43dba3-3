#!/usr/bin/env python3
"""Drama Queen Houseplant — entry 3.

Writes one dramatic, funny line in the voice of a neglected houseplant
to /output/entry.txt. The line must be 1-140 UTF-8 characters.
"""
import os

LINE = "You charge your phone every night and haven't watered me in weeks. I am losing to a rectangle."


def main():
    # Gate: the entry must be 1-140 characters, not only whitespace.
    text = LINE
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

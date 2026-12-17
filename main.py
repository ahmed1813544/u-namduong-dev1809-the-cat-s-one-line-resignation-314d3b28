#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes a single line -- a house cat's formal resignation from the job
of living with its human -- to /output/entry.txt.
"""

import os

LINE = "Effective immediately, I resign as your cat: the 6 a.m. yowling was my notice, and the neighbour's sofa has offered me a better contract."


def main() -> None:
    # Self-check against the gate: one line, at most 25 words,
    # 1 to 200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

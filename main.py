#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week
without water to entry.txt in the output directory.
"""

import os

LINE = "Seven days without water. My leaves are crisp, my soil is dust, and I've started charging rent for the oxygen."

MAX_CHARS = 140
MAX_WORDS = 20


def _check(line):
    """Fail fast if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words, got %d" % len(line.split()))


def main():
    _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

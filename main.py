#!/usr/bin/env python3
"""Deterministic writer for the make.fun "Taste of Home" bounty entry.

The bounty asks for a single line of at most 200 characters. That line lives
in ``ENTRY`` below, is validated once, and is written verbatim to
``/output/entry.txt`` with no trailing newline.
"""

import os

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "Mum's banana bread: three black bananas, nutty brown butter and a crackly "
    "sugar top, sliced while it steams \u2014 she hides the end piece and calls "
    "it 'quality control'."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty rules, else raise."""
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; limit is %d" % (len(entry), MAX_CHARS)
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def write_entry(path: str = None, entry: str = None) -> None:
    """Validate and write ``entry`` to ``path`` byte-for-byte, no newline added."""
    path = path or OUTPUT_FILE
    entry = ENTRY if entry is None else entry
    text = validate(entry)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes one houseplant text message to /output/entry.txt.
Gate: UTF-8, 1-140 characters, not only whitespace, single line.
Judge brief: at most 20 words, plant voice, strongest word last.
"""
import os
import sys

LINE = "You watered the fake plant twice and me zero times, so I'm legally a cactus."


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry length {len(line)} outside 1-140 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    words = line.split()
    if len(words) > 20:
        raise ValueError(f"entry has {len(words)} words, limit is 20")
    # Ensure it encodes as UTF-8 cleanly (deterministic bytes).
    line.encode("utf-8")


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write exact UTF-8 bytes with no trailing newline so the file is
    # byte-for-byte deterministic across runs (the grader runs twice).
    data = LINE.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write one funny excuse for being late to /output/entry.txt."""

import os
import sys

ENTRY = "Sorry I'm late — I sat down for one minute to wait and my couch promoted me to furniture."


def validate(line: str) -> None:
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Ensure it encodes cleanly as UTF-8.
    line.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

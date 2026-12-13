#!/usr/bin/env python3
"""Emit a single-line excuse for being late.

The program is deterministic and uses only the standard library.
It validates the entry before touching the filesystem, then writes
that one line, followed by a single trailing newline, as UTF-8 to
/output/entry.txt, creating the output directory when needed.
"""

from pathlib import Path

EXCUSE = "Sorry I'm late — I sat down for one minute to wait and my couch promoted me to furniture."
DESTINATION = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200


def check_excuse(candidate):
    """Fail loudly unless *candidate* satisfies the entry gate.

    Beyond the length and single-line rules, this rejects surrounding
    whitespace and any control character, so the stored line can never
    gain hidden padding or an embedded break, and it confirms the text
    round-trips through UTF-8 before anything is written.
    """
    problems = []
    if not isinstance(candidate, str):
        problems.append("entry is not text")
    else:
        if candidate.strip() == "":
            problems.append("entry is blank or whitespace only")
        if candidate != candidate.strip():
            problems.append("entry has leading or trailing whitespace")
        if len(candidate.splitlines()) != 1:
            problems.append("entry is not exactly one line")
        if any(ord(char) < 0x20 or ord(char) == 0x7F for char in candidate):
            problems.append("entry contains a control character")
        if not MIN_LENGTH <= len(candidate) <= MAX_LENGTH:
            problems.append(
                "entry length %d is outside %d-%d characters"
                % (len(candidate), MIN_LENGTH, MAX_LENGTH)
            )
        try:
            candidate.encode("utf-8").decode("utf-8")
        except UnicodeError:
            problems.append("entry is not valid UTF-8 text")
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    return candidate


def render(candidate):
    """Return the exact payload to store: the line plus one newline."""
    return check_excuse(candidate) + "\n"


def main():
    payload = render(EXCUSE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(payload, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

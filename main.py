#!/usr/bin/env python3
"""Release Notes From Real Life - make.fun entry (program/v1).

Writes exactly one changelog line to /output/entry.txt.

Deterministic by construction: no network, no clock, no randomness,
no input. The text is a compile-time constant; the program only
validates it against the house gate (1..160 UTF-8 characters, a
single line, not only whitespace) and writes it byte-for-byte, with
no trailing newline, so the file is exactly the entry.
"""

import os
import sys

ENTRY = "v0.9.8: Diet rescheduled to next Monday for the 47th consecutive week; build is stable, user is not."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, must be 1..{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not UTF-8: {exc}", file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        print(f"cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

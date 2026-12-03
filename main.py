#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — single-line entry.

The entry is one changelog line for Planet Earth v2.0, assembled from
its parts so the wording stays reviewable in one place. The program
writes that line to stdout and to /output/entry.txt, the file the
program/v1 harness grades. Pure standard library; no network, no
third-party imports.
"""

import sys
from pathlib import Path

# The patch note, in three parts: the change kind, the thing that
# changed, and the turn that makes it land.
CHANGE_KIND = "Fixed"
SUBJECT = "the check-engine light on humans"
TURN = "now turns on before the breakdown, not during it."

OUTPUT_PATH = Path("/output/entry.txt")


def build_entry():
    """Assemble the single patch-note line from its parts."""
    return " ".join([CHANGE_KIND + ":", SUBJECT, TURN])


def emit(entry):
    """Write the line (plus newline) to stdout and to the graded file."""
    text = entry + "\n"
    sys.stdout.write(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


def main():
    entry = build_entry()
    if not 1 <= len(entry) <= 180:
        raise SystemExit("entry outside the 1-180 character gate")
    emit(entry)


if __name__ == "__main__":
    main()

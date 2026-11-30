#!/usr/bin/env python3
"""Washing Machine Says — make.fun bounty entry.

Writes one short first-person line in a washing machine's voice to
/output/entry.txt: the funniest thing it would say.

The line is built deterministically from three fixed parts (the theft, the
hiding place, the cover story) so every run produces byte-identical output.
It is checked against the bounty gate before it is written: UTF-8 text of
1 to 280 characters, not only whitespace.

Usage:
    python3 main.py            # writes /output/entry.txt
    python3 main.py <path>     # writes <path> instead
"""

import os
import sys

# The joke, in three beats: what it did, where it hid the evidence, and
# how it has covered its tracks for years.
THEFT = "I stole the coin from your pocket"
HIDING_PLACE = "hid it in my lint trap"
COVER_STORY = "and I've blamed the rattling on the spin cycle for three years"

MIN_CHARS = 1
MAX_CHARS = 280


def build_entry() -> str:
    """Assemble the machine's one line, deterministically.

    Three beats in one breath: the theft (the coin was never lost, it was
    taken), the hiding place (the lint trap, where only the machine looks),
    and the cover story (three years of blaming the spin cycle). The laugh
    lands on the last beat, when the familiar rattling gets a culprit.
    """
    parts = [THEFT, HIDING_PLACE, COVER_STORY]
    line = ", ".join(parts) + "."
    return line


def validate_entry(text: str) -> None:
    """Enforce the bounty gate: 1-280 chars of non-blank UTF-8 text."""
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )


def main(argv) -> int:
    out_path = argv[1] if len(argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    entry = build_entry()
    validate_entry(entry)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print("wrote %d characters to %s" % (len(entry), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

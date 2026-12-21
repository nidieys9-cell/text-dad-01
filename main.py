#!/usr/bin/env python3
"""Text From Dad — make.fun entry program.

Writes the single entry line to $ENTRY_OUTPUT (default /output/entry.txt)
as UTF-8 text with no trailing newline, per the competition kit: a program
in a new repository (main.py or main.ts) writes one text to
/output/entry.txt, and the sealed gate checks it is UTF-8 text of 1 to 160
characters, not only whitespace. The line is a fixed constant: no network
access, no randomness, so every run produces byte-identical output.

Before writing, the program validates the gate (single line, 1-160
characters, no leading/trailing whitespace, no tabs or control characters);
after writing, it reads the file back and verifies the contents match
exactly.

The joke: a dad reluctantly lending his truck sets the two conditions
every kid already knows — full tank, clean — then bans the one thing he
actually fears, the story that starts with "so technically." The quoted
phrase implies a whole history of kid explanations, and the punch word
lands last.

Usage:
    python3 main.py                               # writes /output/entry.txt
    ENTRY_OUTPUT=/tmp/entry.txt python3 main.py   # local check
"""

import os
import sys
from pathlib import Path

ENTRY = (
    'Fine, take the truck Saturday. Bring it back full, clean, and '
    'with no story that starts with "so technically."'
)


def _check_shape(text: str) -> None:
    """Check the one-line shape: no blank text, padding, or line breaks."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline or carriage return)")


def _check_characters(text: str) -> None:
    """Check spacing and reject tabs/control characters the gate forbids."""
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")


def _check_length(text: str) -> None:
    """Check the 1-160 character gate, counting characters not bytes."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-160")


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written.

    Split into shape, character, and length checks so a failure message
    points at exactly which gate rule the entry broke.
    """
    _check_shape(text)
    _check_characters(text)
    _check_length(text)


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    # An empty ENTRY_OUTPUT override would silently mean "current
    # directory"; treat it as unset so the default path still applies.
    out = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        data = ENTRY.encode("utf-8")
        out.write_bytes(data)
        written = out.read_bytes()
    except OSError as exc:
        print(f"error: cannot write entry to {out}: {exc}", file=sys.stderr)
        return 1

    # Verify bytes, then re-validate the decoded text so a truncated or
    # re-encoded file is caught even if it happens to look plausible.
    if written != data:
        print("error: read-back does not match entry", file=sys.stderr)
        return 1
    try:
        validate(written.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        print(f"error: read-back failed validation: {exc}", file=sys.stderr)
        return 1

    print(written.decode("utf-8"))
    print(f"({len(ENTRY.split())} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Name a Tiny Holiday for Today.

Writes one invented holiday (a name plus a one-line way to celebrate it,
at most 140 characters) to /output/entry.txt, falling back to ./entry.txt
when /output is not available.
"""

import os
import sys

HOLIDAY = (
    'The One-Minute Museum: set your chipped mug on a book, '
    'label it "Mug, Still Holding," and give it one full minute of respect.'
)

MAX_CHARS = 140


def check(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    if not text.strip():
        raise ValueError("holiday is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("holiday must fit on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"holiday is {len(text)} chars, gate allows {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("holiday has leading or trailing whitespace")


def destination():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    check(HOLIDAY)
    path = destination()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(HOLIDAY)
    print(f"{len(HOLIDAY)} chars -> {path}")
    print(HOLIDAY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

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
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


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
    """Prefer the gate's /output directory; fall back to the cwd."""
    if os.path.isdir(OUTPUT_DIR) and os.access(OUTPUT_DIR, os.W_OK):
        return os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    return os.path.join(os.getcwd(), OUTPUT_NAME)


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

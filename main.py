"""Name a Tiny Holiday for Today: write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "Parade of One Day: march one lap around your room, wave at nobody, "
    "then bow like the crowd is losing its mind."
)


def validate(entry: str) -> None:
    # One line only: a newline would split the entry across lines and
    # break the one-line holiday format even inside the length gate.
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no newlines")
    if not 1 <= len(entry) <= 140 or not entry.strip():
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def write_entry(entry: str) -> str:
    output_dir = "/output"
    candidates = []
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        candidates.append(os.path.join(output_dir, "entry.txt"))
    # Fallback stays in the current directory (./entry.txt), never a
    # path derived from the entry text itself.
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))

    last_error: OSError | None = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(entry)
            return path
        except OSError as exc:  # /output vanished or turned read-only
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt: {last_error}")


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)

    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

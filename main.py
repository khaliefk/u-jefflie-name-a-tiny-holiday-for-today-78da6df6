"""Name a Tiny Holiday for Today — write the entry to /output/entry.txt."""

import os

ENTRY = (
    "The Other Chair Day: eat a snack in the chair nobody ever picks. "
    "It has been practicing its welcome all year."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

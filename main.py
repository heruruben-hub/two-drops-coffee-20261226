#!/usr/bin/env python3
"""Write a passive-aggressive coffee-machine note to /output/entry.txt."""

import os
import sys

NOTE = (
    "Thanks for leaving two drops \u2014 just enough for a tiny brown alibi, "
    "not enough for coffee. I'll make the pot. Again. You're welcome."
)


def main() -> None:
    if not 1 <= len(NOTE) <= 180 or not NOTE.strip() or "\n" in NOTE:
        raise ValueError("note must be one non-empty line of 1-180 characters")
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()

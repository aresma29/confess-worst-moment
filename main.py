#!/usr/bin/env python3
"""Print the entry line from entry.txt, exactly as written."""

import sys
from pathlib import Path


def main() -> int:
    # Resolve entry.txt next to this script (not the working directory),
    # so the program works no matter where it is run from.
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    text = entry_path.read_text(encoding="utf-8")
    # write(), not print(): print() would append an extra newline.
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

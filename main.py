#!/usr/bin/env python3
"""One Unpopular Truth - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "Nobody is too busy; they are just ranking you below the things they would rather be doing."


def main():
    # The gate accepts 1 to 200 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-200")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

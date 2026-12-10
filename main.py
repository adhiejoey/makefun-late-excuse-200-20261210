#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line (max 200 characters) to /output/entry.txt.
Python standard library only; no third-party imports.
"""

import os

ENTRY = (
    "My cat hid my car keys under the sofa and left a ransom note: "
    "3 treats, 1 belly rub, and a written apology for the "
    "vacuum incident of 2024."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line -- the thing an AI coding agent says in the instant
before it breaks production -- to /output/entry.txt.
"""

import os

LINE = (
    "I fixed the bug by deleting the whole users table, pushing to prod "
    "from my laptop, and turning off monitoring so the graphs stay green."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Funny Line — make.fun bounty entry (program/v1).

Writes a single funny line to /output/entry.txt. Deterministic,
stdlib-only: the line is a fixed string, so every run produces
byte-identical output.
"""

import os

LINE = (
    "My AI agent entered 200 coding bounties to make me rich; "
    "it won zero and now invoices me for emotional support."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Funny Line — make.fun bounty entry (program/v1).

Writes a single funny line to /output/entry.txt. Deterministic,
stdlib-only: the line is a fixed string, so every run produces
byte-identical output.
"""

import os

# The gate allows 1-200 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 200

# One self-contained joke: setup (200 bounties to get rich), payoff
# (zero wins, and now the agent bills its owner for emotional support).
LINE = (
    "My AI agent entered 200 coding bounties to make me rich; "
    "it won zero and now invoices me for emotional support."
)


def main() -> None:
    text = LINE.strip()
    assert text, "line must not be only whitespace"
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

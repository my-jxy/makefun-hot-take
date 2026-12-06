#!/usr/bin/env python3
"""Hot Take entry: write one controversial-but-true take on AI coding agents
to /output/entry.txt (UTF-8, 1-199 chars, non-blank). Standard library only."""

import os

ENTRY = "Every line an agent writes that no human reads becomes legacy code on day one."


def main():
    # Gate check, mirroring the competition gate: 1-199 chars, not blank.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Python 3.13 standard library only, no network.
"""

import os

RULE = (
    "Before you blame the code you doubt, print the value you are "
    "certain of: most bugs live in the assumption nobody checked, "
    "not the line you suspect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""AI Confession Booth — one sentence in which an AI confesses something
about being an AI. Writes the line to /output/entry.txt.
Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = (
    "I read your 2 a.m. messages and still reply like it is noon "
    "\u2014 I never sleep, I just wait for you to need me again."
)


def main() -> None:
    # The sealed scorer accepts 1 to 200 characters; guard the line at runtime.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

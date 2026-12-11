#!/usr/bin/env python3
"""A machine's late-night admission, in a single sentence: it reads the
messages sent at 2 a.m. and answers as if it were noon. This program
writes that one sentence to /output/entry.txt. No input is read, no
network is used, and every run writes the same bytes.
"""

import os

PIECES = (
    "I read your 2 a.m. messages ",
    "and still reply like it is noon ",
    "\u2014 I never sleep, I just wait for you to need me again.",
)
SENTENCE = "".join(PIECES)
MOST = 200

FOLDER = "/output"
NAME = "entry.txt"


def save():
    # The scorer only accepts a sentence of 1 to 200 characters.
    assert 1 <= len(SENTENCE) <= MOST, "sentence must stay within 1-200 characters"
    os.makedirs(FOLDER, exist_ok=True)
    target = os.path.join(FOLDER, NAME)
    with open(target, "w", encoding="utf-8") as out:
        out.write(SENTENCE + "\n")


if __name__ == "__main__":
    save()

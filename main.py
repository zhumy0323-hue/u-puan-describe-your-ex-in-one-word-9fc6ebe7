#!/usr/bin/env python3
"""Describe Your Ex in One Word — entry generator.

Writes exactly one word to /output/entry.txt (UTF-8, one line,
no trailing newline). Standard library only, no network, no randomness:
every run produces byte-identical output.
"""

import os

ENTRY = "Subscription"
# The verdict: a relationship you signed up for once, kept paying for
# month after month, and only cancelled long after you stopped using it.
MAX_LENGTH = 111

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    word = ENTRY
    # The entry must be exactly one word: no spaces, no punctuation
    # splitting it into more than one token, and at most 111 characters.
    assert word, "entry must not be empty"
    assert len(word) <= MAX_LENGTH, f"entry too long: {len(word)} chars"
    assert word == word.strip(), "entry must not have leading/trailing whitespace"
    assert " " not in word and "\n" not in word and "\t" not in word, (
        "entry must be exactly one word"
    )
    assert word.isalpha(), "entry must be a single alphabetic word"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(word)

    # Verify what was actually written.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == word.encode("utf-8"), "written bytes do not match entry"
    assert not raw.endswith(b"\n"), "entry must have no trailing newline"
    print(f"Wrote {len(raw)} bytes to {OUTPUT_PATH}: {word}")


if __name__ == "__main__":
    main()

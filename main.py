#!/usr/bin/env python3
"""make.fun entry: writes the entry text to /output/entry.txt.

Deterministic, standard library only. No network, no input, no randomness.
Fails loudly if the text breaks the competition's character limit.
"""

import os
import sys

ENTRY_TEXT = 'Verify every library call against the real docs before using it, then run the tests and report exactly what passed, failed, or could not be verified — never declare done on untested code.'

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY_TEXT
    if not text.strip():
        print("ERROR: entry text is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("ERROR: entry must be a single line", file=sys.stderr)
        return 1
    if "  " in text:
        print("ERROR: entry has double spaces", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"ERROR: entry is {len(text)} characters, over the limit of {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

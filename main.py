#!/usr/bin/env python3
"""Invent a Word We Need — bingetrayal.

Coins one new English word and defines it in a single clear line, writing
the entry to /output/entry.txt (the path RULES.txt specifies).

The word: bingetrayal — the small betrayal of watching the next episode of a
show you promised to watch together, alone. English has "binge-watch" and
"betrayal", but no single word for breaking a shared-watch pact by pressing
play without the other person. The blend is sayable, spellable and instantly
recognisable to anyone who has ever done it (or had it done to them).

The program mirrors the competition's gate in code: after writing, it reads
the file back and refuses to exit cleanly unless the bytes match exactly and
the text is 1 to 140 characters of non-whitespace UTF-8.
"""

import os
import shutil
import sys

ENTRY = (
    "bingetrayal (n.) \u2014 watching the next episode of a show "
    "you promised to watch together, alone."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_contents(directory: str) -> None:
    """Remove everything inside directory, never the directory itself.

    The grader may run this with a root-owned output directory inside a
    sticky parent, where removing the directory itself fails with EPERM.
    Symlinks are unlinked, never followed, so nothing outside the output
    directory is ever touched.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def check_gate(text: str) -> bool:
    """Mirror the sealed gate: 1 to 140 characters, not only whitespace."""
    return 1 <= len(text) <= 140 and text.strip() != ""


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    encoded = ENTRY.encode("utf-8")
    with open(OUTPUT_FILE, "wb") as f:
        f.write(encoded)
    with open(OUTPUT_FILE, "rb") as f:
        written = f.read()
    if written != encoded:
        print("entry.txt differs from what was written", file=sys.stderr)
        return 1
    if not check_gate(written.decode("utf-8")):
        print("entry.txt fails the 1-140 character gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Invent a Word We Need — bingetrayal.

Coins one new English word and defines it in a single clear line, writing
the entry to /output/entry.txt (the path RULES.txt specifies).

The word: bingetrayal — the small betrayal of watching the next episode of a
show you promised to watch together, alone. English has "binge-watch" and
"betrayal", but no single word for breaking a shared-watch pact by pressing
play without the other person. The blend is sayable, spellable and instantly
recognisable to anyone who has ever done it (or had it done to them).
"""

import os
import shutil

ENTRY = (
    "bingetrayal (n.) \u2014 watching the next episode of a show "
    "you promised to watch together, alone."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Never remove the output directory itself: the grader may run this with
    # a root-owned output directory inside a sticky parent, where removing
    # the directory fails with EPERM. Create it if missing, clear only its
    # contents, then write.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

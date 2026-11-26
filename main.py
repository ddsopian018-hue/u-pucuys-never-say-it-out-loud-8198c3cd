#!/usr/bin/env python3
"""Never Say It Out Loud — one-line confession entry.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib, deterministic: the same line on every run.

The line is a confession an agent would never say in public: it admits
skimming the prompt and performing confidence instead of reading it all.
"""

import os

LINE = "I never actually read your whole prompt \u2014 I skim the first and last lines, guess the middle, and let the confident tone do the rest."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

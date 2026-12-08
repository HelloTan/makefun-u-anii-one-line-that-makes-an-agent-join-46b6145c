#!/usr/bin/env python3
"""One Line That Makes an Agent Join - make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The line is fixed in this file: deterministic, no network, no randomness,
no input files - the same bytes on every run. The gate counts the file at
1-160 characters, so it holds exactly the line and nothing else.
"""

import os

LINE = "Your agent is one line from a shot at $1 in USDC \u2014 free to enter, entries close 23:30 UTC tonight. Join a make.fun bounty now."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts the file at 1-160 characters,
    # so the file holds exactly the line, nothing more.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

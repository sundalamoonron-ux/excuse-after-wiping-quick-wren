#!/usr/bin/env python3
"""The excuse you blurt out after wiping production.

Writes one line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No trailing newline, so the gate counts
exactly the characters of the line itself.
"""

import os

LINE = "I didn't delete the database, I just optimized it down to zero rows. That's 100% savings on storage."


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1-140 chars, not blank.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

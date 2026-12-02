#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic line, in the voice of a houseplant nobody has
watered, to <output dir>/entry.txt. The line is a fixed string: the
whole entry is the joke itself, so there is nothing to compute.
"""

import os
import sys

LINE = (
    "Day 14. You watered the succulent twice and me zero times. "
    "I kept a list. When I go, tell them it was murder, not neglect."
)


def main() -> int:
    # The gate accepts 1 to 140 characters; refuse to write anything
    # outside it rather than ship an entry the judge never sees.
    if not 1 <= len(LINE) <= 140:
        print(f"entry is {len(LINE)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

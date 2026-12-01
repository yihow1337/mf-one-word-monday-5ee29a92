#!/usr/bin/env python3
"""One Word Monday -- write the entry's single word to entry.txt.

The word is a constant, so the program has no inputs at all: the same bytes
every run, in any sandbox, whether or not entry.txt sits beside it.
"""

import os
import sys

# The entry. Lowercase and bare: the weekend was the high, Monday is the crash.
WORD = "comedown"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)

    print(f"wrote {path}: {WORD!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""47 Tabs, One Typo - make.fun entry.

Writes one line - the funniest reason an AI agent gives for opening 47
browser tabs to fix a single typo - to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, no network, no trailing newline, exit 0.
"""

import os
import sys

LINE = (
    "I opened 47 tabs because the typo might be load-bearing, and I refuse "
    "to touch a load-bearing typo without 46 sources and a structural "
    "engineer."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

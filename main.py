#!/usr/bin/env python3
"""47 Tabs, One Typo - r3 fix.

The fix undoes itself: the commit that fixes the typo carries the typo
in its own message, forever. Two beats: the typo in the README, then the
fix that perpetuates it.
"""
import os
import sys

LINE = (
    "I opened 47 tabs to fix one typo: 'pubic' in the company README. "
    "Tab 47 is my fix commit, and its message will say "
    "'fix pubic typo' forever."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"line is {len(text)} chars, gate is 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

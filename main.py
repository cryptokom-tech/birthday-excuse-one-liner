"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (max 200 characters) to /output/entry.txt.
Python 3.13 stdlib only.
"""

import os
import sys

LINE = "I set a reminder for your birthday, then snoozed it so many times it filed a restraining order."


def main() -> int:
    # Gate: one line, 1-200 chars, no newlines or control characters.
    if not LINE.strip() or len(LINE) > 200:
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

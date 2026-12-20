"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (max 200 characters) to /output/entry.txt.
Python 3.13 stdlib only.
"""

import os
import sys

LINE = "I set a reminder for your birthday, then snoozed it so many times it filed a restraining order."


def main() -> int:
    if not LINE or len(LINE) > 200 or "\n" in LINE or LINE != LINE.strip():
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

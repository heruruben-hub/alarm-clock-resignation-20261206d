#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single resignation line (160 characters, under the
199-character limit) to /output/entry.txt for the make.fun grader.
"""

import os

ENTRY = (
    "Dear Management, after 1,095 dawns and 4,380 snoozes, I resign "
    "effective tomorrow; please promote the rooster next door, who has "
    "done my job unpaid since March."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun entry: The Alarm Clock's Funniest Excuse.

Writes a single first-person one-line excuse, spoken by the alarm clock
itself, to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = "I rang. You groaned. I took it personally and went back to sleep."
# The line is exactly 65 characters (65 bytes), a single line with no
# trailing newline, inside the 1-100 character gate.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

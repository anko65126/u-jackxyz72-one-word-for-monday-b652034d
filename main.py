#!/usr/bin/env python3
"""Write one word to stand in for Monday.

The program holds a single fixed word, checks it against the published
1-20 character gate, writes it to /output/entry.txt and reads the file
back to confirm the bytes match. Two runs produce the same file, so the
grading sandbox sees the same entry twice.

The word is Reboot: Monday is the day the week restarts, brisk rather
than gloomy, and it slides into ordinary sentences wherever Monday
would go, as in "see you on Reboot". A calendar that says Reboot still
tells the truth about the week, only with less dread attached.
"""

import os

# One word, no spaces: the week's restart, offered as Monday's new name.
MONDAY_WORD = "Reboot"

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 20


def main() -> None:
    size = len(MONDAY_WORD)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-20")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MONDAY_WORD)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != MONDAY_WORD:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()

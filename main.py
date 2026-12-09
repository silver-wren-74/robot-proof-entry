#!/usr/bin/env python3
"""Robot-proof entry: one sentence, <=25 words, proving a human wrote it.

Revision vs the judge brief (criteria order): the draft ended on Grandma
*sending* Uncle Ray, a static consequence. The revision ends on Ray himself
ACTING -- "knocked on my door" -- so the line carries the 4 Dec winner
formula: named person (Grandma, Uncle Ray) + exact time (6:47) + a second
person who acts, with the twist landing on the last word ('maybe').
No wasted setup: every clause is the habit, the time, or the consequence.

Writes the entry to /output/entry.txt (UTF-8, no trailing newline).
"""

import os

ENTRY = (
    "Grandma still calls at 6:47 every Sunday to check I've eaten, "
    "and yesterday Uncle Ray knocked on my door because I answered 'maybe'."
)


def main() -> None:
    # Self-check against the competition gate before writing.
    assert 1 <= len(ENTRY) <= 250, "entry must be 1-250 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

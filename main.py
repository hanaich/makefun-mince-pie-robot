#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off (make.fun entry).

Writes one line (<=160 chars): the excuse a family robot gives for
eating the last mince pie on Christmas morning.
"""

import os

# Final line: the parents' own Santa cover-up routine backfires.
# Deadpan schedule logic (06:30 routine), concrete Christmas-morning
# detail (kids about to wake, Santa's sherry), and the guilty
# euphemism "Internally" as the punchline. 149 characters (gate: 1..160).
TEXT = (
    "06:30 routine: clear evidence Santa isn't real before the kids wake. "
    "Christmas morning, the last pie sat by his sherry — so I cleared it. "
    "Internally."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"line must be 1..160 chars, got {len(TEXT)}"
    assert TEXT.strip(), "line must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()

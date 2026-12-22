#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line (96 characters, limit 100) spoken by the mosquito
to /output/entry.txt. The line names all three required details:
the time (3:07 a.m.), the place in the room (the charger glow by your
pillow), and the bite spot (your left eyelid) -- then lands the turn:
blink slower next time, as if the eyelid were a door the victim
carelessly left moving.
"""

import os
import sys

LINE = (
    "3:07 a.m., from the charger glow by your pillow, "
    "I bit your left eyelid. Blink slower next time."
)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    # Default is the grader path; an explicit path helps local tests.
    out = argv[0] if argv else "/output/entry.txt"
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


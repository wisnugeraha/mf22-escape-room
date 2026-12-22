#!/usr/bin/env python3
"""Checks for the mosquito one-liner entry."""

import os
import subprocess
import sys
import tempfile

EXPECTED = (
    "3:07 a.m., from the charger glow by your pillow, "
    "I bit your left eyelid. Blink slower next time."
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.txt")
        subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(here, "main.py"), out],
            check=True,
        )
        text = open(out, encoding="utf-8").read()
    assert text == EXPECTED, repr(text)
    assert 1 <= len(text) <= 100, len(text)
    assert "\n" not in text and text.strip(), "must be one non-blank line"
    # Time, place in the room, and bite spot are all named.
    for needle in ("3:07 a.m.", "charger glow by your pillow", "left eyelid"):
        assert needle in text, needle
    print(f"ok: {len(text)} chars, one line, time/place/bite present")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Write one bathroom-mirror note to output/entry.txt.

The note is read half-asleep, toothbrush in mouth, staring at the
reflection -- so it jokes about the face in the mirror right now
(the "before" photo), and the warmth is a small act already done:
the coffee is on for the "after".
"""

import os

NOTE = "Morning, love \u2014 this is the 'before' photo. Coffee's on for the 'after'."


def main() -> None:
    # Entry gate: one line, 1-140 characters. Fail loudly rather than
    # ever writing a note that breaks it.
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert "\n" not in NOTE and "\r" not in NOTE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()

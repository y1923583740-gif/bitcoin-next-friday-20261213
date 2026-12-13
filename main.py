#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'Bitcoin Next Friday: One Number, One Reason'
(u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

Standard library only: writes the fixed entry line to entry.txt in
the output directory. Every run produces byte-identical output.
"""
import os

LINE = (
    "$51,400 by Friday: fear at 7 after a 45% year means everyone "
    "left is positioned for pain, so one green candle forces "
    "shorts to buy back what they sold."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.txt"


def main():
    # Gate verified from kit RULES.txt 2026-12-13: 1..160 characters.
    # Verify the exact line before writing so a future edit cannot
    # slip past the gate. Confirm limits against the kit at submit time.
    assert 1 <= len(LINE) <= 160, "entry line out of range"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_NAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

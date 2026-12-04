#!/usr/bin/env python3
"""Write the Bitcoin close forecast to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
"""
import os

LINE = (
    "Bitcoin closes 6 Dec at $49,650. A 19% flush in 48 hours to $48,400 broke "
    "$50,000 and left the tape oversold, so weekend short-covering lifts it "
    "toward the broken level, but a day of lower highs caps the bounce just "
    "under $50,000. Wrong on a close above $51,100, $1,450 away."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be UTF-8 text of 1-280
    # characters, not only white space. Refuse anything else.
    if not 1 <= len(LINE) <= 280 or not LINE.strip() or "\n" in LINE:
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-280 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()

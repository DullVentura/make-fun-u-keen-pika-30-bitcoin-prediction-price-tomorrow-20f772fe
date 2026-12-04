#!/usr/bin/env python3
"""Write the Bitcoin close forecast to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
v2: fresher tape (4 Dec 22:16 UTC, BTC $48,172, fresh low $48,011) and a
derived target — half of Friday's final $3,100 leg retraced. Tape: hourly
closes 16:00 $51,108 -> 22:00 $48,011; 48h peak $59,745 (2 Dec 20:00 UTC).
"""
import os

LINE = (
    "Bitcoin closes 6 Dec at $49,560. A 19.6% flush in 48 hours to a fresh "
    "$48,011 low broke $50,000, its last $3,100 in six hours, so weekend "
    "short-covering retraces half that leg, but Friday's lower highs cap it "
    "just under $50,000. Wrong on a close above $51,100, $1,540 away."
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

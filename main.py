#!/usr/bin/env python3
"""Write the Bitcoin close forecast to /output/entry.txt.

Deterministic, standard library only, no network, no clock, no randomness.
v3: tape 5 Dec 12:12 UTC (BTC $42,832, fresh 3-day low) — the slide extended
$5,179 below v2's low, so v2's $49,560 now needs +15.7% in ~36h. Derived
target: half of the last $2,300 leg (09:00 $45,130 -> 12:12 $42,832) retraced.
Tape: 3-day peak $59,968 (2 Dec 12:00 UTC); hourly closes 09:00 $45,130 ->
10:00 $44,334 -> 11:00 $44,036 -> 12:12 $42,832; 24h change -16.5%.
"""
import os

LINE = (
    "Bitcoin closes 6 Dec at $43,980. A 28.6% flush in three days to a fresh "
    "$42,832 low broke $44,000, its last $2,300 in three hours, so weekend "
    "short-covering retraces half that leg, but Friday's lower highs cap it "
    "just under $44,000. Wrong on a close above $45,130, $1,150 away."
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

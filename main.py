#!/usr/bin/env python3
"""make.fun entry: Christmas Day Bitcoin Call.

Writes the entry text to /output/entry.txt (must be 1-800 UTF-8 chars).
Run: python3 main.py  (writes ./output/entry.txt by default)
"""
import os

ENTRY = (
    "Bitcoin trades near $47,000 on Dec 7, up ~6% in 24h after a weekend flush "
    "to ~$41,000, its lowest since January 2024. The bounce looks like "
    "short-covering after an oversold drop, not a trend change: BTC is down "
    "~38% in a month and ~48% year-on-year, with spot ETF outflows and the "
    "Fed decision ahead.\n"
    "What matters into Christmas: (1) ETF flows -- sustained inflows would "
    "confirm dip-buying; (2) exchange balances -- falling balances mean "
    "supply tightening; (3) macro -- a hawkish Fed surprise hits risk assets.\n"
    "Call: $45,000 on Dec 25, range $40,000-$50,000, confidence 55%. "
    "Assumes no new AI-encryption shock and ETF outflows slow. Wrong if: "
    "ETF inflows surge for a week straight, or BTC breaks and holds above "
    "$52,000 -- then $55,000+ is in play."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes, "
          f"{len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

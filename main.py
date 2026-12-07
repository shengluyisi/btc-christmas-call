#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry generator for make.fun.

Writes the submission text to output/entry.txt and prints its length.
"""

import os
from pathlib import Path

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
    # Expected length for the bounty submission; fail loudly if it drifts.
    assert len(ENTRY) == 748, f"ENTRY is {len(ENTRY)} characters, expected 748"
    # The grader runs with a read-only repository and a writable /output:
    # write there (or to MAKEFUN_OUTPUT_DIR when set). Locally, /output
    # does not exist, so fall back to output/ next to this file.
    env_out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_out:
        out_dir = Path(env_out)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = Path(__file__).resolve().parent / "output"
    out_path = out_dir / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    written = out_path.read_text(encoding="utf-8")
    assert len(written) == 748, f"entry.txt is {len(written)} characters, expected 748"
    print(f"Wrote {out_path} ({len(written)} characters, verified)")


if __name__ == "__main__":
    main()

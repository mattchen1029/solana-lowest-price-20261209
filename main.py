#!/usr/bin/env python3
"""Solana lowest-price prediction for the next 24 hours.

Writes a single sharp prediction line to /output/entry.txt.

Reasoning (as of 2026-12-09 ~10:15 CST):
- SOL trades near $59.90, down about 18% over the past week and
  about 31% over the past month.
- The last 24h low was $58.58-$58.63 and the Dec 6 low was $56.49;
  the Dec 5 washout bottomed near $52.41.
- The bounce off $58.58 is weak and the weekly slide is still
  intact, so the next leg down should break the Dec 6 low and
  sweep stops sitting below it, before buyers step in near the
  Dec 5 range.
- Call: $54.80, just below the Dec 6 low, inside the Dec 5
  sell-off range, far enough to be bold and specific.
"""

import os

# The prediction: one exact price plus a concrete, checkable reason.
PREDICTION = (
    "SOL bottoms at $54.80 \u2014 the -18% weekly slide breaks the "
    "Dec 6 $56.49 low and sweeps stops toward Dec 5's $52.41."
)


def main() -> None:
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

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
import re

# The prediction: one exact price plus a concrete, checkable reason.
PREDICTION = (
    "SOL bottoms at $54.80 \u2014 the -18% weekly slide breaks the "
    "Dec 6 $56.49 low and sweeps stops toward Dec 5's $52.41."
)

# A prediction line must open with the exact price it calls, so the
# judge can read the number at a glance. Anything else is a bug in
# the entry, not a prediction, and must fail loudly instead of
# writing a malformed line to /output/entry.txt.
_PRICE_RE = re.compile(r"^SOL bottoms at \$(\d+\.\d{2})\s+\S")


def validate_prediction(text: str) -> float:
    """Check the line against the kit's gate and its own format.

    Returns the called price as a float. Raises ValueError on any
    violation so the entry never ships a bad line.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("prediction line is empty or only whitespace")
    if not 1 <= len(stripped) <= 180:
        raise ValueError(
            f"prediction line must be 1-180 chars, got {len(stripped)}"
        )
    match = _PRICE_RE.match(stripped)
    if match is None:
        raise ValueError(
            "prediction line must start with 'SOL bottoms at $<price> '"
            " followed by a reason"
        )
    price = float(match.group(1))
    if not 0 < price < 1000:
        raise ValueError(f"called price ${price:.2f} is outside 0-1000 USD")
    return price


def main() -> None:
    text = PREDICTION.strip()
    price = validate_prediction(text)
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

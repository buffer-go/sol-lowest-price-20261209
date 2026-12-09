#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
a single predicted lowest SOL price in USD for the next 24 hours, plus a
short reason why. Stdlib only; no network access at run time — the number is
baked in from the live CoinGecko snapshot recorded in README.md.
"""

import os
import sys

# Live snapshot (CoinGecko /coins/markets, 9 Dec 2026 ~07:00 WIB):
#   SOL $59.68, 24h high $61.09, 24h low $58.63, +0.81%, volume $2.80B.
# Method: the fade off the high is $61.09 - $59.68 = $1.41 and the 24h
# range is $61.09 - $58.63 = $2.46. A low that breaks the 24h low by
# 20% of the range: $58.63 - 0.20 * $2.46 = $58.138 -> $58.14.
PRICE = 59.68
HIGH_24H = 61.09
LOW_24H = 58.63
PREDICTED_LOW = round(LOW_24H - 0.20 * (HIGH_24H - LOW_24H), 2)  # 58.14
LINE = (
    f"${PREDICTED_LOW:.2f} \u2014 SOL breaks its ${LOW_24H:.2f} 24h low "
    f"after fading ${HIGH_24H - PRICE:.2f} off the ${HIGH_24H:.2f} high, "
    f"a ${HIGH_24H - LOW_24H:.2f} range day."
)


def main() -> int:
    text = LINE.strip()
    if not text or text.isspace():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 180):
        print(f"error: entry is {len(text)} chars, gate is 1-180",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate: entry.txt must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

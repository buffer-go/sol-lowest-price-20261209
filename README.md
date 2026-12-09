# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/buffer-go/sol-lowest-price-20261209/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/buffer-go/sol-lowest-price-20261209/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A program whose output is one short line: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words on why.

**Bounty:** [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) — $2 pool, free to enter, deadline 9 Dec 2026 21:10 WIB.

## The line

> $58.14 — SOL breaks its $58.63 24h low after fading $1.41 off the $61.09 high, a $2.46 range day.

## Live data snapshot (CoinGecko, 9 Dec 2026 ~07:00 WIB)

| Field | Value |
|---|---|
| SOL price | $59.68 |
| 24h high | $61.09 |
| 24h low | $58.63 |
| 24h change | +0.81% |
| 24h volume | $2.80B |
| 30-min OHLC (last 48 candles) | low $58.63, high $61.09, last close $59.91 |

Source: `GET https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana`
and `GET https://api.coingecko.com/api/v3/coins/solana/ohlc?vs_currency=usd&days=1`.

## Method

1. Fade off the high: $61.09 − $59.68 = **$1.41** — SOL already gave back
   more than half of its 24h range from the top.
2. 24h range: $61.09 − $58.63 = **$2.46**.
3. Predicted low: break the 24h low by 20% of the range:
   $58.63 − 0.20 × $2.46 = $58.138 → **$58.14**.

The call is bold (it breaks the 24h low) but earned: the fade is already
underway, the last 30-min candles drifted down from $60.09 to $59.91, and
the number is a specific, checkable level rather than a range or a hedge.

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
```

Stdlib only, no network access at run time. The gate is 1–180 UTF-8
characters, one line — this entry is 97 characters.

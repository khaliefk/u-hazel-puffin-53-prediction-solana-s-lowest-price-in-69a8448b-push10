# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-push10/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-push10/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One line, one call. The program writes a single predicted lowest SOL price for the next 24 hours, with the reason packed into the same line.

## The call

`$56.74: sell the $60.75 lower high. $58.55 breaks, stops flush to $56.78, the measured move and 61.8% retrace of $52.99 to $62.96, above Dec 6 demand at $56.43.`

Built from live prints on 2026-12-09, with SOL near $60.30 and a 24h range of $58.55 to $61.17. The highs keep stepping down, $62.94 on Dec 7, $61.17 on Dec 8, $60.75 this morning. The $58.55 floor has been tested three times since Dec 8. Two methods land on the same shelf: the measured move $61.17 minus ($62.94 minus $58.55) prints $56.78, and the 61.8% retrace of the $52.99 to $62.96 swing prints $56.80. The call sits four cents under that shelf and 31 cents above the Dec 6 demand low at $56.43, where buyers actually stepped in.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`, or `./entry.txt` when `/output` is not writable. Standard library only, no network, same bytes every run.

Bounty: https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b

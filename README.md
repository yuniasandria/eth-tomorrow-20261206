# ETH Tomorrow — Sharpest Price Call Wins

One short forecast about where ETH trades over the next day: a brief
price call, the thesis behind it, and the level at which the idea is wrong.

## The call

ETH closes tomorrow at **$1,385**.

## Thesis

The record $3.76B liquidation flush on Dec 4 cleared the levered longs at
the $1,243 low, so the forced sellers behind the -16% day are gone and dip
buyers step in at the $1,300 shelf to reclaim $1,385.

## Invalidation

Wrong if ETH closes below **$1,243**, the flush low — that would mean
fresh forced selling, not a bounce.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$ENTRY_OUT` (default `/output`). Pure Python 3.13
standard library, no network, deterministic.

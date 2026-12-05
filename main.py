#!/usr/bin/env python3
"""ETH tomorrow price call — one sharp forecast.

Writes the forecast (one exact ETH price, a one-sentence thesis with a
named mechanism, and a checkable invalidation level) to entry.txt in the
output directory.

Grounding (live prices checked 2026-12-06 ~00:20 WIB / 2026-12-05 ~17:20 UTC):
  - ETH ~$1,300 (CoinGlass $1,303, Binance perps $1,297), down ~16% in 24h
  - Dec 4 close $1,414; Dec 4 low $1,300; Dec 5 intraday low $1,243
  - Dec 4 saw a record $3.76B of crypto liquidations; US spot ETH ETFs
    lost a net $155.3M on Dec 3
  - 24h range $1,242.7-$1,563.8; 7-day change about -20%

Thesis: the flush is done, not starting. The record liquidation cascade
cleared the levered longs at the $1,243 low, so the forced sellers who
drove the -16% day are gone; with the $1,300 shelf holding, dip buyers
step in and ETH reclaims $1,385 by tomorrow's close. Wrong if ETH
closes below $1,243 (the flush low) — that would mean fresh forced
selling, not a bounce.

Pure standard library. No network, no dynamic execution, deterministic.
"""

import os

# --- Forecast (grounded on live ETH ~$1,300 at write time) -----------------
PRICE_CALL_USD = 1385
INVALIDATION_USD = 1243
REFERENCE_PRICE_USD = 1300

FORECAST = (
    "ETH closes tomorrow at $1,385: the record $3.76B liquidation flush on "
    "Dec 4 cleared the levered longs at the $1,243 low, so the forced "
    "sellers behind the -16% day are gone and dip buyers step in at the "
    "$1,300 shelf to reclaim $1,385; wrong if ETH closes below $1,243, "
    "the flush low, which would mean fresh forced selling, not a bounce."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # entry.txt carries exactly the forecast: one price, one thesis
    # sentence, one invalidation level. No headers, no duplicate lines —
    # the judge reads one sharp call, not a form.
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    print("wrote %s" % path)


if __name__ == "__main__":
    main()

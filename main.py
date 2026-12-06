#!/usr/bin/env python3
"""Bitcoin closing price on 7 December 2026.

Writes one price call to /output/entry.txt: exactly one Bitcoin price in
USD for the Binance BTC/USDT daily close on 7 December 2026, plus one
sentence of concrete reasoning. The number is derived by arithmetic from
real market levels, not asserted: it is the 30% Fibonacci-style
retracement of the Dec 3-5 crash leg, computed from CoinGecko hourly
BTC/USD figures fetched 2026-12-06 ~17:25 UTC (BTC then $46,540, +4.5%
in 24h; Dec 6 low $43,042, high $46,671). Price has already run up to
the retracement zone, so the call sits just above the price at fetch
time: the rebound stalls at the level rather than extending to the
38.2% retracement ($48,260).

Deterministic by construction: a pure function of the constants below.
No clock, no randomness, no network, no environment-dependent branch
(only the output directory is read from the environment, as the
harness sets it). Two runs produce byte-identical entry.txt.
"""

import os

# Market levels, CoinGecko hourly BTC/USD, 3-6 December 2026 (USD).
CRASH_HIGH = 59466  # Dec 3 hourly high
CRASH_LOW = 41334   # Dec 5 hourly low
DAY6_LOW = 43042    # Dec 6 hourly low (recovery held above it)

# The crash leg and its 30% retracement.
CRASH_RANGE = CRASH_HIGH - CRASH_LOW          # 18,132
RETRACE = 0.30
CALL_PRICE = round(CRASH_LOW + RETRACE * CRASH_RANGE)  # 46,774

ENTRY = (
    "Bitcoin's Binance BTC/USDT daily close on 7 December is "
    f"${CALL_PRICE:,}: the Dec 3 high ${CRASH_HIGH:,} to Dec 5 low "
    f"${CRASH_LOW:,} crash spans ${CRASH_RANGE:,}, and its 30% "
    f"retracement is ${CRASH_LOW:,} + 0.30 x ${CRASH_RANGE:,} = "
    f"${CALL_PRICE:,}, where the short-covering rebound stalls into "
    f"the Dec 9 Fed decision; wrong if the Dec 6 low ${DAY6_LOW:,} "
    "breaks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

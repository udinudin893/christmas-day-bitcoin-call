#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - entry program.

Writes one short, evidence-based Bitcoin forecast to /output/entry.txt.
Standard library only; no network, no randomness, no file reads: the
output is byte-identical on every run.

The forecast (796 characters) was written on 7 Dec 2026 from figures
checked the same day against public sources: CoinGecko/CoinGlass for
the price, Farside Investors for US spot ETF flows, Glassnode for
realised losses, Coin Metrics for exchange balances, fundingrates.app
for perpetual funding, Deribit via godric.io for the futures curve,
and CME FedWatch for the December FOMC odds.
"""

import os

FORECAST = """Bitcoin is $47,000 on 7 Dec 2026: +7% a day, -21% a week, -38% a month. It fell from $60,963 on 1 Dec to $40,833 on 5 Dec, lowest since Jan 2024; $5bn losses 4 Dec (Glassnode). US spot ETFs lost $1.38bn to 4 Dec after a record $6.20bn Nov outflow (Farside). Exchange balances rose to 2.78m BTC by 5 Dec, +2.6% in 30 days (Coin Metrics). Two days of ETF selling (~$1.25bn) beats a month of mining (450 BTC/day post-halving). Leverage flushed: funding near zero (0.003%/8h median, 7 Dec, fundingrates.app); Deribit 30-day future in backwardation. Fed 93% to hike 25bp 9 Dec (CME FedWatch): no rescue by Christmas. Call: $49,000 on Christmas Day 2026, range $43,000–$54,000, confidence 55%. Wrong if ETFs print 3 straight inflow days or BTC closes below $41,000 by 20 Dec, or the Fed holds on 9 Dec."""

# The gate requires 1-800 characters of UTF-8 text, not only whitespace.
assert 1 <= len(FORECAST) <= 800, len(FORECAST)
assert FORECAST.strip() == FORECAST


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()

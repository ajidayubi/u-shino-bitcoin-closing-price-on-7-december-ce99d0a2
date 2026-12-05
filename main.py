#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026,
plus one sentence of concrete reasoning behind that number.

The call: $44,750. Grounded 2026-12-06 ~04:00 WIB, when BTC traded
~$43,184 after a -29% week (Sunday close $59,954, flush low $41,666 on
Bitstamp, $3.8B of longs liquidated in 24h, $715.6M of spot ETF outflows
on 4 Dec, record $4B of realized losses). The $41,666 flush low holds
once the forced selling is cleared, and the rebound stalls under the
$46,000 Friday recovery high while spot ETF outflows continue — so the
close lands between the low and the high, nearer the middle: $44,750,
a stabilization bounce, not a V-reversal to $50K and not a straight
slide to the $40,000 cost-basis cluster.
"""

import os

CALL = (
    "Bitcoin closes 7 December at $44,750. "
    "The $41,666 flush low holds after $3.8B of longs were liquidated, "
    "and the rebound stalls under the $46,000 Friday recovery high "
    "while spot ETF outflows keep selling into it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()

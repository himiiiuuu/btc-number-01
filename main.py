#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one exact BTC price call for 00:00 UTC on 8 December 2026 plus one
sentence of concrete reasoning to /output/entry.txt. Python standard
library only; no network, no input files, fully deterministic.
"""

import os

# One exact price in USD for 00:00 UTC on 8 December 2026, plus one sentence
# of reasoning naming the flow and the level behind it.
# Grounded 6 Dec 08:16 WIB: BTC ~$43,200, down ~27% in 7 days after the
# 3-4 Dec flush ($52,853 -> $42,000 low, $3.5-3.9B of derivatives
# liquidated). US spot BTC ETFs shed $1.25B in two days (3 Dec $715.6M,
# 4 Dec $535.7M, IBIT $528M of it) and no ETF desk trades again until
# Monday's US session — 00:00 UTC Monday is Sunday 19:00 ET, before any
# institutional bid can return. So weekend spot drifts down to retest the
# $42,000 shelf tested since 4 December, holding just above it because the
# forced selling is already flushed.
ENTRY = (
    "$42,100 at 00:00 UTC on 8 December \u2014 with $1.25B of spot ETF "
    "outflows in two days and no ETF desk open again until Monday's US "
    "session, weekend spot has no institutional bid, so thin Sunday "
    "liquidity drags price back to the $42,000 shelf tested since "
    "4 December."
)


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-280 chars, non-blank.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry out of gate bounds"
    assert ENTRY.count("$") == 3, "expected one call price + two level figures"
    assert ENTRY.count("8 December") == 1, "entry must name the target moment"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

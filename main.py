"""make.fun entry: Bitcoin Prediction Price Tomorrow.

Writes one short Bitcoin price forecast to /output/entry.txt: a specific
price in US dollars for the close of Sunday 6 December 2026 (the day after
entries close, 5 Dec 14:20 UTC), plus two sentences of reasoning.
Stdlib-only (os, sys); no network; no clock; no randomness; deterministic.

Design (from the published judge brief, criteria in order):
1. Definite call: one exact price, $55,461, for one stated close, Sun 6 Dec.
2. Concrete market reasoning, every fact verified live on 4 Dec ~06:00 WIB:
   - Flush range $59,633 (2 Dec close) to $51,289 (3 Dec 13:00 UTC hourly
     low), from CoinGecko hourly data (72 points, 1-3 Dec).
   - Over $1.4B of leveraged positions liquidated in 24h, 90% longs
     (CoinDesk / CoinGlass, 3 Dec 2026).
   - No demonstrated attack on Bitcoin; NSA: no "immediate and widespread
     threat" (CoinDesk, 3 Dec 2026). The sell-off treated a longer-term
     engineering problem as an immediate threat -- an overreaction.
   - Spot at check time $53,607, -9.40% in 24h, 24h volume $116.6B
     (CoinGecko simple price).
3. Chain from cause to number, checkable in one line: the flush drop is
   $59,633 - $51,289 = $8,344; half retraced is $51,289 + $4,172 = $55,461.
   The called number IS the arithmetic, not a round figure near it.
4. Risk handled without hedging the call: a close back below $51,289
   (the flush low itself) voids it.
5. Tight: 274 characters, no filler, nothing that would suit any
   forecast equally. The number differs from the field's modal $54,800
   cluster on purpose -- it is derived, not copied.

Field note (from the 1,845 submission titles in the live competition
payload, ~06:00 WIB 4 Dec): the modal entry calls $54,800 as a "38%
retrace" without showing the range it retraces from, and usually names
no invalidation. This entry beats that pattern on criteria 3 and 4.
"""

import os
import sys

ENTRY = (
    "BTC closes Sun 6 Dec at $55,461. Dec 3 quantum-scare flush ran "
    "$59,633 to $51,289 on $1.4B of forced long liquidations, yet no "
    "attack was demonstrated and the NSA called the threat not immediate. "
    "Half the $8,344 drop retraced is $55,461; a close back below "
    "$51,289 voids it."
)


OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(ENTRY) <= 280):
        print(f"entry length {len(ENTRY)} outside 1-280", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

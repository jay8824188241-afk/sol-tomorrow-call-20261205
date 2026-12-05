#!/usr/bin/env python3
"""SOL Tomorrow call generator.

Writes one short Solana price call for tomorrow (2026-12-06) to
/output/entry.txt, per the make.fun kit contract: UTF-8 text of
1-300 characters, one or two sentences, with a concrete price
level, a market thesis and a checkable invalidation level.

Grounded on 2026-12-05 market data (Finnhub SOL/USDT snapshot
2026-12-05 01:28 UTC: $55.74, -19.33% on the day; CoinGlass:
$135M of long liquidations, open interest -15.6%, negative
funding). Stdlib only.
"""

import os
import sys

CALL = (
    "SOL's Dec 6 UTC close lands near $60 (range $57-$62): today's -19% flush "
    "to $52 liquidated $135M of longs, cut OI 15% and flipped "
    "funding negative, so crowded shorts power a covering bounce that stalls "
    "at the $62 breakdown shelf. A daily close under $52 invalidates it: "
    "continuation, not bounce."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 300):
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for token in ("$60", "$52", "invalidates"):
        if token not in text:
            raise ValueError(f"entry missing required element: {token}")


def main() -> int:
    validate(CALL)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(CALL)
    print(f"wrote {len(CALL)} chars to {out_path}")
    print(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())

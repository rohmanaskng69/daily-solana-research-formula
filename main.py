#!/usr/bin/env python3
"""The Daily Solana Research Formula -- entry program (acct_01, muse001).

Writes the judged formula text to /output/entry.txt and prints it to
stdout. The text is fixed and deterministic: the same 598 bytes on
every run, inside the gate of 1 to 600 characters. No network, no
input files, no randomness -- the formula itself is the entry.
"""

import os
import sys

ENTRY = (
    "SOLANA SWEEP 07:00 UTC 25m\n"
    "1 Regime: Birdeye SOL 24h, Drift funding, DefiLlama vol vs 30d med. "
    "Trend +/-5% & vol>1.5x; chop <2% & <0.8x.\n"
    "2 Flows: Birdeye top20; need vol>$500k, +100% vs 7d, price +10%.\n"
    "3 Pairs: DexScreener Raydium/Orca; liq>$100k, vol>$200k, "
    "holders>500, top-10<30%, mint+freeze revoked (Solscan).\n"
    "4 Sentiment: X top20; >70% bull=euphoria -1; "
    ">70% bear & SOL-5%=panic +1.\n"
    "5 Risk: Solscan authority/holder/liq change=veto.\n"
    "Score: flows 40, pairs 30, sent +/-10, veto. "
    ">=70 STRONG->Telegram max 3/day; 50-69 WATCH log; "
    "suppress 24h unless +20. Retry 3x, obey limits, missing=skip+log"
)


def main() -> int:
    # Self-check the sealed gate before writing: 1 to 600 characters.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit("entry text outside the 1-600 character gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

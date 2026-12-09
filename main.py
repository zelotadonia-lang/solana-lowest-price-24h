#!/usr/bin/env python3
"""One-line SOL low call for the next 24 hours.

Writes the prediction to /output/entry.txt. The number was set at
build time from market data on 2026-12-09 (~08:40 WIB): SOL near
$59.80-$60.05 after a $58.54-$61.14 day, December 8 low $58.68,
December 6 low $56.49, down ~30% over the month, 24h volume
$2.8B. The Fed decision falls inside the window (Dec 9, 2pm ET,
25bp hike expected); Warsh's hawkish dot plot pushes 2-year yields
up 10bp, the move that drags SOL through the $58.58 low down to
the December 6 low of $56.49.

No network, no clock, no randomness: the call is baked into the
source, so repeated runs produce byte-identical output.
"""

import os

ENTRY = "$56.94 — Warsh's hawkish dot plot lifts 2-year yields 10bp and SOL wicks to $56.94, the Dec 6 low, on $2.8B volume."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

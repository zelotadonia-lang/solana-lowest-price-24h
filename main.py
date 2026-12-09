#!/usr/bin/env python3
"""One-line SOL low call for the next 24 hours.

Writes the prediction to /output/entry.txt. The number was set at
build time from market data on 2026-12-09 (~08:35 WIB): SOL near
$59.90 after a $58.54-$61.14 day, December 8 low $58.68, December 6
low $56.49, down 30% over the month. The Fed decision falls inside
the window (Dec 9, 2pm ET, 25bp hike expected); a hawkish dot plot
cracks $58.50 support and the flush lands on last week's wick low.

No network, no clock, no randomness: the call is baked into the
source, so repeated runs produce byte-identical output.
"""

import os

ENTRY = "$56.94 — a hawkish dot plot sends SOL through $58.50 support to $56.94, last week's wick low."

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

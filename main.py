#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (make.fun one-liner entry).

Writes the entry to /output/entry.txt.
"""

import os

ENTRY = (
    "$46,500 at 21:00 WIB, 5 Dec 2026. BTC crashed to $41,541 on $3.7B of "
    "liquidations, then reclaimed $45,000: the flush cleared leveraged longs and "
    "spot buyers absorbed $43k-$45k, so the relief bounce grinds to $46,500 by "
    "evening. Wrong if $43k breaks; that reopens $41,541."
)

assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(f"entry written ({len(ENTRY)} chars)")

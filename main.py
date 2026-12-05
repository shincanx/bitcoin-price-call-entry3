#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (entry 3).

Writes one 280-character forecast: a specific BTC/USD price for
21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind
that number. The program writes the text to
$MAKEFUN_OUTPUT_DIR/entry.txt and nowhere else.
"""
import os

FORECAST = (
    "BTC $46,000 at 21:00 WIB, 5 Dec 2026. Yesterday's 15% quantum-fear "
    "flush bottomed at $42,000 and BTC steadied near $44,500; the midpoint "
    "of that low and broken $50,000 support is $46,000, where sellers "
    "reload. A fresh break of $42,000 flips the call to $40,000."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print("wrote %s (%d chars)" % (path, len(FORECAST)))


if __name__ == "__main__":
    main()

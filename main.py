#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Sift 4g ceremonial matcha. Whisk in 15g of 50g 75°C water to a paste, "
    "add the rest, and whisk in a W 20 seconds until foamy. Fill a glass "
    "with 120g ice, add 160g cold milk and 10g simple syrup, then pour the "
    "matcha slowly over the ice to layer; stir to drink. Tip: 1g matcha "
    "per 40g milk keeps it bold as the ice melts."
)

MAX_CHARS = 500  # sealed gate: UTF-8 text of 1 to 500 characters


def main() -> int:
    # Refuse to write anything outside the sealed gate's format.
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        print("entry outside 1-500 character gate", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

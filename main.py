#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Sift 3g ceremonial matcha into a bowl. Add 60g water at 75°C and "
    "whisk in a W for 20 seconds until frothy. Fill a glass with 120g ice, "
    "pour in 180g cold milk, stir in 10g simple syrup, then pour the "
    "matcha slowly over the ice so it layers. Tip: 75°C water, never "
    "boiling, keeps it sweet, not bitter."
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

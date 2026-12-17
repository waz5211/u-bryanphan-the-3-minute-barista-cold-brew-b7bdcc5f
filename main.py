#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to the output file."""

import os
from pathlib import Path

RECIPE = (
    "1) 100g coarse coffee (sea salt) + 800g cold water in jar; stir. "
    "2) Steep 16h in fridge. 3) Paper-strain; never squeeze grounds (bitter!). "
    "4) Dilute 1:2 with water/milk over ice."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

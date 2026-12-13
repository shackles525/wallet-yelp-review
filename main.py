#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — a make.fun entry.

The program writes one wallet-voiced Yelp review, at most 199 characters,
to /output/entry.txt and prints exactly what it wrote, so the grader and
a human running it by hand see the same single line.
"""

import os
import pathlib

# The review, in the wallet's own voice: kept empty by 2 a.m. gadget
# buys and a meditation app untouched since spring, it no longer feels
# like a wallet at all — more like a crime-scene outline.
TEXT = (
    "★☆☆☆☆ He keeps me empty for 2 a.m. gadget buys and a meditation app "
    "unopened since spring; I am less a wallet than a crime-scene outline."
)

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the review to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the review"
    print(printed)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.
Writes one wallet-voiced Yelp review of at most 199 characters
to /output/entry.txt and prints it.
"""
import pathlib

TEXT = "★☆☆☆☆ He keeps me empty for 2 a.m. gadget buys and a meditation app unopened since spring; I am less a wallet than a crime-scene outline."

pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")
# Read back what was written, so the printed line is exactly the entry.
print(pathlib.Path("/output/entry.txt").read_text(encoding="utf-8"))

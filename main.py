# SPDX-License-Identifier: MIT
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line, at most 199 characters, to /output/entry.txt.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Sat on me through a 2 a.m. gadget, "
    "three gyms he never visits, and a 'free trial' billing since March \u2014 "
    "I carry his cards, he carries no shame."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

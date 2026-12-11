#!/usr/bin/env python3
"""Entry for the make.fun bounty "The 3-Ingredient Home Recipe That Tastes Expensive".

Writes one line (at most 160 characters): a 3-ingredient home recipe that
tastes expensive, naming the three ingredients and the one small trick
that makes it taste like fine dining.
"""

import os

LINE = "Cacio e pepe: pasta, pecorino, black pepper — toss off the heat, the cheese melts into silk."
assert len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

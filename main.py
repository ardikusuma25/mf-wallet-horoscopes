#!/usr/bin/env python3
"""Write next week's horoscope for a crypto wallet to <output>/entry.txt."""

import os

LINE = "Your wallet refreshes itself 200 times this week and calls it research; on Friday, one green number forgives it all."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()

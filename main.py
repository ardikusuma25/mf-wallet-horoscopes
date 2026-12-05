#!/usr/bin/env python3
"""Write next week's horoscope for a crypto wallet to <output>/entry.txt."""

import os

LINE = "Venus enters your wallet on Monday and leaves with it on Friday: one candle will undo a month of patience."


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()

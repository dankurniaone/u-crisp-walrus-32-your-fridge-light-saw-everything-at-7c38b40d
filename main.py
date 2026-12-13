#!/usr/bin/env python3
"""One-line entry: your fridge light saw everything at 3 a.m."""

import os

LINE = (
    "At 3:16 you hid the empty ice-cream tub behind the kale, "
    "as if I hadn't watched you finish it with a fork."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-160")
    if "\n" in LINE or "  " in LINE:
        raise ValueError("line must be a single line without double spaces")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

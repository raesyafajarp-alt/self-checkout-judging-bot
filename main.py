#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

Writes one funny line in the voice of a smug self-checkout machine -
a judgmental remark about the shopper's basket - to /output/entry.txt
(max 200 characters, plain text, single line).
"""

import os

ENTRY = (
    "Twelve yoghurts, no spoon, no plan. I've seen shopping lists with "
    "more ambition. Please place your regrets in the bagging area."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

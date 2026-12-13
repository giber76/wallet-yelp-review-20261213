#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes one line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling
back to /output. Stdlib only; grader runs python3 -P -s /bot/main.py.
"""

import os

LINE = (
    "★☆☆☆☆ Awful service: he bought a $29 warranty for a $24 toaster, "
    "pays $14.99/mo for meditation untouched since March, then sits on "
    "me like furniture. I hold his money; he holds nothing back."
)


def main() -> None:
    # Guard the gate locally: one line, 1..199 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

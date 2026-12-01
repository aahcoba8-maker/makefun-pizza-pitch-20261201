#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun).

Writes one short pitch (<=200 characters) to entry.txt.
Stdlib only, no network.
"""

import os

ENTRY_TEXT = (
    "A kilo of pizza, over 100g of protein: Greek-yogurt dough, 300g chicken, "
    "low-fat mozzarella and tomato sauce, baked golden in your home oven "
    "\u2014 a whole pizza you can finish, and still feel great."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

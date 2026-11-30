#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single original defense (under 200 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "I put sambal on vanilla ice cream because the cold cream catches the "
    "chili mid-scream and turns it into a warm hum, so dessert finally has "
    "a plot twist."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} chars)")


if __name__ == "__main__":
    main()

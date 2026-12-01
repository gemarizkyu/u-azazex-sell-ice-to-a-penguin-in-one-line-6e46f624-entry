"""Sell Ice to a Penguin in One Line - make.fun program/v1 entry.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.

The pitch avoids the snow, cold and fish jokes the judge has heard a
hundred times: instead it sells the penguin the one thing it stands on,
dressed up as a scarce, numbered luxury - with the emperor next door
as the social proof that closes the sale.
"""

import os

PITCH = "You've spent your life standing on the product in a tuxedo with nothing to drink \u2014 this cube is hand-chipped, numbered, and the last one on the continent. Buy it before the emperor next door does."


def main() -> None:
    line = PITCH.strip()
    assert 1 <= len(line) <= 199, f"pitch is {len(line)} characters"
    assert "\n" not in line and line == line.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

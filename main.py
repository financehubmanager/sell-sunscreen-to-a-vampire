"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes a single line selling sunscreen to a vampire to /output/entry.txt.

Deterministic, stdlib-only, no network, no clock, no randomness, no env.
"""

import os

ENTRY = (
    "Last Tuesday at 7:13 a.m. I put SPF 100 on a vampire. "
    "At 7:14 he was eating breakfast on a patio, "
    "and at 7:15 he asked where to buy twelve more."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

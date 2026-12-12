#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip -- a single sentence of at most 25 words
for surviving everyday adult life -- to /output/entry.txt.

The tip is 129 characters and 24 words, inside the 1-160 character gate
and the 25-word limit.
"""

import os

TIP = (
    "Tip: laundry is not a boss fight. Fold one shirt, save the game, "
    "respawn tomorrow — the pile has no deadline, but your back does."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()

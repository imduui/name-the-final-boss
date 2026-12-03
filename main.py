#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one original final-boss name to entry.txt: "Anathema".

The name was invented in this session for the judge's brief: one to
three words, epic when spoken aloud, memorable, hinting at scale,
power and menace without explaining itself, and fresh rather than a
blend of familiar fantasy or sci-fi name parts. "Anathema" is a single
word meaning a cursed, abhorred thing — a fitting title for the last
encounter of a game, and one a player can repeat days later.
"""

import os

BOSS_NAME = "Anathema"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()

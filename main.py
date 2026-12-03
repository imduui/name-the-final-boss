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


def validate_name(name: str) -> None:
    """Fail loudly if the boss name breaks the gate rules.

    The gate requires entry.txt to be UTF-8 text of 1-60 characters,
    not only whitespace, and the judge wants 1-3 words.
    """
    if not name or not name.strip():
        raise SystemExit("error: boss name must not be empty or only whitespace")
    if len(name) > 60:
        raise SystemExit(f"error: boss name is {len(name)} chars, over the 60-char limit")
    words = name.split()
    if len(words) > 3:
        raise SystemExit(f"error: boss name has {len(words)} words, over the 3-word limit")
    name.encode("utf-8")  # raises if the name is not valid UTF-8 text


def main() -> None:
    validate_name(BOSS_NAME)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")
    # Verify what was actually written: read it back and check the bytes.
    with open(entry_path, "rb") as f:
        written = f.read()
    expected = (BOSS_NAME + "\n").encode("utf-8")
    if written != expected:
        raise SystemExit(
            f"error: entry.txt mismatch: wrote {written!r}, expected {expected!r}"
        )


if __name__ == "__main__":
    main()

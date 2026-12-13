#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single Yelp-style review, in the game character's voice, to
/output/entry.txt. Deterministic, standard library only: the line is
fixed text, no randomness, no network, no input. The gate requires
1-199 characters of UTF-8 text.
"""

import os

MAX_CHARS = 199  # the gate: /output/entry.txt must be 1-199 characters

REVIEW = (
    "2/5 stars: Left me AFK in a swamp for three hours, returned, then "
    "rage-quit when a frog killed me. I'm a level-60 knight with 300 "
    "respawns. The frog sends its regards."
)


def validated_review() -> str:
    """Return the review after checking it against the gate's caps."""
    text = REVIEW.strip()
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"review is {len(text)} chars, must be 1-199"
    assert text == text.encode("utf-8").decode("utf-8")
    return text


def main() -> None:
    text = validated_review()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Game character's Yelp review of the player — Make.fun entry, v2.

v1 (bucket helmet, cheekbones allegedly) dropped from 2491/4399 to
3632/5087: a gentle vanity joke about a niche habit. This upgrade
keeps the receipts on a habit every player recognises in themselves:
die thirty times, quietly drop the difficulty to Story mode, then
tell friends the boss was easy. The character did the dying; the
player did the lying. One star, not frosty two — this is betrayal,
not disappointment — and the parallel verdict is the punchline.

The program assembles the review, checks the competition gate
(single line, 1-199 chars, UTF-8, no surrounding whitespace), and
writes it to /output/entry.txt with no trailing newline.
"""

import sys
from pathlib import Path

GATE_MAX = 199
DESTINATION = Path("/output/entry.txt")

# The review as beats, in the order the grievance happened: the
# one-star verdict up front, the deaths, the surrender, the brag,
# then the parallel punchline that assigns the blame.
STARS = "★☆☆☆☆"
BEATS = (
    "Died 30 times, dropped it to Story mode,",
    "then told his friends the boss was easy.",
    "I did the dying. He did the lying.",
)


def build_review() -> str:
    """Assemble the single-line review from its beats."""
    return STARS + " " + " ".join(BEATS)


def validate(text: str) -> None:
    problems = []
    if text != text.strip() or not text:
        problems.append("empty or padded with whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"{len(text)} chars exceeds {GATE_MAX}")
    if "\r" in text or "\n" in text:
        problems.append("contains a line break")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))
    text.encode("utf-8")


def main() -> None:
    line = build_review()
    validate(line)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

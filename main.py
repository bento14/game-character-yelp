#!/usr/bin/env python3
"""Game character's Yelp review of the player — Make.fun entry program.

Premise, judged by character evidence: the player spent three hours
sculpting this hero's face, then hid it under a bucket helmet forever.
That contradiction — vanity lavished, then buried — is the whole joke,
so it opens the line. Two frosty stars are shown, not spelled;
"cheekbones, allegedly" is the petty aside only the buried face could
write; "Would not be customized again" is the Yelp verdict.

Second editing pass (copywriter 5-pass): the first draft's "Three
hours sculpting my face in character creation, then a bucket helmet.
Forever." was cut down — "in character creation" went (sculpting a
face already says it) and the two fragments merged into "then hid it
under a bucket helmet forever", one clause with the same sting and
the player as the one doing the hiding. Final line, 149 characters:

    ★★☆☆☆ He spent three hours sculpting my face, then hid it under
    a bucket helmet forever. I have cheekbones, allegedly. Would not
    be customized again.

The program joins the review beats, checks the competition gate
(single line, 1-199 chars, UTF-8, no surrounding whitespace), and
writes the line to /output/entry.txt with no trailing newline.
"""

import sys
from pathlib import Path

GATE_MAX = 199  # competition cap, in characters
DESTINATION = Path("/output/entry.txt")

# The review as beats: vanity, burial, petty aside, verdict.
BEATS = (
    "★★☆☆☆ He spent three hours sculpting my face,",
    "then hid it under a bucket helmet forever.",
    "I have cheekbones, allegedly.",
    "Would not be customized again.",
)


def build_line() -> str:
    """Assemble the single-line review from its beats."""
    return " ".join(BEATS)


def validate(text: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    problems = []
    if text != text.strip() or not text:
        problems.append("empty or padded with whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"{len(text)} chars exceeds {GATE_MAX}")
    if "\r" in text or "\n" in text:
        problems.append("contains a line break")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    line = build_line()
    validate(line)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()

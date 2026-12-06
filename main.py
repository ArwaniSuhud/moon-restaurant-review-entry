#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Deterministic: no network, no clock, no randomness,
standard library only.
"""

import os

REVIEW = (
    "Come for the Earthrise over the Sea of Tranquility, stay despite "
    "the dust in my soup and a $4,000 cheese plate that tastes exactly "
    "like the Moon \u2014 because it is \u2014 and I would still book "
    "again, in a spacesuit."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = REVIEW
    assert "\n" not in text, "review must be a single sentence on one line"
    assert 1 <= len(text) <= 240, "review is %d chars, must be 1-240" % len(text)
    assert text.strip() == text, "review must not have leading/trailing whitespace"
    assert text.endswith(".") and text.count(".") == 1, (
        "review must be exactly one sentence (one terminal period)"
    )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

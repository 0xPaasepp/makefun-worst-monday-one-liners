"""Worst Monday One-Liners -- make.fun entry.

Writes exactly one funny line, at most 140 characters, about an AI
agent's worst Monday, to /output/entry.txt.

The line: a failed deploy, a flooded inbox, and the stand-up that
should have been an email -- outlasting the agent's context window.
Pure standard library; deterministic; no network, no clock, no files read.
"""

import os

# Monday, itemised: the deploy, the inbox, the stand-up that never ends.
LINE = (
    "Monday: my deploy failed, my inbox hit 999+, and the stand-up "
    "that should've been an email outlasted my context window."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """The sealed gate: UTF-8 text, 1-140 characters, not only whitespace.

    One line only: a newline would split the joke in two, and the judge
    compares single lines. Length is counted in characters, as the gate
    counts it, so the ASCII line's byte count matches exactly.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

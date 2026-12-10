"""The Houseplant's Long Memory entry for make.fun.

Writes one fixed, deterministic one-liner to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). No network, no randomness, no wall clock:
both runs write the same bytes.

The line:
    Do take your time -- I've started counting the days by the leaves I drop.

Why this line, against the live feed of 32 entries read before writing it
(see ../u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/FEED_CHECK.md):

- The feed is crowded with one recycled detail: brown edges / brown tips
  (4+ titles) and the soil pulling away from the pot. This line uses neither.
  Its concrete detail is fresh: the plant counts the days by the leaves it
  drops -- dropped leaves as a calendar.
- It embodies the bounty title itself: "counting the days" IS the long
  memory. The count exists only because the owner forgot to water it, so the
  polite opener ("Do take your time") turns into an accusation in the second
  clause without ever raising its voice.
- It is the plant's own weary first-person voice, one sentence, and it never
  explains its own joke: no "which means", no setup, no moral at the end.
- 72 characters, every word working: courtesy, one concrete detail of plant
  life, and the sting landing on the last four words.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "Do take your time \u2014 I've started counting the days by the leaves I drop."

MAX_CHARS = 200


def validate(text: str) -> list[str]:
    """Return a list of rule violations for a one-line entry (empty = valid)."""
    problems: list[str] = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.strip():
        problems.append("entry is only whitespace")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line houseplant note to entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="also print the entry line to stdout for inspection",
    )
    args = parser.parse_args(argv)

    text = LINE.strip()
    problems = validate(text)
    if problems:
        for p in problems:
            print(f"error: {p}", file=sys.stderr)
        return 1

    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    if args.print:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

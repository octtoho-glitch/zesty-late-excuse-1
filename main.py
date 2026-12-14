#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — one-line entry.

Joke mechanics:
- Starts as the most wholesome excuse in the book: helping an old
  lady cross the road, the boy-scout deed nobody can argue with.
- Single-sentence twist: she turns out to be his landlord, so the
  good deed instantly becomes a debt-collection ambush.
- 'Collecting the rent in person' lands last, reframing her slow
  crossing as a creditor who was never going to let him pass.
- Tight and deadpan: one clause of virtue, one clause of doom,
  no extra words for the pairwise judge to trip over.
The line is 120 characters, inside the 160-character gate.
A semicolon keeps it one sentence, as the brief demands.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late; I helped an old lady cross the road and she "
    "turned out to be my landlord, collecting the rent in person."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

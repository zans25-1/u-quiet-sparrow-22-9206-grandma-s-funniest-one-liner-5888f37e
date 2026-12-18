#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes one grandma text (<=120 characters) to /output/entry.txt.
OUTPUT_PATH may be set only for local testing.
"""
import os
from pathlib import Path

LINE = (
    "Sweetie, I told the church ladies your tattoo's a birthmark "
    "from a very artistic stork. You're welcome. Love, Grandma."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

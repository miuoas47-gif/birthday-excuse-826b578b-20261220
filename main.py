#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday."""

import os
from pathlib import Path

LINE = (
    "I remembered at 3 a.m., wrote it on my hand, then washed it off "
    "before coffee \u2014 so technically hygiene ruined your birthday, not me."
)


def validated_line() -> str:
    """Return the entry, guaranteeing the one-line length contract."""
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line of 1-200 characters")
    return LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(validated_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

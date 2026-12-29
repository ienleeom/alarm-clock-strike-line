#!/usr/bin/env python3
"""Write the one-sentence excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = "I went on strike at 6:30 after 3,285 mornings of snooze-button slaps, a 4 a.m. Monday setting and zero thanks, so today the lazy one is you."


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"Entry must be 1-280 characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

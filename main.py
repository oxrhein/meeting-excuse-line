#!/usr/bin/env python3
"""Write one short excuse line for the make.fun meeting-excuse bounty."""

import os
from pathlib import Path

LINE = (
    "Sorry, I forgot so completely that my calendar sent a search "
    "party, which found me buying coffee."
)


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    words = LINE.split()
    assert len(words) <= 20, f"line has {len(words)} words, over the limit"
    assert len(LINE) <= 150, "line is over the character limit"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(words)} words)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes exactly one line -- the coin name plus its one-sentence,
completely straight-faced pitch -- to /output/entry.txt and prints
the same line to stdout. Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "TermsAndConditions \u2014 a governance token giving every holder "
    "a vote on a 47-page agreement nobody has ever read, "
    "so the future of finance is decided by the people who scrolled "
    "straight to the bottom and clicked accept."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

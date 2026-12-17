#!/usr/bin/env python3
"""Write the one-line make.fun entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my neighbor's goat climbed into my car, ate my "
    "parking pass, and security made me negotiate its surrender."
)


def main() -> None:
    if "\n" in ENTRY or len(ENTRY) >= 160:
        raise ValueError("entry must be one line under 160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

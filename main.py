#!/usr/bin/env python3
"""Write one 3 PM text from an empty desk mug."""

import os
from pathlib import Path

TEXT = (
    "3 PM, your mug here: empty since lunch, stuck by your keyboard, "
    "I'm a decorative bowl with a handle. "
    "Refill me — your best coworker is thirsty."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

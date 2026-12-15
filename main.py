#!/usr/bin/env python3
"""Print a 5 a.m. text from a cheerful, faintly smug alarm clock."""

import os
from pathlib import Path


LINE = (
    "5:00 a.m. — morning! Your cat's been awake since 4:40, parked on "
    "your chest, and I'll admit she's doing my job better than I do."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

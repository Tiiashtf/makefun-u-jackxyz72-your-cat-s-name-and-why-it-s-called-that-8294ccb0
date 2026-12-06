#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text to /output/entry.txt: the cat's name
and the real reason behind it. No dependencies, no network, no input.
"""

import os

LINE = (
    "Kompor \u2014 named after the stove, because on her first night she "
    "curled up on top of it, still warm from dinner, and never slept "
    "anywhere else."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit("entry line must be 1-280 non-blank characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

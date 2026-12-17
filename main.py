#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one line, written to entry.txt."""

import os

TEXT = "12:00 a.m. The other pillow is decorative. I work nights."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as fh:
        fh.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()

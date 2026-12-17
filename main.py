#!/usr/bin/env python3
"""make.fun comedy bounty entry: one-line houseplant complaint."""

import os

LINE = (
    "You watered the new plant first. Understood. "
    "I'll be dropping leaves in your doorway all week."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE.encode('utf-8'))} bytes to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

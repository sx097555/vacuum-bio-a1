#!/usr/bin/env python3
"""Vacuum Bio entry: a robot vacuum's dating bio, one line, under 200 chars.

Writes the bio to /output/entry.txt.
"""
import os

BIO = (
    "ERROR 404: dust not found. I'm a robot vacuum seeking a crumb-dropper. "
    "I map your flat in 20 minutes, remember every sock, and only bump "
    "into furniture I like. Swipe right for clean floors."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(BIO)
    print(f"Wrote {len(BIO)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

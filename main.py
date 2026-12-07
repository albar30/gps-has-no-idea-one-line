#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.
"""

import os

JOKE = "Good news: you are no longer off route, because I have quietly given up on the route."


def main() -> None:
    # Gate check, mirroring the bounty gate: UTF-8, 1-200 chars, one line.
    text = JOKE.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

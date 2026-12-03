#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one funny, painfully honest one-sentence product review of
being an adult to /output/entry.txt (17 words, 95 characters).
"""

import os

ENTRY = "One star. Arrived with bills, no instructions, and a spine that now makes noises when it rains."


def main() -> None:
    # Gate self-check: entry must be 1-160 chars and at most 25 words.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()

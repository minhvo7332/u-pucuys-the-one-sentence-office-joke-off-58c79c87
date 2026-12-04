#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: write the 158-char joke to entry.txt.

One original office joke, exactly one sentence, under 200 characters.
Writes it to /output/entry.txt (UTF-8, mode 0644).
No network, no input files, no dependencies.
"""
import os

JOKE = (
    "Our manager banned the word 'synergy' in meetings, so now 14 grown "
    "adults just stand up, point at a whiteboard, and whisper it to each "
    "other like a drug deal."
)


def main():
    # Gate self-check: the sealed scorer requires 1-199 chars, one sentence.
    assert 1 <= len(JOKE) <= 199, "entry must be 1-199 chars"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

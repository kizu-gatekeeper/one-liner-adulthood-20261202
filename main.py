"""Adulthood, reviewed in one sentence.

Writes the review to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output) for make.fun's
"Adulthood, Reviewed in One Sentence" bounty.
"""

import os
import sys

LINE = (
    "One star: ordered independence, got bills, a bad back and laundry "
    "that respawns; Sunday nights feel like a loading screen for dread. "
    "Would not repurchase."
)
MAX_CHARS = 160
MAX_WORDS = 25


def main():
    if len(LINE) > MAX_CHARS:
        sys.exit(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap")
    if len(LINE.split()) > MAX_WORDS:
        sys.exit(f"line is {len(LINE.split())} words, over the {MAX_WORDS} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    if not written or len(written) > MAX_CHARS:
        sys.exit("entry.txt failed the gate: blank or over the cap")


if __name__ == "__main__":
    main()

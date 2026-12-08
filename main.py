#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to entry.txt.
Python 3.13, standard library only. Deterministic: the same line every run.
"""

import argparse
import os
import sys

ENTRY = "Three droughts, two moves, one 'new routine'. I am not thriving \u2014 I am tolerating you."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the houseplant's one-line review.")
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

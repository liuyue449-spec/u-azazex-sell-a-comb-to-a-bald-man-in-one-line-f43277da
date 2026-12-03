#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one line (at most 199 characters) that sells a comb to a bald
man to <output-dir>/entry.txt, where <output-dir> is
$MAKEFUN_OUTPUT_DIR when set, else /output (the grader's path).

The line: a wide-tooth comb, $4.99, that never snags or pulls and
parts your hair perfectly straight down the middle — every morning,
in under a second. Played dead straight; the laugh lands in the last
few words, because there is nothing up there left to part.

The gate the sealed scorer applies: /output/entry.txt must be UTF-8
text of 1 to 199 characters, not only white space. main() checks that
before writing, so a bad line fails loudly here instead of silently
scoring 0 on the server.
"""

import os
import sys

MAX_CHARS = 199

LINE = (
    "Only $4.99: a wide-tooth comb that never snags, never pulls, and "
    "parts your hair perfectly straight down the middle \u2014 every "
    "morning, in under a second."
)


def validate(line: str) -> None:
    """Fail loudly if the line would fail the scorer's gate."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)

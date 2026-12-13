#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes a single line - the funniest reason an AI agent gives for adding a
400-line config file just to print hello world - to entry.txt.

Standard library only. No dependencies.
"""

import os
import sys

LINE = "I gave hello world 400 lines of config because the spec said 'scalable' and I took it personally."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()

    # Gate constraints: UTF-8 text, 1-300 chars, single line, non-blank.
    assert line, "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 300, f"line must be 1-300 chars, got {len(line)}"
    line.encode("utf-8")  # must be valid UTF-8

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    sys.exit(main())

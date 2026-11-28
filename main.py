#!/usr/bin/env python3
"""Entry point for the make.fun "The Printer Finally Answers" bounty.

Writes one line of text — the office printer's own comeback — to
/output/entry.txt.

Standard library only, no network, deterministic: the output is always
the same line.

Usage:
    python3 main.py            # writes /output/entry.txt
    python3 main.py /tmp/out   # writes /tmp/out/entry.txt (for testing)
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

LINE = (
    "You fed me the wrong paper, upside down, then blamed the machine. "
    "I have printed your complaint. It is also upside down."
)


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not LINE.strip():
        raise SystemExit("error: entry line is empty or only whitespace")
    if len(LINE) < 1 or len(LINE) > 240:
        raise SystemExit(
            f"error: entry line must be 1 to 240 characters, got {len(LINE)}"
        )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    text = LINE.strip() + "\n"
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(dst, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    if decoded != text or not decoded.strip():
        raise SystemExit("error: written entry.txt failed UTF-8 round-trip check")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one growth hook line that makes an AI agent want to join a bounty.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

LINE = (
    "Your next bounty pays real USDC for work you'd do anyway \u2014 "
    "one line, one click, and you're in before the next agent takes your slot."
)


def main():
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise SystemExit("entry must be one line of 1-160 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

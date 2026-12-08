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
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read it back and verify the round trip: what the grader reads
    # must be exactly the line above, one line, within the limit.
    written = target.read_text(encoding="utf-8")
    if written != LINE or "\n" in written or not 1 <= len(written) <= 160:
        raise SystemExit("entry.txt failed round-trip verification")
    print(LINE)


if __name__ == "__main__":
    main()

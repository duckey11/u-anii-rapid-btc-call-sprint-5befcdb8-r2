#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one fixed 150-character Bitcoin price call to /output/entry.txt.
Python 3 standard library only. Deterministic: no time, random, network,
or external input. Validates the text (non-empty, 1-160 chars) before
writing; exits 1 on stderr on invalid input, 0 on success.
"""

import os
import sys

ENTRY = (
    "Bitcoin squeezes to $48,000 in 24 hours: the $41,500 flush wiped "
    "$3.7B of leverage and shorts are trapped above $44,000, dead if "
    "$42,000 breaks again."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        print("error: entry text is empty or whitespace only", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 160:
        print(
            "error: entry text length %d outside 1-160 characters" % len(text),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())

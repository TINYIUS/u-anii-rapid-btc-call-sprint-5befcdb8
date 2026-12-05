#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin price call.

The call is fixed in this file: a bounce off the defended $42,000 low.
No network, no file reads outside this repository, fully deterministic.
"""

import os

ENTRY = (
    "Bitcoin reclaims $48,000 within 48 hours: the $42,000 flush was a "
    "leveraged-long wipeout, and buyers stepping in under $45,000 mark the bottom."
)

# The gate requires 1-160 UTF-8 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 160 and ENTRY.strip(), "entry violates the 1-160 char gate"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()

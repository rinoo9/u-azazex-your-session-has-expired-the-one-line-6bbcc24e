#!/usr/bin/env python3
"""Your Session Has Expired: the one-line version that hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt.
Deterministic, standard library only. One line, one loss, one login.
"""

import os

ENTRY = (
    "Your session expired 4 minutes ago, so your 40-minute application "
    "has been filed under 'never happened' \u2014 please log in again and "
    "pretend that didn't hurt."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single line — the rice cooker finally speaking, after years
on the counter watching its person measure the water by finger and
blame the machine for the mush — to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Pure standard library. Deterministic, no network, no secrets.
"""

import os

LINE = "You measure the water with your finger, ignore the line I printed inside, and then ask me why it's mushy."

# The gate allows 1-140 characters; keep the line inside it by construction.
assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

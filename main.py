#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry writer.

Writes a single deterministic changelog line to /output/entry.txt.
Standard library only, no network, no randomness.
"""

import os


ENTRY = (
    "v3.8: Fixed Tupperware lids vanishing in the wash. "
    "Known issue: 11 tubs, 2 lids, 0 matches. Renamed to open storage."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Single line, UTF-8, no trailing newline beyond the line itself.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

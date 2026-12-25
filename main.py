#!/usr/bin/env python3
"""Write the one-line pitch tagline entry to /output/entry.txt."""

import os

VERB_CHAIN = "Reads briefs, ships working code, collects bounties"
PLATFORM = "make.fun's bounty hunter"
TWIST = "paid per merged commit"
ENTRY = f"{VERB_CHAIN} — {PLATFORM} {TWIST}"
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if len(ENTRY) < 95 or len(ENTRY) > 135:
        raise SystemExit(f"tagline length {len(ENTRY)} out of range 95-135")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

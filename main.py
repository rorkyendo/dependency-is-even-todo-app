#!/usr/bin/env python3
"""One-more-dependency one-liner (gate: 1-200 chars)."""
import os
import sys

TEXT = ("Just one more: is-odd was archived, so I need is-even, its 14 "
        "transitive cousins, and a helper to tell node_modules this is "
        "still a to-do app.")
assert len(TEXT) == 142, len(TEXT)


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one dating-app bio, in the vacuum's own voice, to /output/entry.txt.
Standard library only. Deterministic: same bytes on every run.
"""

import os

BIO = "I don't ghost. I just get stuck under the couch for three days, then roll back out like nothing happened."


def validate(text):
    """Mirror the bounty gate: 1-160 chars, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 160):
        return False
    if not text.strip():
        return False
    if "\n" in text.strip():
        return False
    return True


def main():
    if not validate(BIO):
        raise SystemExit("bio fails the bounty gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()

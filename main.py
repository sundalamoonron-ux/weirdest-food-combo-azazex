#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — peanut butter + pickles.

Writes a single one-line defense of a weird food combination to
/output/entry.txt.
Gate (RULES.txt): UTF-8 text, 1-199 characters, not only whitespace.
"""
import os
import sys

LINE = "Peanut butter and pickles on toast: creamy meets crunchy meets sour, and the three of them finally agree on something — a sandwich that argues with itself and still wins."

def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"gate failed: line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate failed: line is whitespace only", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in LINE):
        print("gate failed: line contains a control character (U+0000-U+001F)", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read-back verification: the written file must be byte-identical
    # to the line, one single line, and still inside the 1-199 gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch: entry.txt differs from LINE"
    assert "\n" not in written, "read-back failed: entry must be a single line"
    assert 1 <= len(written) <= 199, "read-back failed: gate 1-199 chars"
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

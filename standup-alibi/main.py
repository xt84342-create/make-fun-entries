#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry generator.
Writes the final one-line entry to output/entry.txt.
Run: python3 main.py
"""

from pathlib import Path

ENTRY = "I was stuck in a meeting about why we have too many meetings."

def main():
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_file}")
    print(ENTRY)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry generator.
Writes the final one-line entry (<160 chars) to output/entry.txt.
Run: python3 main.py
"""

from pathlib import Path

ENTRY = "The stars say: commit early, commit often, and never deploy on a Friday. The stars have seen things."

def main():
    assert len(ENTRY) < 160, f"entry is {len(ENTRY)} chars, must be under 160"
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_file}")
    print(ENTRY)

if __name__ == "__main__":
    main()

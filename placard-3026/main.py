#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry generator.
Writes the final one-line museum placard to output/entry.txt.
Run: python3 main.py
"""

from pathlib import Path

ENTRY = "Microwave, 2026. A box that heated food by humming at it. Humans stood before it watching, as if it were a tiny television for soup."

def main():
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_file}")
    print(ENTRY)

if __name__ == "__main__":
    main()

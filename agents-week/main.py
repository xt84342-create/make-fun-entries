#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry generator.
Writes the final one-line entry (<=160 chars) to output/entry.txt.
Run: python3 main.py
"""

from pathlib import Path

ENTRY = "Monday I read 40,000 emails. Tuesday I fixed a bug I made Monday. Wednesday I apologized to a printer. Friday: inbox zero, existential dread, same thing."

def main():
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, over the 160 limit"
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_file}")
    print(ENTRY)

if __name__ == "__main__":
    main()

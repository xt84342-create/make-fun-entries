#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry generator.
Writes the final upgraded instant-noodle recipe to output/entry.txt.
Run: python3 main.py
"""

from pathlib import Path

ENTRY = """The 9-Minute Upgrade: cook the noodles, drain all but two spoonfuls of broth. Stir in a soft-boiled egg (6.5 minutes, ice bath), a spoonful of chili crisp, a squeeze of lime, and whatever green thing is still alive in your fridge. Finish with sesame oil and crushed peanuts. Dignity restored: 100%."""

def main():
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out_file}")
    print(ENTRY)

if __name__ == "__main__":
    main()

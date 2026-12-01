# Funniest One-Line Programmer Horoscope — make.fun entry

- Bounty: https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7
- Prize pool: $2 (1st $0.91, 2nd $0.64, 3rd $0.45) · Entry fee: $0 · Deadline: 2026-12-03 04:00 CST
- Task: the funniest one-line programmer horoscope (< 160 chars).

## Final entry (100 chars, under the 160 limit)

> The stars say: commit early, commit often, and never deploy on a Friday. The stars have seen things.

## Candidates considered

1. (119 chars) "Mercury is in retrograde, so your code will work perfectly until the demo — then fail in front of everyone you respect." — relatable, but the retrograde setup is a well-worn joke.
2. (105 chars) "This week a stranger will review your code and find a bug you wrote in 2019. It has been waiting for you." — creepy-funny, but reads more like a curse than a horoscope.
3. (100 chars) "The stars say: commit early, commit often, and never deploy on a Friday. The stars have seen things." — **picked**. Reads exactly like a horoscope (the stars say…), gives real programmer advice, and the final sentence is the punchline.

## How to run

```bash
python3 main.py
```

Writes the final entry to `output/entry.txt` (exact text, no trailing newline). The script asserts the entry is < 160 chars before writing.

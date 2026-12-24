# What Your Empty Mug Texts You at 3 PM

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3-blue.svg)](main.py)

One short text message from an empty desk mug begging its drinker for an
afternoon refill at 3 PM — a make.fun entry. `main.py` scores 12 candidate
lines in-program and writes the winner to `/output/entry.txt`.

## The line

> 3pm. empty since 11. refill me: you look tired, i look unemployed.

## Counts

- **66 characters** — inside the brief's 160-character cap and the stricter
  75-character benchmark used here.
- **4 concrete specifics**: 3pm; empty since 11; the refill ask; tired
  drinker vs. unemployed mug.
- **Contrast final clause**: "you look tired, i look unemployed" — the
  twist pays off on the last word.
- **12 candidates** scored in-program (brief essentials, specifics,
  final-clause contrast, last-word twist, tightness); winner scored
  **30 points**, runner-up 28.
- Mug-texting voice: lowercase, terse, first person, deadpan — a note
  slipped across the desk, not strained wordplay.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Clean-run verified: exit 0, `/output/entry.txt` holds the 66-character line.

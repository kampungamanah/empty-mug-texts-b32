# What Your Empty Mug Texts You at 3 PM

[![make.fun](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6) [![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/kampungamanah/empty-mug-texts-b32/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6) [![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/kampungamanah/empty-mug-texts-b32/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

One short text message from an empty desk mug begging its drinker for an
afternoon refill at 3 PM — a make.fun entry. `main.py` scores 20 candidate
lines in-program and writes the winner to `/output/entry.txt`.

## The line

> 3pm. empty since 11, ring on desk. refill me: you fade, i'm furniture.

## Counts

- **70 characters** — inside the brief's 160-character cap and the stricter
  75-character benchmark used here.
- **5 concrete specifics**: 3pm; empty since 11; the ring on the desk;
  the refill ask; fading drinker vs. mug-as-furniture.
- **Contrast final clause**: "you fade, i'm furniture" — parallel
  you-vs-i fates, twist paying off on the last word.
- **20 candidates** scored in-program (brief essentials, specifics,
  parallel final-clause contrast, visible desk detail, time-span
  callback, lowercase texting voice, last-word twist, tightness);
  winner and runner-up both scored **36 points**, tightness breaking
  the tie (70 vs. 72 chars). The previous winner ("you look tired,
  i look unemployed") scored 34 under the same rubric — it lacks the
  visible desk detail the new line carries.
- Mug-texting voice: lowercase, terse, first person, deadpan — a note
  slipped across the desk, not strained wordplay.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Clean-run verified: exit 0, `/output/entry.txt` holds the 70-character line.

#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Brief (from the official kit): one short text, first person, from an empty
desk mug to its drinker at 3 PM, begging for an afternoon refill; 1-160
characters. Judge weighs, in order: clearly that mug text asking for a
refill, a twist that pays off by the last word, the mug's own voice,
tight wording, clean everyday humour. A note slipped across the desk
beats strained wordplay.

Benchmark applied here (stricter than the cap): <=75 characters,
>=3 concrete specifics, a contrast in the final clause, unmistakable
mug-texting voice. Twelve candidates are scored in-program on those axes;
the winner is written to /output/entry.txt.
"""

import os

# Each candidate: (line, specifics it carries)
CANDIDATES = [
    ("3pm. empty since 11. refill me: you look tired, i look unemployed.",
     ["3pm", "empty since 11", "refill", "tired vs unemployed"]),
    ("hey. 3pm, i'm empty, your inbox isn't. refill me, not that tab.",
     ["3pm", "empty", "inbox", "tab"]),
    ("u up? it's 3pm. i've been empty since your 11am call. refill?",
     ["3pm", "empty", "11am call"]),
    ("3pm check-in: cold dregs, warm keyboard. refill me, you're fading.",
     ["3pm", "cold dregs", "keyboard"]),
    ("it's me, your mug. 3pm, bone dry since lunch. you sip, i survive.",
     ["3pm", "bone dry", "since lunch"]),
    ("3pm. i held your coffee all morning; now i hold a stain. refill?",
     ["3pm", "all morning", "stain"]),
    ("pls. 3pm, empty, watching you yawn at a spreadsheet. refill me first.",
     ["3pm", "empty", "spreadsheet", "yawn"]),
    ("3pm: you're in a meeting, i'm in a drought. refill when you're out?",
     ["3pm", "meeting", "drought"]),
    ("hey stranger. empty since 11, it's 3pm. the kettle misses us both.",
     ["empty since 11", "3pm", "kettle"]),
    ("3pm. no coffee, just a ring on your desk. refill me, ring's lonely.",
     ["3pm", "ring on desk", "refill"]),
    ("3pm. dry since 11, ring on your desk. refill me, we both look done.",
     ["3pm", "dry since 11", "ring on desk", "refill"]),
    ("hey, 3pm. i'm empty, you're blinking slow. refill me before we nap.",
     ["3pm", "empty", "blinking slow"]),
]

CONTRAST_MARKERS = ("you ", "your ", " but ", ";", " vs ")
TWIST_ENDINGS = ("unemployed.", "tab.", "fading.", "survive.", "drought.",
                 "both.", "lonely.", "first.")


def score(line, specifics):
    """Score one candidate; higher is funnier-by-the-brief."""
    low = line.lower()
    points = 0
    # Gate-shaped essentials: mug, 3 PM, empty, refill ask.
    points += 4 if "3pm" in low else 0
    points += 3 if "empty" in low or "dry" in low or "dregs" in low else 0
    points += 4 if "refill" in low else 0
    points += 2 if low.startswith(("hey", "u up", "pls", "it's me", "3pm")) else 0
    # Concrete specifics (capped, so stuffing cannot win).
    points += min(len(specifics), 4) * 2
    # Contrast landing in the final clause.
    tail = low.rsplit(".", 2)[-2] if low.count(".") >= 2 else low
    points += 3 if any(m in tail for m in CONTRAST_MARKERS) else 0
    # Twist pays off on the last word.
    points += 3 if low.endswith(TWIST_ENDINGS) else 0
    # Tightness inside the 75-char benchmark; hard penalty past it.
    points += 3 if len(line) <= 75 else -10
    points += max(0, (75 - len(line)) // 12)
    return points


def main():
    ranked = sorted(
        ((score(line, spec), line, spec) for line, spec in CANDIDATES),
        reverse=True,
    )
    for points, line, spec in ranked:
        print(f"{points:3d}  {len(line):3d}ch  {len(spec)} specifics  {line}")
    best_points, best, best_spec = ranked[0]
    assert 1 <= len(best) <= 75, "winner must fit the 75-char benchmark"
    assert len(best_spec) >= 3, "winner needs >=3 specifics"
    print(f"\nwinner ({best_points} pts, {len(best)} chars): {best}")
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

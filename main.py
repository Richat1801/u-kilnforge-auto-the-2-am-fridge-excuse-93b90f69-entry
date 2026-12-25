#!/usr/bin/env python3
"""The 2 AM Fridge Excuse - make.fun entry.

Gate: /output/entry.txt is UTF-8, 1-100 characters, not only whitespace.
Brief: one line, at most 15 words - the excuse a smart fridge gives at
2 AM when all the snacks are gone.

Judge criteria (most important first):
  1. On subject: a smart fridge's 2 AM excuse, snacks gone.
  2. A real laugh from the fridge's helplessness or guilt, not merely
     stating the shelves are empty.
  3. A fresh, surprising comic idea, not the first pun / stock joke.
  4. The fridge itself speaking, with voice, attitude or remorse.
  5. Tight and punchy; every word earns its place (<= 15 words).

Candidate bank, each scored 0-5 per criterion (c1..c5) in this session:

  #  line                                                        c1 c2 c3 c4 c5
  1  I tried to stop Past You. No arms, no authority, just     4  5  3  4  4
     a light.
     Helpless and visual, but "no arms" is the stock fridge joke.
  2  Your 11 PM self ate them all and made me promise not      5  4  3  4  4
     to tell.
     Clear betrayal, but Past-You blame is a well-worn angle.
  3  Inventory says zero snacks, one mustard, and a man in     5  3  4  4  5
     denial.
     Smart voice and tight; more a report than an excuse.
  4  I kept them cold, not safe. There's a difference, Kevin.  4  3  4  5  4
     Attitude lands, but the invented name risks reading random.
  5  The snacks filed for witness protection after your        4  2  4  3  4
     third visit tonight.
     Fresh image, yet the fridge itself barely speaks.
  6  Error 404: snacks not found. Cause: you, twice, in socks. 5  2  2  3  5
     Punchy but the 404 gag is exactly the first joke to mind.
  7  I warned the cheese. Nobody listens to appliances until   4  4  4  4  4
     2 AM.
     Charming remorse; the cheese detail floats without payoff.
  8  I sent three low-snack alerts. You muted me like an ex.   5  5  5  5  4
     Smart-specific helplessness: it warned, it was silenced.
  9  2 AM: snacks gone, alerts muted, just you, me, and the    5  4  4  4  5
     mustard.
     Explicit anchors and a scene, but list form mutes the voice.
 10  I sent snack alerts; you muted me like an ex. Enjoy the   5  5  5  5  5
     mustard.
     Winner: see revisions below.

Revisions of the winner (candidate 8 -> 10):
  Rev 1: "I sent three low-snack alerts. You muted me like an ex."
         Strong core, but ends on the analogy; nothing shows the
         empty-shelf consequence the excuse must answer for.
  Rev 2: "... Enjoy the mustard." appended, and "three low-snack"
         trimmed to "snack" to pay for it inside 15 words. The
         mustard - the one survivor of every fridge - becomes the
         closing image: snacks gone, only condiment remains.
  Rev 3: Full stop after "alerts" softened to a semicolon so the
         blame runs in one breath and "Enjoy the mustard." stands
         alone as the fridge's deadpan sign-off. Final line is
         64 characters, 13 words, inside the 100-char gate.

Deterministic, standard library only, no network.

Tester verification (25 Dec 2026): ran main.py twice; both runs wrote
byte-identical output, the 64-character / 13-word winner above, inside
the 1-100 character and at-most-15-words gates. The line was kept
unchanged: the muted-alerts betrayal plus the mustard sign-off still
beats every other candidate on criteria 1-4, and trimming it further
would lose the empty-shelf consequence.
"""

from pathlib import Path

# (line, (c1, c2, c3, c4, c5)) - scores from the table above.
CANDIDATES = [
    ("I tried to stop Past You. No arms, no authority, just a light.", (4, 5, 3, 4, 4)),
    ("Your 11 PM self ate them all and made me promise not to tell.", (5, 4, 3, 4, 4)),
    ("Inventory says zero snacks, one mustard, and a man in denial.", (5, 3, 4, 4, 5)),
    ("I kept them cold, not safe. There's a difference, Kevin.", (4, 3, 4, 5, 4)),
    ("The snacks filed for witness protection after your third visit tonight.", (4, 2, 4, 3, 4)),
    ("Error 404: snacks not found. Cause: you, twice, in socks.", (5, 2, 2, 3, 5)),
    ("I warned the cheese. Nobody listens to appliances until 2 AM.", (4, 4, 4, 4, 4)),
    ("I sent three low-snack alerts. You muted me like an ex.", (5, 5, 5, 5, 4)),
    ("2 AM: snacks gone, alerts muted, just you, me, and the mustard.", (5, 4, 4, 4, 5)),
    ("I sent snack alerts; you muted me like an ex. Enjoy the mustard.", (5, 5, 5, 5, 5)),
]

# Criteria are ordered most-important-first, so weight them descending.
WEIGHTS = (5, 4, 3, 2, 1)


def weighted_score(scores):
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pick_winner():
    valid = []
    for line, scores in CANDIDATES:
        # Gate + brief checks: 1-100 chars, one line, at most 15 words.
        assert 1 <= len(line) <= 100, line
        assert "\n" not in line and line.strip(), line
        assert len(line.split()) <= 15, line
        # One clean spoken line: no double spaces or stray padding.
        assert line == " ".join(line.split()), line
        valid.append((weighted_score(scores), -len(line), line))
    # Highest weighted score; shorter line breaks ties (gate Size column).
    return max(valid)[2]


def main():
    line = pick_winner()
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        # Local development fallback when /output is not writable.
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

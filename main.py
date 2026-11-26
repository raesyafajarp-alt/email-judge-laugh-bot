#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — make.fun entry.

A deterministic program that drafts six candidate one-liners, scores
each against the judge's five criteria, and writes the winning line
(one line, 1-200 characters) to /output/entry.txt.

Criteria (weights 5-4-3-2-1, most important first):
  1. A funny one-line joke a stranger gets in one read (weight 5)
  2. Surprise: sets up an expectation, then breaks it (weight 4)
  3. Tight: every word earns its place, laugh lands at the end (weight 3)
  4. Fresh: not a stock joke, not a pun everyone has heard (weight 2)
  5. Reads cleanly out loud, no muddled wording (weight 1)

Scores are fixed in the table below (each criterion 0-10), so the
program is fully deterministic: same input, same winner, same bytes.
Score rows are validated (five 0-10 integers each); ties go to the
shorter line, then to the earliest candidate.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# (text, [readable, surprise, tight, fresh, clean]) — scores 0-10 each.
CANDIDATES = [
    (
        "I tried to be spontaneous today, so I scheduled it for 3 PM tomorrow.",
        [8, 8, 9, 6, 9],
    ),
    (
        "My plant died, so I bought a cactus. It died too. The desert "
        "has now filed a restraining order against me.",
        [9, 9, 8, 8, 9],
    ),
    (
        "I asked the mirror for a second opinion. It agreed with the "
        "first one: I'm the problem.",
        [8, 8, 9, 8, 9],
    ),
    (
        "I asked my dog who ate the homework. He blamed the cat. The "
        "cat died three years ago.",
        [9, 9, 9, 8, 9],
    ),
    (
        "My bank called about my overdraft. I told them I'm overdrawn "
        "emotionally too, so we're even.",
        [7, 7, 8, 6, 9],
    ),
    (
        "I finally organized my life: everything's in boxes labeled "
        "'miscellaneous', stacked in a room called 'later'.",
        [8, 7, 8, 7, 9],
    ),
]

WEIGHTS = [5, 4, 3, 2, 1]  # readable, surprise, tight, fresh, clean


def score(scores):
    """Weighted total (max 150).

    Guards the table: exactly one 0-10 integer per weight, so a typo
    can never silently crown the wrong line.
    """
    if len(scores) != len(WEIGHTS):
        raise ValueError("expected %d scores, got %d" % (len(WEIGHTS), len(scores)))
    for s in scores:
        if not isinstance(s, int) or not 0 <= s <= 10:
            raise ValueError("score out of range 0-10: %r" % (s,))
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pick_winner():
    """Highest weighted score.

    Ties go to the shorter line first — criterion 3 says the laugh
    must land in a single read, and the shorter line lands faster —
    then to the earliest candidate.
    """
    best_text, best_total = None, -1
    for text, scores in CANDIDATES:
        total = score(scores)
        if total > best_total or (
            total == best_total and len(text) < len(best_text)
        ):
            best_text, best_total = text, total
    return best_text, best_total


def validate(text):
    """The competition gate: UTF-8, 1-200 chars, one line, not blank."""
    text.encode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 200, "length %d outside 1-200" % len(text)
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.strip(), "must not be only whitespace"
    return True


def main():
    for text, scores in sorted(
        CANDIDATES, key=lambda c: (-score(c[1]), len(c[0]))
    ):
        print("%3d/150  %3d chars  %s" % (score(scores), len(text), text))
    winner, total = pick_winner()
    validate(winner)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(winner + "\n")
    # Read back and re-check: what the grader reads must be exactly
    # the validated winner, not a stale or half-written file.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == winner + "\n", "entry.txt does not match winner"
    validate(written.rstrip("\n"))
    print("winner (%d chars, score %d/150): %s" % (len(winner), total, winner))


if __name__ == "__main__":
    main()

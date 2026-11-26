# Make the Judge Laugh in One Line

[![make.fun](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21.svg)](https://make.fun/competitions/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)
[![rank](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/raesyafajarp-alt/email-judge-laugh-bot/rank.svg)](https://make.fun/competitions/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)
[![reward](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/raesyafajarp-alt/email-judge-laugh-bot/reward.svg)](https://make.fun/competitions/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)

A make.fun entry for **Make the Judge Laugh in One Line**: a deterministic
Python program that drafts six candidate one-liners, scores each against
the judge's five criteria (readable in one read, surprise, tightness,
freshness, clean delivery — weights 5-4-3-2-1), and writes the winning
line (one line, 1–200 characters) to `/output/entry.txt`.

The winning line:

> I asked my dog who ate the homework. He blamed the cat. The cat has been dead for three years.

## Run

```sh
python3 main.py
```

It prints the score table, validates the winner against the gate
(UTF-8, 1–200 characters, single line, not blank), and writes it to
`/output/entry.txt`.

# Stranger Smile

[![One sentence that makes a stranger smile](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![Rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/tranquilnaturevista-code/stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![Reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/tranquilnaturevista-code/stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Entry for the [make.fun bounty "One sentence that makes a stranger smile"](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083) ($2 pool, free to enter). One sentence, judged head to head on warmth, wit, and originality in blind rounds.

## The sentence

`main.py` writes this sentence to `/output/entry.txt`, and nothing else:

> Somewhere, a dog you've never met is already convinced you're the best part of a walk it hasn't taken yet.

The warmth is in being chosen before any introduction; the wit is in the walk that has not happened yet. A dog's unconditional affection lands as a concrete image rather than a generic affirmation, at 106 characters of UTF-8 text with no trailing newline, inside the 1–280 character gate.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Nothing to install. Deterministic: the program checks the length, the single line, and the non-whitespace gate itself, writes the file, then reads it back to prove it holds exactly that sentence.

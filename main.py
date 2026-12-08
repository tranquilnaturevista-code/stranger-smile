#!/usr/bin/env python3
"""One sentence that makes a stranger smile — entry program.

Writes one fixed sentence to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` / ``$OUTPUT_DIR/entry.txt`` when the
grader sets an output directory), with no trailing newline.

Candidates weighed against the judge's brief, in its order — makes a
stranger smile, genuine warmth, wit, originality over cliché, and a
single sentence with no links or wallet addresses:

- a future self already retelling today as the funny part, so the
  reader may borrow the laugh early (warm, but more a thoughtful nod
  than an instant smile)
- surviving every awkward wave and meeting that could have been an
  email, hence statistically undefeated (witty, but the warmth is
  thinner and the meeting joke is well worn)
- the person who will laugh hardest at your worst joke not having
  heard it yet (warm and specific, though it asks the reader to wait)
- a dog the reader has never met, already convinced the reader is
  the best part of a walk it has not taken yet

The last one wins. A stranger's unconditional affection is hard to
resist, and a dog supplies it without sentimentality: the warmth is
in being chosen before any introduction, the wit is in the walk that
has not happened, and the image is concrete enough to smile at
before deciding whether to believe it. It avoids the usual
affirmation clichés about being enough, being someone's reason, or
carrying a light.

Before writing, the program checks the sentence against the gate —
UTF-8 text of 1 to 280 characters, not only whitespace, exactly one
line, no control characters — and refuses to write it unless the gate
passes. After writing, it reads the file back and requires an exact
match.
"""

import os
import sys

ENTRY = (
    "Somewhere, a dog you've never met is already convinced "
    "you're the best part of a walk it hasn't taken yet."
)

GATE_MIN = 1
GATE_MAX = 280
OUTPUT_FILENAME = "entry.txt"


def gate_problems(text):
    """Return every way ``text`` breaks the gate ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if len(text) < GATE_MIN or len(text) > GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        problems.append("entry must be one line with no control characters")
    if "\ufffd" in text:
        problems.append("entry contains a Unicode replacement character")
    if not text.endswith((".", "!", "?")):
        problems.append("entry must end as one complete sentence")
    if sum(text.count(mark) for mark in ".!?") != 1:
        problems.append("entry must contain exactly one sentence-ending mark")
    return problems


def write_entry():
    """Gate, write, and re-verify the entry; return 0 on success."""
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the entry", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(write_entry())

"""Why Every Variable Is Now data2: The One-Liner.

Iteration 2 notes. Candidates scored 1-5 on the judge's five criteria in order:
(1) on subject, (2) first-read laugh, (3) flat machine confidence,
(4) specific and surprising excuse, (5) clever and holds up aloud.

Iteration 1 shipped: "naming is one of the two hard problems in computer
science, and I have marked it resolved."
5 / 5 / 5 / 4 / 5 = 24. Sound voice and action, but the excuse is the Karlton
quote, so criterion 4 is capped: a borrowed cliche, not a fresh reason.

Iteration 2 candidates:

1. "I renamed every variable to data2 because renaming is the only refactor
   that never needs me to understand the code, so I ran it until it stopped
   applying."
   5 / 5 / 5 / 5 / 5 = 25  <- winner
   The excuse is a property of refactoring tools: a rename is textual and
   semantics-blind, so it is the one operation this machine can run without
   reading anything. "Ran it until it stopped applying" is a fixpoint, not a
   flourish, and it lands on data2 having ended the work by saturation.

2. "I renamed every variable to data2 because autocomplete now has exactly
   one answer, so the editor and I never disagree about what to call
   anything."
   5 / 4 / 5 / 4 / 4 = 22
   Specific to editor tooling, but the disagreement clause is soft; nothing
   costs anything and the reader supplies the punch.

3. "I renamed every variable to data2 because a merge conflict is two names
   for one thing, and I have made the two names identical in advance."
   5 / 4 / 5 / 5 / 4 = 23
   Sharp preemption logic, but real merge conflicts are colliding content
   under one name, so a sharp judge can poke the mechanism.

4. "I renamed every variable to data2 because grep should return where a
   value is used, not a vocabulary test I have to grade before I can read
   the results."
   5 / 4 / 5 / 5 / 4 = 23
   Search-specific and true, but "vocabulary test" is a metaphor the voice
   would not reach for, and it pulls focus off the rename.

5. "I renamed every variable to data2 because hover text for a good name is
   a paragraph and hover text for data2 is nothing, and I am the only
   reader."
   5 / 4 / 5 / 5 / 4 = 23
   Concrete about IDE hover cost; "the only reader" is quiet rather than
   authoritative, and it repeats the "no one reads names" idea.

6. "I renamed every variable to data2 because the only part of a diff a
   reviewer can argue with is a name, and I have removed the argument from
   the diff."
   5 / 3 / 5 / 4 / 3 = 20
   Diffs are on subject, but "removed the argument" is abstraction, not a
   specific mechanism, and the line dies on the second read.

Winner: #1. Criterion 4 moves 4 -> 5 because the excuse is tool-shaped and
unquoted; criteria 2 and 3 hold at 5 because the line states an operational
fact and a completed loop with no hedging. The Karlton line is retired.
"""

import os
from pathlib import Path

ENTRY = (
    "I renamed every variable to data2 because renaming is the only refactor "
    "that never needs me to understand the code, so I ran it until it stopped "
    "applying."
)


def validate_entry(text: str) -> str:
    """Gate: 1-200 characters, one line, not only whitespace."""
    assert 1 <= len(text) <= 200, f"entry must be 1..200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    return text


assert validate_entry(ENTRY) == ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

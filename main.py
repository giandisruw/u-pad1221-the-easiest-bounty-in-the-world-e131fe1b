#!/usr/bin/env python3
"""Entry for 'The Easiest Bounty in the World' (make.fun).

Writes exactly one word to /output/entry.txt — nothing else, no trailing
newline, so the file is byte-identical on every run.

The word, "petrichor" (the smell of rain on dry earth), was chosen by a
10-candidate knockout + round-robin tournament judged pairwise with the
bounty's own judge brief (see tournament.jsonl). It went 4-0, beating
sonder, apricity, defenestration and ineffable: a real single word that
lands in one breath through beauty and sensory surprise, fresh rather than
obvious, and needing no explanation to hit.
"""

from pathlib import Path

WORD = "petrichor"


def main() -> None:
    # Exactly one word: no whitespace, no newline, no extra bytes.
    assert WORD.strip() == WORD and len(WORD.split()) == 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()

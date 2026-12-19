#!/usr/bin/env python3
"""Write the one-line grandma explanation to the entry file."""

import os
from pathlib import Path

# One sentence, kitchen-first, revised for punch: the active absurdity
# "I cook the village office computers" beats naming a "computer cook" --
# Grandma pictures the machines on the stove. Then the triad escalates in
# parallel participles: records shelved like spices (the systems and
# data), letters served hot (residents waiting on paperwork), printer
# unjammed -- ending on the idiom "boils over", so the queue, not just
# the pot, is about to spill.
LINE = (
    "Grandma, I cook the village office computers: records shelved like "
    "spices, letters served hot, printer unjammed before the queue boils over."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"line is {len(words)} words, limit is 25"
    assert len(LINE.encode("utf-8")) <= 140, "line is over 140 bytes"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    assert "village office computers" in LINE, "keep the job recognisable"
    assert LINE.endswith("queue boils over."), "keep the punch on the last words"

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(words)}-word line to {out}")


if __name__ == "__main__":
    main()

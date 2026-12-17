#!/usr/bin/env python3
"""Write the one-line grandma explanation to the entry file."""

import os
from pathlib import Path

# One sentence: "write instructions" says what a prompt engineer does in
# plain words, and "your soup" lands the glue joke right on Grandma's table.
LINE = (
    "I'm a prompt engineer, Grandma: I write instructions for a robot cook "
    "who read every cookbook but might still put glue in your soup."
)


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, f"line is {len(words)} words, limit is 25"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"
    assert "robot cook" in LINE and "glue in your soup" in LINE, "keep the premise"

    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(words)}-word line to {out}")


if __name__ == "__main__":
    main()

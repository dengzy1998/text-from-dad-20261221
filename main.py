#!/usr/bin/env python3
"""Text From Dad v2: the search bar that was not a search bar.

Dad meant to ask the internet a question. He asked his son instead,
in the same breath, without noticing: how do I tell my son I sent
$500 instead of $50, and his mother cannot know. The extra zero is
the whole disaster, ten times the money, and the number is not
decoration. It is the consequence he is now trying to unsend.

Then the line reinterprets itself. Also he is reading this. The
search query becomes a confession delivered to the one person it
was about, and Dad, mid-panic, does what dads do: he issues orders
to cover the accident. Hi son. Delete this. Bring pie Sunday. The
cover-up and the Sunday appointment arrive in the same lowercase
run-on, because a dad who cannot work the phone can still work a
dinner table, and pie is how this family settles accounts.

Mother is the second character even in absentia: she cannot know,
which tells the kid everything about who really runs the budget.
No capital letters, no signature, no punctuation to speak of. A
real dad typed this into the wrong box and hit send, and the
authenticity is the joke: the kid is reading his own search query.

Mechanically, this program assembles the line from its clauses,
validates that the result is a single line of between 1 and 160
characters of valid UTF-8 text, and writes it with no trailing
newline to entry.txt inside the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
The file is made world-readable with mode 0644 so the grader can
read it regardless of the user the sandbox runs as. Standard
library only; no network, no randomness, same line every run.
"""

import os
import stat
import sys
from pathlib import Path

# The line is built clause by clause so each beat is visible in the
# source, in order: the search query Dad typed to his son by accident, the
# extra zero and the mother who cannot know, the moment he realizes
# the kid is reading it, and the cover-up orders that end, the way
# all dad emergencies end, with pie on Sunday.
CLAUSES = [
    "how do i tell my son i sent $500 instead of $50",
    "and his mother cannot know",
    "also he is reading this hi son delete this bring pie sunday",
]


def build_line() -> str:
    """Join the clauses into the single dad text."""
    return " ".join(CLAUSES)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 characters, real text."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    line = build_line()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the entry is exactly the text Dad sent.
    out_path.write_bytes(line.encode("utf-8"))
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Text From Dad: already measured.

A kid sends Dad a photo of the new place and, somewhere in the
message, the hope that Dad will come and help with the couch. Dad
replies the way dads reply: first the refusal, flat and complete.
He is not driving over to measure a couch from a photo. Case closed.

Except the case was never open, because the second beat reverses
the first: already measured, won't fit. He studied that photo the
moment it arrived, the way he studies every photo his kid sends,
and the verdict was in before the refusal was typed. The refusal
was theatre. The measuring was love, done in advance, without
being asked and without saying so until now.

Then the appointment, set by him, not negotiated: Saturday 9am.
Tools loaded, because a dad who has measured the couch has already
planned the rescue. And mother riding shotgun, the second rescuer,
the one who brings food, opinions, and the authority to declare
the new place a home. Two parents in a truck at 9am is the whole
childhood in one image, and the kid asked for none of it and gets
all of it.

That stack is the joke and the truth at once: refusal, secret
preparation, unilateral schedule, both parents mobilised. Only a
dad sends a no that was always a yes, with a time attached.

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
# source: the flat refusal, the reversal that he measured the couch
# from the photo long ago, the Saturday appointment he sets without
# asking, and the truck already loaded with tools and mother. The
# signature rides on the last clause because Dad signs his texts
# the way he signs a work order: after the plan, not before it.
# The ellipsis before the reversal is the pause where Dad pretends
# to reconsider a decision he made when the photo first arrived.
CLAUSES = [
    "Not driving over to measure your couch from a photo.",
    "...Already measured: won't fit.",
    "Saturday 9am, tools loaded, mother riding shotgun. -Dad",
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

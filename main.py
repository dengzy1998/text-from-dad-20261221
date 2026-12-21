#!/usr/bin/env python3
"""Text From Dad: mother riding shotgun.

A kid sends Dad a proud photo of the new place. Dad does not reply
the way the kid hoped. He zooms in, the way dads do, and audits the
photograph like a building inspector who also happens to be family.

The line escalates in three beats. First the compliment that is not
really a compliment: nice place. Then the evidence, read straight
off the photo in one breath: the couch will not fit, the sink is
leaking, the plant is dead. Each item is a small dad verdict, and
together they say he studied this picture far longer than anyone
asked him to.

Then the item that reinterprets the whole audit: and you're not in
it. The kid sent a photo of an empty room, and Dad noticed the one
thing actually missing. That is the warmth under the bluntness, and
the funniest line on the list, because the inspector turns back
into a father checking whether his kid is alright.

The close is pure dad logistics. No discussion, no asking: Saturday
9am, tools loaded, mother riding shotgun. Tools fix the sink.
Mother fixes everything else, including the empty room. Two parents
in a truck at 9am is the whole childhood in one image, and the kid
asked for none of it and gets all of it, signed by Dad like a work
order: after the plan, not before it.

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
# source: the flat compliment, the three photo diagnoses in one
# breath, the missing kid who reinterprets the audit, and the
# Saturday rescue Dad schedules without asking, tools in the truck
# bed and mother in the passenger seat where she supervises both.
# The signature rides on the last clause, after the plan is set.
CLAUSES = [
    "Nice place.",
    "Couch won't fit, sink's leaking, plant's dead, and you're not in it.",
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

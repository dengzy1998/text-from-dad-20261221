#!/usr/bin/env python3
"""Text From Dad v2: the search bar that was not a search bar.

Dad meant to ask the internet a question. He asked his son
instead, in the same breath, without noticing what his thumbs
had done. How do I tell my son I sent $500 instead of $50, and
his mother cannot know. That is not a message. That is a search
query, typed by a man who believes the phone will keep his
secret, into the one conversation where the secret cannot live.

The extra zero is the whole disaster. Fifty dollars is a dad
being generous. Five hundred is a dad explaining himself at the
kitchen table, and the number in the line is not decoration or
a statistic. It is the consequence itself, ten times too large,
already sent, already sitting in his son's account, already
impossible to unsend no matter what the search results say.

Mother is the second character even though she never appears.
She cannot know, which tells the kid everything about who
really runs the family budget and whose approval Dad is
actually afraid of losing. Every kid reading this line has met
that mother. Every dad reading it has been that dad, standing
in the driveway, doing arithmetic he should have done before
he pressed send, hoping the phone knows a way out.

Then the line reinterprets itself, the way the best dad texts
do. Also he is reading this. The search query becomes a
confession delivered directly to the one person it was about,
and Dad, caught mid-panic, does what dads have done since
long before phones existed. He issues orders to cover the
accident. Hi son. Delete this. Bring pie Sunday. The cover-up
and the Sunday appointment arrive in the same lowercase
run-on, because a dad who cannot work the phone can still
work a dinner table, and pie is how this family settles
accounts that money started and pride cannot finish.

There are no capital letters in the line, no punctuation to
speak of, and no signature, because a man typing a search
query does not sign it. The authenticity is the joke. The kid
is not reading a joke about a dad. The kid is reading his own
father's search history, live, addressed to him by accident,
and the laugh lands because everyone in the family already
knows exactly how Sunday dinner is going to go.

Mechanically, this program assembles the line from its
clauses, validates that the result is a single line of
between 1 and 160 characters of valid UTF-8 text, and writes
it with no trailing newline to entry.txt inside the output
directory named by the MAKEFUN_OUTPUT_DIR environment
variable, defaulting to /output. The file is made
world-readable with mode 0644 so the grader can read it
regardless of the user the sandbox runs as. Standard library
only; no network, no randomness, the same line every run,
because Dad would send exactly this text every single time.
"""

import os
import stat
import sys
from pathlib import Path

# The line is built clause by clause so that each beat of the
# joke is visible in the source, in the order Dad typed it.
# First comes the search query itself, the question he meant
# for the internet, with the extra zero already inside it.
# Then the mother who cannot know, the real authority in the
# house, invoked in five words. Then the realization, the
# greeting, the cover-up order, and the pie, all in one
# breath, because panic does not use punctuation.
CLAUSES = [
    "how do i tell my son i sent $500 instead of $50",
    "and his mother cannot know",
    "also he is reading this hi son delete this bring pie sunday",
]


def build_line() -> str:
    """Join the clauses into the single dad text.

    The clauses are joined with single spaces and nothing
    else, because Dad did not stop to punctuate. What the
    kid receives is one unbroken run of lowercase panic,
    exactly as typed, with the search query, the secret,
    the realization, and the pie all sharing one breath.
    """
    return " ".join(CLAUSES)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 characters, real text.

    The competition gate accepts a single line of between
    one and one hundred sixty characters of valid UTF-8
    text that is not only white space. Anything else is
    refused here, before writing, so the program can never
    produce an entry the sealed scorer would mark invalid.
    """
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    """Build the line, validate it, and write the entry file.

    The output directory comes from the MAKEFUN_OUTPUT_DIR
    environment variable and defaults to /output, which is
    where the grader looks for the entry. The text is
    written with no trailing newline, because the entry is
    exactly what Dad sent and not one byte more, and the
    file is made world-readable with mode 0644 so that any
    user the sandbox runs as can read the entry back and
    grade it. Running the program twice writes the same
    bytes twice; there is no state and nothing to clean up.
    """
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

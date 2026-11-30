#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio (make.fun).

A program that writes exactly one original line to /output/entry.txt:
the funniest dating-app bio a robot vacuum cleaner would post about
itself, in 160 characters or fewer.

The line is one static literal. It is written as three beats, matching
how the judge reads it:
  1. machine life — mapping, the sock it ate, the dock it comes home to,
     so it sounds like the vacuum wrote it, not a product description;
     the sock is a confession ("ate a sock once"), not a boast, which
     keeps the voice self-deprecating rather than a spec sheet;
  2. dating voice — "Looking for someone", flirty and self-deprecating,
     a voice a person would swipe on;
  3. punch on the last words — the romantic sacrifice is framed as the
     most vacuum thing of all: getting stuck under the couch.
The angle is fresh (loyalty to the dock + getting stuck as devotion),
not the stock "I suck" / bumping-into-walls jokes.

No network, no secrets, no input files. Deterministic: every run
writes the same line, so the two grading runs agree.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# The entry: one static literal, exactly as judged.
BIO = (
    "I map fast, ate a sock once, and always come home to my dock. "
    "Looking for someone worth getting stuck under the couch for."
)

# Stock vacuum jokes the judge has heard a thousand times; the line
# must avoid them so the humour reads as fresh, not borrowed.
STOCK_PHRASES = ("i suck", "bump into", "clean up nice", "dirt bag")


def self_check(line: str) -> str:
    """Check the line against the gate and the judge's brief.

    Returns the cleaned line, or raises ValueError with the failure.
    """
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("line is not a single line")
    text.encode("utf-8")  # the gate requires UTF-8 text
    lowered = text.lower()
    if not any(word in lowered for word in ("dock", "map", "sock")):
        raise ValueError("line lacks the vacuum's own life")
    if not any(word in lowered for word in ("looking for", "swipe")):
        raise ValueError("line lacks dating-app voice")
    if any(phrase in lowered for phrase in STOCK_PHRASES):
        raise ValueError("line uses a stock vacuum joke")
    if not text.endswith("couch for."):
        raise ValueError("punch does not land on the last words")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write exactly the line — no trailing newline, no extra bytes."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main(argv=None) -> int:
    path = (argv or [None])[0] if argv else None
    target = path or os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    try:
        line = self_check(BIO)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, target)
    print(f"wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

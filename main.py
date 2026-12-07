#!/usr/bin/env python3
"""Late-for-Work Excuse v3 — make.fun entry.

Writes the chosen one-line excuse to /output/entry.txt.
Best-version evolution of v2: keeps the winning shape (an apology, an
absurd good-deed errand I stopped for, and a deadpan rule about a named
ordinary person) and swaps in a fresh errand and a fresh name — returning
a raccoon's library card, and you don't argue with Brenda from accounting.
Stdlib only, no network, deterministic.
"""

import os

# The excuse is built in three beats, mirroring the v2 shape:
# (1) the apology, said at the office door;
# (2) the errand — an absurd good deed I stopped for;
# (3) the rule — a deadpan law about a named ordinary person.
APOLOGY = "Sorry I'm late \u2014 "
ERRAND = "I stopped to return a raccoon's library card, "
RULE = "and you don't argue with Brenda from accounting."

TEXT = APOLOGY + ERRAND + RULE


def validate(text):
    """Gate mirror: UTF-8 text, 1-120 chars, no newline inside."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry length out of range: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the entry output path; /output by default."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    text = validate(TEXT)
    with open(output_path(), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

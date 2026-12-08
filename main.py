#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for make.fun competition
u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

The program writes exactly one sentence to /output/entry.txt.
The sentence is fixed and deterministic: the same text on every run.
"""

import os
import sys

# The entry: one warm, witty sentence for a complete stranger.
ENTRY_TEXT = (
    "You have the kind of smile that makes a bad Tuesday "
    "feel personally embarrassed for showing up."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 280 characters, not only
    whitespace, and a single sentence with no links or wallet addresses.
    Returns a list of problems; an empty list means the text is valid.
    """
    problems = []

    if not isinstance(text, str):
        return ["entry is not text"]

    if len(text) < 1:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry spans more than one line")
    if "http://" in text or "https://" in text or "www." in text:
        problems.append("entry contains a link")

    # A single sentence: exactly one sentence-ending mark, at the end.
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        problems.append("entry is not exactly one sentence")

    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)

    # Read the file back and confirm it holds exactly the validated text,
    # so a partial or altered write can never pass silently.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        print("invalid entry: file does not match validated text",
              file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(ENTRY_TEXT), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

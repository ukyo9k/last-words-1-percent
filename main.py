#!/usr/bin/env python3
"""Last Words at 1 Percent -- make.fun bounty entry.

Writes the phone's last words as its battery hits 1% to /output/entry.txt.

Python 3, standard library only, fully deterministic: the same line is
written on every run, with no input, no network and no randomness.

The joke: the phone gives a cover story for its own death ("died of natural
causes"), then immediately betrays itself with the evidence -- 47 open tabs
and a flashlight that has been on since Tuesday -- so the reader realises
the owner's neglect is what actually killed it.
"""

import hashlib
import os
import sys

# The phone's last words at 1% battery. One line, under 200 characters.
ENTRY = (
    "If anyone asks, I died of natural causes. "
    "Ignore the 47 open tabs and the flashlight "
    "that's been on since Tuesday."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def verify(text):
    """Check the entry against the competition gate.

    Returns a list of problems; an empty list means the entry is valid:
    UTF-8 text, 1 to 200 characters, a single line, not only whitespace.
    """
    problems = []
    if not isinstance(text, str):
        problems.append("entry is not text")
        return problems
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "  " in text:
        problems.append("entry has a double space")
    return problems


def confirm_written():
    """Read /output/entry.txt back and confirm it holds exactly ENTRY."""
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY.encode("utf-8"):
        return "bytes on disk do not match the entry"
    return None


def main():
    problems = verify(ENTRY)
    if problems:
        for problem in problems:
            print("invalid: %s" % problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    mismatch = confirm_written()
    if mismatch is not None:
        print("invalid: %s" % mismatch, file=sys.stderr)
        return 1

    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(ENTRY)))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())

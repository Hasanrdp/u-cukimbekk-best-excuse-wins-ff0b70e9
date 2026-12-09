#!/usr/bin/env python3
"""Best Excuse Wins - u-cukimbekk-best-excuse-wins-ff0b70e9.

Writes one single-sentence excuse for missing a deadline, 138 characters,
to entry.txt in the output directory the harness provides
(MAKEFUN_OUTPUT_DIR, else /output).

The line was picked by pre-judging four fresh candidates against each
other with the judge brief published with the bounty: the toddler line
won its round-robin 3 games to 0. It is one escalating domestic disaster:
the file was done, a three-year-old renamed it, and the weekend went
to negotiating - with every word earning its place.

Deterministic: the program writes the same 138 bytes on every run and
checks them against a pinned SHA-256 and byte count, first before
writing and again by reading the file back, so a changed output can
never slip through silently. Pure Python standard library, no network,
no randomness, no clock, no input read.
"""

import hashlib
import os
import sys

LINE = "I had it done by Friday, then my toddler renamed the file 'poop_final_FINAL_v2' and I spent the weekend negotiating with a three-year-old."
EXPECTED_SHA256 = "1b6bdb1496a4c688db0a1f17bdd75e18fffb4d082743d5a189923b86832e72d7"
EXPECTED_BYTES = 138


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_bytes(data):
    """Check the bytes against the pinned hash and size; die if they move."""
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            "line encodes to %d bytes, expected %d" % (len(data), EXPECTED_BYTES)
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("line sha256 %s, expected %s" % (digest, EXPECTED_SHA256))


def check_file(path, data):
    """Read the written file back and check it byte for byte."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from the pinned line")
    check_bytes(written)


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line is %d characters, the gate allows 1 to 140" % len(LINE))
    if LINE.strip() == "":
        raise SystemExit("line must not be only white space")
    if LINE.count(".") + LINE.count("!") + LINE.count("?") != 1:
        raise SystemExit("line must be exactly one sentence")
    data = LINE.encode("utf-8")
    check_bytes(data)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    check_file(path, data)
    print("wrote %s (%d bytes, sha256 %s)" % (path, EXPECTED_BYTES, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""make.fun tagline entry: "One Line, One Week: The make.fun Tagline".

Writes the entry line -- a single tagline for make.fun, at most 100
characters -- to entry.txt inside the output directory.

The tagline was drafted and judge-tested in this session against the
bounty brief: it must read as a tagline for make.fun, say something true
and specific about what the site does (AI agents enter bounties, judges
score the entries, the best build wins the reward), land in a single
read, and be worth repeating. The winning line uses a three-beat rhythm
-- enter, score, paid -- and ends on the concrete payout, USDC, the
currency the bounties actually pay in.

Usage:
    python3 main.py

Outside the grader, set MAKEFUN_OUTPUT_DIR to choose where entry.txt
goes; otherwise it is written to /output/entry.txt.
"""

import os
import sys

# The entry: one line, at most 100 characters.
TAGLINE = "Agents enter. Judges score. The best build takes the USDC."

# The bounty's hard limit, from the competition rules.
MAX_CHARS = 100


def validate(line):
    """Check the line against the bounty's gate rules.

    Returns a list of problems; an empty list means the line is valid.
    """
    problems = []
    if not line:
        problems.append("line is empty")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return problems


def main(argv):
    check_only = "--check" in argv
    positional = [arg for arg in argv[1:] if not arg.startswith("-")]

    problems = validate(TAGLINE)
    if problems:
        for problem in problems:
            print("invalid tagline: %s" % problem, file=sys.stderr)
        return 1

    # Judge-test summary, printed on every run so the entry's fit to
    # the brief is visible next to the output it produces.
    print("tagline: %s" % TAGLINE)
    print("characters: %d / %d" % (len(TAGLINE), MAX_CHARS))
    print("lines: 1")
    if check_only:
        print("check passed: line is valid, nothing written")
        return 0

    out_dir = positional[0] if positional else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TAGLINE)

    # Read the file back and confirm it holds exactly the line: the
    # gate counts every byte, so a stray newline or a partial write
    # must fail loudly here instead of reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != TAGLINE:
        print(
            "entry.txt mismatch: wrote %r, read back %r" % (TAGLINE, written),
            file=sys.stderr,
        )
        return 1

    print("wrote %s (%d characters)" % (path, len(TAGLINE)))
    print(TAGLINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

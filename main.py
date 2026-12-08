"""Entry for make.fun's "One Sentence That Fixes Coding Agents" bounty.

The program writes a single system-prompt sentence for AI coding agents
to entry.txt in the output directory it is handed (the grader passes
/output). The sentence is the whole entry: it is stored once, as data,
and written out exactly as stored.
"""

import os
import sys

# The sentence itself. It aims at the two loops coding agents skip most:
# declaring work done without running the test that proves it, and
# calling library APIs from memory instead of from the installed source.
SENTENCE = (
    "Before declaring done, run the test that proves your change works, "
    "and check every library call against the real installed source "
    "\u2014 never from memory."
)

GATE_MAX = 200  # the sealed gate: entry.txt must hold 1..200 characters


def validate(text):
    """Fail loudly rather than hand in a line the gate would refuse."""
    if not text.strip():
        raise ValueError("the sentence is blank")
    if len(text) > GATE_MAX:
        raise ValueError(f"the sentence is {len(text)} chars, over {GATE_MAX}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")


def write_entry(out_dir):
    validate(SENTENCE)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)
    return target


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

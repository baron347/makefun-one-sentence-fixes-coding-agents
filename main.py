#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Entry for make.fun bounty
"u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b".

Writes a single system-prompt sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: no network,
no randomness, no clock, no model calls.
"""

import os
import sys

SENTENCE = (
    "Before claiming any task is done, run the project's tests "
    "and quote the passing output; anything untested is "
    "unconfirmed, not complete."
)


def main() -> int:
    if not 1 <= len(SENTENCE) <= 200:
        print(f"sentence length {len(SENTENCE)} out of range 1-200",
              file=sys.stderr)
        return 1
    if "\n" in SENTENCE:
        print("sentence must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"wrote {path} ({len(SENTENCE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

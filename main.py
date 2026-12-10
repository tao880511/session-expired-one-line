#!/usr/bin/env python3
"""Session-expired one-liner entry for make.fun bounty
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

Writes exactly one line (at most 199 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR): the 'your session has expired, please log in
again' notice, rewritten to be as funny and as painful as possible.
Pure stdlib, no network, no randomness, no environment secrets:
the same bytes come out on every run.
"""

import os
import sys

LINE = (
    "Please log in again: your session expired three keystrokes before "
    "you finished, and while we watched you type every word of it, "
    "we remember none of it."
)


def main() -> int:
    text = LINE
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
    if not (1 <= len(text) <= 199) or not text.strip() or "\n" in text:
        print(f"line is {len(text)} chars, outside the 1-199 one-line gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text + "\n")
    # Read back what was written: a partial write or a stray newline
    # must fail loudly instead of shipping a broken entry.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        print(f"{path} does not hold exactly the entry line", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars, read back OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = (
    "I auto-scaled prod to zero \u2014 infinite savings, "
    "and users can't crash a server that doesn't exist."
)

MAX_CHARS = 140


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry line is {len(line)} chars, over the "
            f"{MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Read back and verify what was actually written: exact bytes, still
    # a single line, still within the 140-char cap.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: verification failed, entry.txt mismatch", file=sys.stderr)
        return 1
    reread = written.rstrip("\n")
    if "\n" in reread or not 1 <= len(reread) <= MAX_CHARS:
        print("error: verification failed, reread entry out of bounds",
              file=sys.stderr)
        return 1

    print(f"Wrote {len(line)}-char entry to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single-line excuse stored in entry.txt to
$MAKEFUN_OUTPUT_DIR/entry.txt, byte for byte.

Stdlib only. No network, no randomness: the same bytes every run.
"""

import os
import shutil
import sys

ENTRY_FILE = "entry.txt"
MAX_CHARS = 120


def read_and_check(path: str) -> bytes:
    """Read the stored line and enforce the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 120
    characters, not only white space, on a single line.
    """
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate needs 1-%d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return raw


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY_FILE)
    try:
        raw = read_and_check(src)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print("entry failed the gate: %s" % exc, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, ENTRY_FILE)
    shutil.copyfile(src, dest)
    with open(dest, "rb") as fh:
        copied = fh.read()
    if copied != raw:
        print("copied bytes differ from the stored entry", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (dest, len(raw.decode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

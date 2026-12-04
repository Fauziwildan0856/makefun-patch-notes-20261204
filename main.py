#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry writer (stdlib only).

Writes the single-line patch note to $MAKEFUN_OUTPUT_DIR/entry.txt,
then reads it back and verifies the kit's gate: UTF-8 text,
1 to 180 characters, not only whitespace, single line.
"""

import os
import sys

ENTRY = (
    "Fixed: rain now falls where farmers need it; "
    "known issue: it still falls hardest on freshly washed cars."
)

MAX_CHARS = 180


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Read back and verify against the kit's gate.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # strict: raises on invalid UTF-8

    if text != ENTRY:
        print("FAIL: read-back differs from entry", file=sys.stderr)
        return 1
    if text != text.strip():
        print("FAIL: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"FAIL: length {len(text)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("FAIL: entry is not a single line", file=sys.stderr)
        return 1

    print(f"OK: entry.txt written ({len(text)} chars, <= {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

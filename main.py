#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint (R3) — make.fun entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.

Final entry (85 characters, no trailing newline):

    Changed the Wi-Fi password to 'NoMoreGuests' — my mother-in-law guessed it first try.

Why this line: the password names its own ban ("NoMoreGuests"), and the
punchline shows that ban failing at its one job — the very guest it was
meant to keep out walks straight in on the first try. The joke turns on
the password and the act of guessing it, not on anything outside the
login. One idea, one punch, one breath, repeatable without any setup.
"""

import hashlib
import os
import sys

ENTRY = "Changed the Wi-Fi password to 'NoMoreGuests' — my mother-in-law guessed it first try."


def resolve_dir(env_name, *defaults):
    """Return the first usable directory: env var, then the defaults in order."""
    value = os.environ.get(env_name)
    if value:
        return value
    for candidate in defaults:
        if os.path.isdir(candidate):
            return candidate
    return defaults[0]


def main():
    input_dir = resolve_dir("MAKEFUN_INPUT_DIR", "/input", "input")
    output_dir = resolve_dir("MAKEFUN_OUTPUT_DIR", "/output", "output")
    # The entry is self-contained; the input directory is accepted for
    # harness compatibility but nothing is read from it.
    _ = input_dir

    text = ENTRY
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the entry is written exactly as judged.
    with open(out_path, "wb") as handle:
        handle.write(encoded)
    print(f"wrote {out_path} ({len(text)} chars, {len(encoded)} bytes, "
          f"sha256 {hashlib.sha256(encoded).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

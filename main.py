"""Friday 5 PM Hotfix — one-line commit message for a Friday 5 PM hotfix.

The Friday 5 PM deploy emailed every customer twice; this line stops the
second send. Monday can have the rest.
"""

import os
import sys

LINE = "hotfix: stop the Friday 5pm deploy emailing every customer twice; Monday can have the rest"


def validate(text):
    """Check the entry line: 1-100 chars, a single line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 100:
        raise ValueError(f"entry must be 1..100 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def main():
    """Validate the line, write it to entry.txt, and print its length."""
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Round-trip read-back: what landed on disk must be exactly the line.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("round-trip read-back mismatch")
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

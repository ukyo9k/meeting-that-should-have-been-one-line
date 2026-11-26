#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line.

Writes the single sentence that could have replaced an entire
pointless meeting to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt), then reads it back and verifies the round-trip
is byte-identical, with no trailing newline.

Stdlib only, no network.
"""

import os
import sys

# v2 — revised in-session. Sharper than v1: "the email thread nobody
# read" is the relatable office sin everyone recognises, "agenda item"
# is tighter office vocabulary than "thing left on the agenda", and
# "to find out" trims the tail. Same sting, cleaner landing.
ENTRY_TEXT = (
    "The decision is in the email thread nobody read, nobody in this "
    "room can change it, and the only agenda item left is pretending "
    "we needed an hour to find out."
)


def guard(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text:
        raise ValueError("entry text is empty")
    if not (1 <= len(text) <= 200):
        raise ValueError(
            f"entry text is {len(text)} characters, must be 1-200"
        )
    if text != text.strip():
        raise ValueError("entry text has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if "  " in text:
        raise ValueError("entry text contains double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry text contains control characters")
    if text[-1] not in ".!?":
        raise ValueError("entry text must end in '.', '!' or '?'")
    # Exactly one sentence: exactly one sentence-terminating mark,
    # and it is the final character.
    terminators = sum(1 for ch in text if ch in ".!?")
    if terminators != 1:
        raise ValueError(
            f"entry text has {terminators} sentence terminators, must be 1"
        )
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    guard(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    with open(out_path, "rb") as fh:
        round_tripped = fh.read()
    if round_tripped != data:
        raise SystemExit("round-trip mismatch: entry.txt is not byte-identical")
    if round_tripped.endswith(b"\n"):
        raise SystemExit("entry.txt has a trailing newline")
    print(f"Wrote {len(data)} bytes ({len(ENTRY_TEXT)} chars) to {out_path}")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

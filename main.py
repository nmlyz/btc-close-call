#!/usr/bin/env python3
"""Write one short Bitcoin price forecast to /output/entry.txt.

The forecast is a fixed text: a specific Bitcoin price in US dollars for
the close of Sunday 2026-12-06, with a sentence or two of reasoning. The
text is validated against the entry gate (UTF-8, 1-280 characters, not
only whitespace) before it is written, and the output file is left
world-readable (mode 0644).
"""

import hashlib
import os
import sys

ENTRY = (
    "$55,200. The $52,585 flush printed $116B of volume \u2014 four times "
    "a normal day \u2014 with the 14-day RSI at 27, the classic capitulation "
    "signature. A third of the $7,850 slide retraces to $55,200 by "
    "Sunday's close; a daily close under $50,000 breaks it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the round trip: what is on disk must be exactly what was
    # validated above, byte for byte, or the entry is not trustworthy.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    if on_disk != encoded:
        print("verification failed: file on disk differs from entry",
              file=sys.stderr)
        return 1
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(encoded).hexdigest():
        print("verification failed: sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, "
          f"sha256={hashlib.sha256(encoded).hexdigest()} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

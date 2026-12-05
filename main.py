#!/usr/bin/env python3
"""Write one researched Bitcoin price call to entry.txt in the output directory.

The call was chosen when this file was written (5 Dec 2026, ~08:20 WIB),
researched from live market data that morning. Running the program only
copies that fixed call into the output file, so the output is identical
on every run. The program is deterministic: it uses no clock, no
randomness, no network, and no input file, and it needs only the
Python standard library.
"""

import os
from pathlib import Path

# The call is bearish: Bitcoin heads down to $40,000 by Monday 7 Dec 2026,
# the first US session after the crash. The $42,000 low is read as a
# liquidation flush — roughly $4 billion liquidated in 24 hours — rather
# than a bottom. The trigger was the NSA/CISA warning about the move to
# post-quantum cryptography, which pushed BTC below its realized price of
# about $52,500. The next concentration of holder cost sits near $40,000,
# a level analysts had already named ($39,400-$40,000) once $42,000 broke.
ENTRY = (
    "Bitcoin retests $40,000 by Monday: "
    "the $42,000 low was a liquidation flush, "
    "and the quantum scare that broke $52,500 "
    "realized price has no answer yet."
)


def output_directory() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


# Determinism is the point here: the same fixed sentence lands in the file, run after run.
def main() -> None:
    """Write ENTRY to entry.txt in the output directory, with no newline."""
    target = output_directory()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

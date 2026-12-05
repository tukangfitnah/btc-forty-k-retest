#!/usr/bin/env python3
"""Rapid BTC Call Sprint — entry generator.

Writes one fixed, researched price call to entry.txt in the output
directory. The call was chosen when this file was written (5 Dec 2026,
~08:20 WIB, researched from live market data that morning); the run
only copies it out, so the output is identical on every run.

Deterministic by design: no clock, no randomness, no network, no input
files, standard library only.
"""

import os
from pathlib import Path

# One sentence, 150 characters (limit 160), ASCII only.
# Direction: down. Level: $40,000. Timeframe: by Monday (7 Dec 2026,
# the first US session after the crash). Signal: the $42,000 low was a
# liquidation flush (~$4B liquidated in 24h), and the trigger — the
# NSA/CISA post-quantum cryptography warning — broke BTC below its
# ~$52,500 realized price with no fix yet. The next holder-cost
# concentration sits near $40,000, the level analysts were already
# naming ($39,400-$40,000) once $42,000 gave way.
ENTRY = (
    "Bitcoin retests $40,000 by Monday: the $42,000 low was a "
    "liquidation flush, and the quantum scare that broke $52,500 "
    "realized price has no answer yet."
)


def output_directory() -> Path:
    """Resolve the output directory from the environment."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    # Write exactly the sentence, with no trailing newline.
    target_file.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

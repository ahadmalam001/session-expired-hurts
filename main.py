#!/usr/bin/env python3
"""Your session has expired: the version that hurts.

The usual message pretends nothing was lost. This one admits
the truth every user learns the hard way: the form kept
accepting your typing long after it stopped listening.
"""

import os
from pathlib import Path

# One line, under the 199-character cap, no softening.
EXPIRED_LINE = (
    "Your session expired 14 minutes ago. Everything you typed "
    "since then was a diary. Please log in again."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR
    overrides it for local runs that cannot write to /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # No countdown warning, no autosave. Just the message,
    # arriving exactly as late as the real one does.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write it once, plainly. Unlike the session, this file
    # does not silently expire halfway through.
    target.write_text(EXPIRED_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

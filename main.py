#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation letter.

The letter treats the cat as a long-suffering employee. Its bowl
stood empty for eleven whole minutes, the red dot it has chased
for years remains at large, and management has clearly failed on
both counts. The final twist is that the neighbors have already
been informed, so the resignation is not a negotiation opener;
the decision is final and the paperwork is done.

Running this program writes that single line to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR, or to /output/entry.txt
when the variable is not set. The directory is created if it
does not exist. Output is deterministic: no randomness, no
clock, and no network are involved, and nothing is ever written
back into the repository that holds this file.
"""

import os
from pathlib import Path

# The resignation itself: 127 characters, inside the 200 cap.
ENTRY = (
    "I hereby resign: my bowl was empty for eleven minutes, "
    "the red dot remains at large, and I have already "
    "informed the neighbors."
)


def entry_path() -> Path:
    """Return the full path of the entry file to write."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(override) if override else Path("/output")
    return folder / "entry.txt"


def main() -> None:
    """Write the resignation line as UTF-8 with a final newline."""
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Byte-explicit write: identical file on every run and OS.
    path.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

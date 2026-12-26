"""Write the houseplant's one-sentence excuse to the output file.

The joke needs three things in one breath: the owner was away, the
neglect was specific rather than generic thirst, and the last clause
turns the plant into the victim of a small, absurd procedure.
"""

import os
from pathlib import Path

# Revised line: the wine-bottle draft only implied the holiday and the
# thirst. Naming both, plus the grow light left burning eighteen hours
# a day, makes the neglect concrete and lets the final word reframe
# sunlight as an interrogation lamp.
LINE = (
    "While you were on holiday, my grow light stayed on eighteen "
    "hours a day, so I died of thirst, thoroughly interrogated."
)


def output_path() -> Path:
    """Return where the harness expects the entry text."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # One sentence, no trailing extras: the gate allows 1-200 characters.
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

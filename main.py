"""Write the wallet's one honest line to entry.txt.

The whole entry is a single sentence in the wallet's own voice: payday
lasted until rent, three pay-in-4 instalments and one small iced coffee
that triggered an overdraft fee had emptied it.
"""

import os
from pathlib import Path

LINE = (
    "Stop calling it payday: rent took $750, three pay-in-4 apps took "
    "their turns, and a $3.19 iced coffee triggered a $35 overdraft "
    "fee \u2014 I'm just a receipt holder now."
)


def output_dir() -> Path:
    """Return where entry.txt belongs.

    The grader points MAKEFUN_OUTPUT_DIR at a writable output folder
    while the repository itself stays read-only, so honour that first
    and fall back to the folder holding this script for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    """Validate the line against the brief, then write it out."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

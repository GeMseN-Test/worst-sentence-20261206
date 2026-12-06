"""The Worst Sentence in a Code Review — one line entry.

Writes a single line (max 280 characters) to entry.txt in the output
directory: the worst sentence someone could hear in a code review,
said as the line itself with no setup or explanation.
"""

import os
from pathlib import Path

ENTRY = (
    "This 150-line date helper is impressive, mostly because "
    "utils/formatDate.ts already does it in nine lines — including "
    "February 29, which yours just broke."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

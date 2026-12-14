"""Emit the honest-excuse entry line for the make.fun harness."""

import os
from pathlib import Path

EXCUSE = (
    "I finished 80% on Thursday, then hid from the last 20% because it "
    "might expose the first 80%; full draft by noon tomorrow, flaws included."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 280
    destination().write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

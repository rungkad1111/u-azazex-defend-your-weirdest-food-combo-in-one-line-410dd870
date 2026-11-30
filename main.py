"""Defend Your Weirdest Food Combo in One Line — entry program.

Writes exactly one line of text to /output/entry.txt (or
MAKEFUN_OUTPUT_DIR/entry.txt outside the grader's container).

The gate takes UTF-8 text of 1 to 199 characters that is not only
white space, and the judge reads exactly the bytes written, so the
line below carries no trailing line end.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "Soy sauce on vanilla ice cream: salt is caramel's older brother, "
    "and the umami makes the vanilla taste more like itself."
)


def main() -> None:
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

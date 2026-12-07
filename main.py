#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one original doomsday prediction line to /output/entry.txt.
The line names a specific end-of-the-world day and a short funny reason,
with the day and the joke as one idea: April Fools' Day, when the universe
finally admits the whole thing was a prank.
"""

import os
from pathlib import Path

LINE = (
    "The world ends on April 1, 2029, when the universe admits the whole "
    "thing was an April Fools' prank and switches the simulation off."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Gate: 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

"""Write the umbrella's one-line excuse to the entry output file."""

import os
from pathlib import Path

LINE = (
    "You lost coat-check ticket 47, claimed a mop for the rain, and left "
    "me dripping in the stand, so I stayed till last call and went home "
    "with the bartender."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

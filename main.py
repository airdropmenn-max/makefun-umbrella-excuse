"""Write the umbrella's one-line excuse to the entry output file."""

import os
from pathlib import Path

LINE = (
    "At 6:44 I folded my canopy and resigned: "
    "the rain soaked your socks without opening once."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

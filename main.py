"""Write one short pantry-rescue recipe card for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = """Cold rice, one egg
1½ cups cold rice, 1 egg, 1 tbsp oil, 1 tsp soy, ½ tsp salt
Oil to smoking. Egg in, break it up 20 sec, rice in, press flat, leave 1 min. Soy down the edge of the pan, toss.
Tip: the brown bits only happen where you stopped stirring."""


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

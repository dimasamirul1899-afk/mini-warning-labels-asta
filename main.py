"""Write the competition entry without network access or variable content."""

import os
from pathlib import Path

ENTRY = "WARNING: Unplug before retrieving toast with a fork; I would prefer to identify you by username rather than dental records."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

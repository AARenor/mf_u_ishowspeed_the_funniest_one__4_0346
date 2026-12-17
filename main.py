"""Write one short make.fun entry line to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "I've decided to become a puddle. It's quieter down here and no one asks me to open."


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    if "OUTPUT_DIR" in os.environ:
        return Path(os.environ["OUTPUT_DIR"])
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()

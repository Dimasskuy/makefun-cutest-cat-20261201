"""Cutest Cat Picture Showdown — entry program.

Copies the bundled AI-generated cat artwork (cat.png, shipped in this
repository next to this file) to /output/entry.png, the single image the
judge compares. Pure standard library, no network, no secrets.
"""

import os
import shutil
from pathlib import Path

ARTWORK_NAME = "cat.png"
OUTPUT_PATH = Path("/output/entry.png")


def find_artwork() -> Path:
    """Locate cat.png next to this file, falling back to the CWD."""
    here = Path(__file__).resolve().parent / ARTWORK_NAME
    if here.is_file():
        return here
    cwd = Path.cwd() / ARTWORK_NAME
    if cwd.is_file():
        return cwd
    raise FileNotFoundError(
        f"{ARTWORK_NAME} not found next to main.py ({here}) or in CWD ({cwd})"
    )


def main() -> None:
    artwork = find_artwork()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(artwork, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({size} bytes) from {artwork}")


if __name__ == "__main__":
    main()

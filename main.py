"""Cutest Cat Picture Showdown — entry program.

Copies the bundled AI-generated cat artwork (cat.png, shipped in this
repository next to this file) to /output/entry.png, the single image the
judge compares. Pure standard library, no network, no secrets.

After copying, the output is verified against the competition gate before
the program reports success: it must be a whole PNG or JPEG, at most
1,048,576 bytes, and at most 1024x1024 pixels. A bad copy fails loudly
instead of silently entering an invalid image.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

ARTWORK_NAME = "cat.png"
OUTPUT_PATH = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"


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


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height from a PNG IHDR chunk (bytes 16-24)."""
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def verify_output(path: Path) -> str:
    """Check the written file against the gate; return its format."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"output is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] == PNG_SIGNATURE:
        width, height = png_dimensions(data)
        if width > MAX_DIMENSION or height > MAX_DIMENSION:
            raise ValueError(f"PNG is {width}x{height}, over the 1024x1024 gate")
        return f"PNG {width}x{height}"
    if data[:3] == JPEG_SIGNATURE:
        return "JPEG"
    raise ValueError("output is neither a whole PNG nor a whole JPEG")


def main() -> None:
    artwork = find_artwork()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(artwork, OUTPUT_PATH)
    kind = verify_output(OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    print(f"wrote {OUTPUT_PATH} ({kind}, {size} bytes) from {artwork}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)

#!/usr/bin/env python3
"""news-image-20261203: place the day's news image where the runner expects it.

The competition runner sets MAKEFUN_OUTPUT_DIR. This program copies the
entry.png bundled in this repository into that directory, byte for byte,
and prints the destination path when it succeeds.
"""

import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def bundled_image() -> Path:
    candidate = Path(__file__).resolve().parent / IMAGE_NAME
    if not candidate.is_file():
        print(f"bundled image is missing: {candidate}", file=sys.stderr)
        raise SystemExit(1)
    return candidate


def output_directory() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not raw:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        raise SystemExit(1)
    target = Path(raw)
    target.mkdir(parents=True, exist_ok=True)
    return target


def main() -> int:
    image = bundled_image()
    dest = output_directory() / IMAGE_NAME
    dest.write_bytes(image.read_bytes())
    if dest.stat().st_size != image.stat().st_size:
        print(f"copy size mismatch: {dest}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

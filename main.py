#!/usr/bin/env python3
"""Copy entry.png to the output directory for the make.fun news-image entry.

The program takes no input and uses no network. It reads entry.png from the
repository root and writes it unchanged to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output when the variable is unset).
"""

import hashlib
import os
import shutil
import sys

ENTRY = "entry.png"


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    root = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(root, ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, ENTRY)
    shutil.copyfile(src, dst)
    if sha256_of(src) != sha256_of(dst):
        print(f"error: output {dst} does not match {src}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 matches input)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Caught Red-Handed: The Guilty Cat — entry program.

Writes the bundled picture (an orange tabby caught with one paw still on
the coffee mug it just knocked over, the other paw pointing at an
innocent dachshund it is framing, captioned "He did it.")
to /output/entry.png. Standard library only, so it runs in a bare
Python 3.13 image with no third-party packages.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_SIGNATURE):
        print("bundled entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("bundled entry.png exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    # IHDR width/height sit at bytes 16..24 of a PNG.
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        print(f"bundled entry.png is {width}x{height}, over 1024x1024",
              file=sys.stderr)
        return 1
    if width != height:
        print(f"bundled entry.png is {width}x{height}, not square",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

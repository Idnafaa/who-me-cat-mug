#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Who, Me? — one picture of a cat that did not knock over that mug.

picture.png ships beside this script (1024x1024): a calico cat with
both paws raised in a shrug, huge innocent eyes, sitting beside a
toppled mug, a coffee splash and a trail of coffee pawprints that
leads straight to the cat. Running this delivers it as entry.png.
"""

import os
import shutil
import sys

GATE_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Confirm the artwork is a 1024x1024 PNG before delivering it."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    if head[:8] != PNG_MAGIC:
        raise ValueError("picture.png is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"picture is {width}x{height}, gate wants 1024x1024")


def locate():
    near = os.path.join(os.path.dirname(os.path.abspath(__file__)), "picture.png")
    if os.path.isfile(near):
        return near
    here = os.path.join(os.getcwd(), "picture.png")
    if os.path.isfile(here):
        return here
    raise FileNotFoundError("picture.png missing beside main.py")


def main():
    source = locate()
    check_png(source)
    size = os.path.getsize(source)
    if size > GATE_BYTES:
        raise ValueError(f"picture {size} bytes exceeds the 1 MiB gate")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "entry.png")
    shutil.copyfile(source, dest)
    print(f"who, me? wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

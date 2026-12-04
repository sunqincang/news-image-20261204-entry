#!/usr/bin/env python3
"""news-image-20261204 entry: copy the shipped front page to /output/entry.png.

The image sums up Friday 4 December 2026's world news: the Gulf escalation
as lead story, plus Russia, Indonesia, India, the OECD growth forecast, and
briefs on El Nino and the Nvidia Senate hearing. It was drawn in this
session with PIL and shipped as entry.png; this program only copies it, so
its two runs write identical bytes. Standard library only, no network.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
OUT = OUT_DIR / "entry.png"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    size = OUT.stat().st_size
    if size > 1048576:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    # Gate limits: at most 1024 by 1024 pixels; read the size from the IHDR.
    with open(OUT, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"entry.png is {width}x{height}, over the 1024 cap", file=sys.stderr)
        return 1
    print(f"wrote {OUT} ({size} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

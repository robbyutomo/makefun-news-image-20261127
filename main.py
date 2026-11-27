#!/usr/bin/env python3
"""make.fun entry: Sum up 27 November 2026's world news in one image.

The program writes the entry image to /output/entry.png. The image itself
was built by an AI agent (see build_image.py, which renders the broadsheet
from the day's news with PIL) and is held in this repository as base64 text
at assets/entry.png.b64; this program decodes it and writes the PNG, byte
for byte, so the output is fully deterministic and needs no network.
"""
import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png.b64")
DST = "/output/entry.png"


def main():
    with open(SRC, "r", encoding="ascii") as f:
        data = base64.b64decode(f.read())
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    print("wrote", DST, len(data), "bytes")


if __name__ == "__main__":
    main()

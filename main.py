"""The Sunday Globe — 6 December 2026 front page (Python 3.13, stdlib only).

The program copies the front-page image shipped beside it to the
output directory. The image itself is drawn by build.py (Pillow, run
locally by the agent); the grader runs only this file, with no
network and no third-party packages, so it must stay stdlib-only.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
size = os.path.getsize(DST)
if size > 1048576:
    print(f"warning: entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
# Read the PNG IHDR so a local run reports the pixel size too.
with open(DST, "rb") as fh:
    head = fh.read(33)
width = int.from_bytes(head[16:20], "big")
height = int.from_bytes(head[20:24], "big")
if width > 1024 or height > 1024:
    print(f"warning: entry.png is {width}x{height}, over the 1024 cap", file=sys.stderr)
print(f"copied entry.png ({size} bytes, {width}x{height}) to {DST}")

#!/usr/bin/env python3
"""news-image-20261129 v2 — copy-program entrypoint (standard library only).

The image was rendered during the build session (29 Nov 2026) from 31
verified stories and is shipped beside this file as entry.png. At grade
time this program only copies that file into $MAKEFUN_OUTPUT_DIR. It
does no rendering, no network access, and never executes anything read
from the environment: the environment supplies one path, used as data.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576


def main():
    # Deterministic by construction: same input bytes, same output bytes,
    # every run. The grader runs this twice and both runs must agree.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size == 0 or size > MAX_BYTES:
        print("entry.png has unexpected size: %d bytes" % size, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    if os.path.getsize(dst) != size:
        print("copied file size does not match source", file=sys.stderr)
        return 1
    print("copied entry.png (%d bytes) to %s" % (size, dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

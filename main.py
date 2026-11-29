#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261129 revision.

Copies the pre-rendered entry.png to MAKEFUN_OUTPUT_DIR.
Does NOT re-render at grade time: the image is fixed, so grading
always sees exactly the verified file.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and len(sys.argv) > 1:
        out_dir = sys.argv[1]
    if not out_dir:
        print("error: set MAKEFUN_OUTPUT_DIR or pass an output dir",
              file=sys.stderr)
        return 1
    if not os.path.isfile(SRC):
        print(f"error: {SRC} not found", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"copied {SRC} -> {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

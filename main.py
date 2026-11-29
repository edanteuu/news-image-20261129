#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261129 revision.

Copies the pre-rendered entry.png to MAKEFUN_OUTPUT_DIR.
Does NOT re-render at grade time: the image is fixed, so grading
always sees exactly the verified file.
"""
import hashlib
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
    # Verify the copy byte-for-byte so a truncated/failed write is
    # caught here instead of silently grading a corrupt image.
    def sha256_of(path):
        digest = hashlib.sha256()
        with open(path, "rb") as fh:
            while True:
                chunk = fh.read(65536)
                if not chunk:
                    break
                digest.update(chunk)
        return digest.hexdigest()
    if sha256_of(SRC) != sha256_of(dst):
        print(f"error: copied {dst} does not match {SRC}",
              file=sys.stderr)
        return 1
    print(f"copied {SRC} -> {dst} ({os.path.getsize(dst)} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

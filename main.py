#!/usr/bin/env python3
"""Deliver the finished broadsheet to the grading directory.

The picture for Sunday 29 November 2026 was drawn ahead of time by the
build script and saved beside this file as entry.png. This program does
not draw anything and needs no third-party packages: it only moves that
finished picture into the folder the grader reads, named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output when
the variable is absent.

The move goes through a staging name in the same folder, then a rename,
so a failed run never leaves a half-written entry.png behind. Running
the program twice leaves exactly the same bytes in place.
"""

from pathlib import Path
from shutil import copyfile
import os


def deliver() -> int:
    here = Path(__file__).resolve().parent
    picture = here / "entry.png"
    if not picture.is_file():
        print("entry.png is missing next to this script")
        return 1
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    staging = target.with_suffix(".png.tmp")
    # A staging file left behind by an interrupted copy is cleared here,
    # so a half-written picture can never be mistaken for the finished one.
    if staging.exists():
        staging.unlink()
    copyfile(picture, staging)
    staging.replace(target)
    print(f"placed {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())

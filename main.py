"""Proud of the Lopsided Loaf — one-image entry.

A tiny flour-dusted kitchen robot hugs its hilariously lopsided
sourdough loaf: one side puffed golden, the other shriveled.
The picture ships beside this file as loaf-hug.jpg (1024x1024
JPEG, under 1 MiB); this program copies it to entry.png in the
output directory the harness provides.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "loaf-hug.jpg"
    if not source.is_file():
        raise SystemExit(f"missing picture beside main.py: {source.name}")
    size = source.stat().st_size
    if size > 1_048_576:  # the gate's 1 MiB cap
        raise SystemExit(f"picture is {size} bytes, over the 1 MiB cap")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

"""Never Touched It.

A clean, single-scene entry: one very innocent cat, sitting a careful
distance from one tipped mug and its coffee spill. The image ships
pre-rendered as entry.png next to this file; this stdlib-only entrypoint
copies it into the grader output directory.
"""
import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # gate: entry image must stay at or under 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        sys.exit(f"bundled entry image missing: {src}")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the {MAX_BYTES}-byte gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()

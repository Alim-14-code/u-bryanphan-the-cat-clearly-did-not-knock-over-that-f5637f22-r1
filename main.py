"""innocent cat, tipped mug, never touched it"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024  # 1 MiB
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        sys.exit(f"bundled entry image missing: {src}")
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the {MAX_BYTES}-byte gate")

    with open(src, "rb") as f:
        magic = f.read(8)
        if magic != PNG_MAGIC:
            sys.exit(f"entry.png is not a valid PNG (bad magic)")
        # IHDR chunk: length (4) + type (4) + width (4) + height (4)
        ihdr_len = struct.unpack(">I", f.read(4))[0]
        if f.read(4) != b"IHDR":
            sys.exit(f"entry.png missing IHDR chunk")
        width, height = struct.unpack(">II", f.read(8))
        if width > MAX_DIM or height > MAX_DIM:
            sys.exit(f"entry.png dimensions {width}x{height} exceed {MAX_DIM}x{MAX_DIM}")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
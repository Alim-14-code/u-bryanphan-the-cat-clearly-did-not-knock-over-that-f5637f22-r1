#!/usr/bin/env python3
"""
make.fun entry: Never Touched It - cat copy script
Copies entry.png to output directory with validation.
"""

import os
import sys
import shutil
import struct

def validate_png(path):
    """Validate PNG file: signature, size, and dimensions."""
    # Check file exists
    if not os.path.isfile(path):
        print(f"ERROR: Source file not found: {path}", file=sys.stderr)
        return None

    # Check file size
    size = os.path.getsize(path)
    if size > 1048576:
        print(f"ERROR: File size {size:,} bytes exceeds 1MB (1,048,576 bytes) limit", file=sys.stderr)
        return None

    # Validate PNG signature
    with open(path, 'rb') as f:
        signature = f.read(8)
        if signature != b'\x89PNG\r\n\x1a\n':
            print(f"ERROR: Invalid PNG signature (file may be corrupted)", file=sys.stderr)
            return None

        # Read IHDR chunk to get dimensions
        chunk_len = struct.unpack('>I', f.read(4))[0]
        chunk_type = f.read(4)
        if chunk_type != b'IHDR':
            print(f"ERROR: Missing IHDR chunk (file may be corrupted)", file=sys.stderr)
            return None

        width, height = struct.unpack('>II', f.read(8))
        if width > 1024 or height > 1024:
            print(f"ERROR: Dimensions {width}x{height} exceed maximum 1024x1024", file=sys.stderr)
            return None

    print(f"Validated PNG: {width}x{height} pixels, {size:,} bytes")
    return (width, height)

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_png = os.path.join(script_dir, 'entry.png')

    result = validate_png(entry_png)
    if result is None:
        sys.exit(1)
    
    width, height = result

    # Determine output directory
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR')
    if not output_dir:
        output_dir = os.path.join(script_dir, 'output')

    os.makedirs(output_dir, exist_ok=True)

    dest_path = os.path.join(output_dir, 'entry.png')
    shutil.copy2(entry_png, dest_path)

    final_size = os.path.getsize(dest_path)
    print(f"SUCCESS: Output saved to {dest_path}")
    print(f"  Size: {final_size:,} bytes")
    print(f"  Dimensions: {width}x{height} pixels")

if __name__ == '__main__':
    main()

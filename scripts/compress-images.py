#!/usr/bin/env python3
"""Resize/compress JPEGs in pictures/ for web (max 1600px, quality 82)."""
from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Install Pillow: python3 -m pip install Pillow", file=sys.stderr)
    raise SystemExit(1)

PICTURES = Path(__file__).resolve().parent.parent / "pictures"
MAX_SIDE = 1600
QUALITY = 82


def compress(path: Path) -> tuple[int, int]:
    before = path.stat().st_size
    with Image.open(path) as im:
        im = im.convert("RGB")
        w, h = im.size
        if max(w, h) > MAX_SIDE:
            im.thumbnail((MAX_SIDE, MAX_SIDE), Image.Resampling.LANCZOS)
        im.save(path, "JPEG", optimize=True, quality=QUALITY, progressive=True)
    after = path.stat().st_size
    return before, after


def main() -> int:
  total_b = total_a = 0
  files = sorted(PICTURES.glob("*.jpeg"))
  for f in files:
    b, a = compress(f)
    total_b += b
    total_a += a
    print(f"{f.name}: {b // 1024} KB -> {a // 1024} KB")
  print(f"Total: {total_b // (1024*1024)} MB -> {total_a // (1024*1024)} MB ({len(files)} files)")
  return 0


if __name__ == "__main__":
    raise SystemExit(main())
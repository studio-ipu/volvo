#!/usr/bin/env python3
"""Sync pictures/ folder with js/gallery-config.js."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "js" / "gallery-config.js"
PICTURES = ROOT / "pictures"


def parse_config() -> list[str]:
    text = CONFIG.read_text(encoding="utf-8")
    return re.findall(r'"((?:IMG_\d+|[^"]+)\.jpe?g)"', text, flags=re.I)


def main() -> int:
    parser = argparse.ArgumentParser(description="Remove pictures not listed in gallery-config.js")
    parser.add_argument("--delete", action="store_true", help="Actually delete files")
    args = parser.parse_args()

    if not CONFIG.is_file():
        print(f"Missing {CONFIG}", file=sys.stderr)
        return 1

    keep = set(parse_config())
    extras = sorted(p for p in PICTURES.glob("*.jpeg") if p.name not in keep)

    if not extras:
        print("No extra files — pictures/ matches gallery-config.js")
        return 0

    print(f"Files not in gallery ({len(extras)}):")
    for p in extras:
        print(f"  {p.name}")

    if not args.delete:
        print("\nDry run only. Add --delete to remove these files.")
        return 0

    for p in extras:
        p.unlink()
        print(f"Deleted {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
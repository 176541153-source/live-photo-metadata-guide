#!/usr/bin/env python3
"""Inspect a JPG + MOV pair for Apple Live Photo ContentIdentifier UUID markers."""
import re
import sys
from pathlib import Path

UUID_RE = re.compile(rb"[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}")

def extract_uuids(path: Path) -> set[str]:
    data = path.read_bytes()
    return {m.decode("ascii").upper() for m in UUID_RE.findall(data)}

def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python3 check_live_photo_pair.py <photo.jpg> <clip.mov>")
        return 2
    jpg, mov = Path(sys.argv[1]), Path(sys.argv[2])
    if not jpg.is_file() or not mov.is_file():
        print("Error: both JPG and MOV files must exist.")
        return 1
    jpg_ids = extract_uuids(jpg)
    mov_ids = extract_uuids(mov)
    shared = sorted(jpg_ids & mov_ids)
    has_qt_key = b"com.apple.quicktime.content.identifier" in mov.read_bytes()
    print(f"JPG UUIDs found: {sorted(jpg_ids) or 'none'}")
    print(f"MOV UUIDs found: {sorted(mov_ids) or 'none'}")
    print(f"QuickTime content.identifier atom present: {has_qt_key}")
    if shared and has_qt_key:
        print(f"MATCH: Shared Live Photo ContentIdentifier -> {shared[0]}")
        return 0
    print("NO MATCH: Files may import as separate photo and video.")
    return 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Generate a CC0 4-frame 32x32 (128x32) pixel-art demo sprite sheet PNG.

Uses only the Python 3 standard library (struct + zlib).
Outputs `godot4/assets/hero_32x32.png` and `phaser3/assets/hero_32x32.png`.
"""

from __future__ import annotations

import struct
import zlib
from pathlib import Path

W, H = 128, 32
OUTLINE = (24, 20, 37, 255)
CAPE = (180, 42, 68, 255)
ARMOR = (68, 120, 196, 255)
ARMOR_HI = (122, 174, 238, 255)
SKIN = (244, 204, 161, 255)
BOOT = (74, 52, 44, 255)
BLADE = (230, 244, 255, 255)
SLASH = (255, 224, 102, 220)
SHADOW = (24, 20, 37, 90)


def build_rgba_sheet() -> bytearray:
    buf = bytearray(W * H * 4)

    def set_px(x: int, y: int, rgba: tuple[int, int, int, int]) -> None:
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 4
            buf[i : i + 4] = bytes(rgba)

    def fill_rect(ox: int, x0: int, y0: int, w: int, h: int, rgba: tuple[int, int, int, int]) -> None:
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                set_px(ox + x, y, rgba)

    for frame in range(4):
        ox = frame * 32
        bob = 1 if frame in (1, 2) else 0
        # Consistent foot baseline at y=29 across all frames
        fill_rect(ox, 10, 29, 12, 2, SHADOW)
        if frame == 0:
            fill_rect(ox, 12, 23, 3, 6, BOOT)
            fill_rect(ox, 17, 23, 3, 6, BOOT)
        elif frame == 1:
            fill_rect(ox, 10, 23, 3, 6, BOOT)
            fill_rect(ox, 18, 22, 3, 6, BOOT)
        elif frame == 2:
            fill_rect(ox, 18, 23, 3, 6, BOOT)
            fill_rect(ox, 11, 22, 3, 6, BOOT)
        else:
            fill_rect(ox, 11, 23, 3, 6, BOOT)
            fill_rect(ox, 19, 23, 3, 6, BOOT)

        fill_rect(ox, 9, 14 + bob, 4, 9, CAPE)
        fill_rect(ox, 12, 13 + bob, 8, 10, ARMOR)
        fill_rect(ox, 13, 14 + bob, 3, 4, ARMOR_HI)
        fill_rect(ox, 11, 6 + bob, 10, 7, OUTLINE)
        fill_rect(ox, 12, 7 + bob, 8, 5, SKIN)
        fill_rect(ox, 11, 5 + bob, 10, 3, ARMOR)
        fill_rect(ox, 13, 5 + bob, 4, 1, ARMOR_HI)
        set_px(ox + 15, 9 + bob, OUTLINE)
        set_px(ox + 18, 9 + bob, OUTLINE)

        if frame < 3:
            fill_rect(ox, 20, 15 + bob, 2, 5, OUTLINE)
            fill_rect(ox, 21, 10 + bob, 2, 6, BLADE)
        else:
            fill_rect(ox, 20, 15, 8, 2, BLADE)
            fill_rect(ox, 26, 10, 3, 12, SLASH)
            fill_rect(ox, 24, 8, 3, 3, SLASH)
            fill_rect(ox, 24, 21, 3, 3, SLASH)

    return buf


def encode_png(rgba: bytearray, width: int, height: int) -> bytes:
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        start = y * width * 4
        raw.extend(rgba[start : start + width * 4])

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    png_bytes = encode_png(build_rgba_sheet(), W, H)
    targets = [
        root / "godot4" / "assets" / "hero_32x32.png",
        root / "phaser3" / "assets" / "hero_32x32.png",
    ]
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(png_bytes)
        print(f"Wrote {target} ({W}x{H}, {len(png_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

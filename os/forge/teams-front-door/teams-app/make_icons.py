"""Write the two placeholder Teams icons with stdlib zlib/struct only.

color.png   192x192 RGBA, full colour (dark tile, cyan ring, violet core)
outline.png  32x32  RGBA, white on transparent (Teams requires exactly that)

Placeholders: swap in real art any time, same sizes, same names.
"""
from __future__ import annotations

import math
import struct
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def png(width: int, height: int, pixel) -> bytes:
    rows = bytearray()
    for y in range(height):
        rows.append(0)  # filter: none
        for x in range(width):
            rows.extend(pixel(x, y))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)  # 8-bit RGBA
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))


def color_px(x: int, y: int):
    c = 95.5
    r = math.hypot(x - c, y - c)
    if 58 <= r <= 70:
        return (0x22, 0xD3, 0xEE, 255)   # cyan ring
    if r <= 26:
        return (0x8B, 0x5C, 0xF6, 255)   # violet core
    return (0x0B, 0x0F, 0x14, 255)       # near-black tile


def outline_px(x: int, y: int):
    c = 15.5
    r = math.hypot(x - c, y - c)
    if 10 <= r <= 13 or r <= 4:
        return (255, 255, 255, 255)
    return (0, 0, 0, 0)


def main() -> None:
    (HERE / "color.png").write_bytes(png(192, 192, color_px))
    (HERE / "outline.png").write_bytes(png(32, 32, outline_px))
    print("wrote color.png (192x192) and outline.png (32x32)")


if __name__ == "__main__":
    main()

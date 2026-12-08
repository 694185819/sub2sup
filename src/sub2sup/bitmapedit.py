"""Bitmap editing helpers for PGS/text subtitle segments.

A segment is represented as palette rows plus an absolute video position.
Editing is intentionally RGBA based: the user crops or erases a rectangular
region on the image, then the result is quantized back to a compact palette.
This keeps editing independent of the source container (VobSub, text or PGS).
"""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image

from . import textsub


@dataclass
class BitmapEdit:
    """An edited segment ready for preview/export."""

    start: int
    end: int
    x: int
    y: int
    rows: list[bytearray]
    colors: list[tuple[int, int, int, int]]
    original_x: int = 0
    original_y: int = 0

    @property
    def width(self) -> int:
        return len(self.rows[0]) if self.rows else 0

    @property
    def height(self) -> int:
        return len(self.rows)


def subtitle_image(sub) -> Image.Image:
    """Convert a VobSub-like Subtitle (rows + palette) to straight RGBA."""
    w, h = sub.width, sub.height
    if w <= 0 or h <= 0:
        return Image.new('RGBA', (1, 1), (0, 0, 0, 0))
    colors = sub.colors
    raw = bytearray(w * h * 4)
    i = 0
    for row in sub.rows:
        for v in row[:w]:
            if v < len(colors):
                r, g, b, a = colors[v]
            else:
                r = g = b = a = 0
            raw[i:i + 4] = bytes((r, g, b, a))
            i += 4
    return Image.frombytes('RGBA', (w, h), bytes(raw))


def normalize_rect(rect: tuple[float, float, float, float],
                   width: int, height: int) -> tuple[int, int, int, int] | None:
    """Clamp a rectangle to the image and return integer (left, top, right, bottom)."""
    x1, y1, x2, y2 = rect
    left = max(0, min(width, int(round(min(x1, x2)))))
    top = max(0, min(height, int(round(min(y1, y2)))))
    right = max(0, min(width, int(round(max(x1, x2)))))
    bottom = max(0, min(height, int(round(max(y1, y2)))))
    if right <= left or bottom <= top:
        return None
    return left, top, right, bottom


def crop_image(img: Image.Image, rect: tuple[float, float, float, float]):
    """Crop to a clamped rectangle; returns (image, left, top)."""
    box = normalize_rect(rect, *img.size)
    if box is None:
        raise ValueError('empty selection')
    left, top, _right, _bottom = box
    return img.crop(box), left, top


def erase_image(img: Image.Image, rect: tuple[float, float, float, float]) -> Image.Image:
    """Make a clamped rectangle fully transparent."""
    box = normalize_rect(rect, *img.size)
    if box is None:
        raise ValueError('empty selection')
    out = img.copy()
    out.paste((0, 0, 0, 0), box)
    return out


def trim_image(img: Image.Image) -> tuple[Image.Image, int, int]:
    """Trim fully transparent borders; returns (image, left, top)."""
    bbox = img.getchannel('A').getbbox()
    if bbox is None:
        return Image.new('RGBA', (1, 1), (0, 0, 0, 0)), 0, 0
    if bbox == (0, 0, img.width, img.height):
        return img, 0, 0
    return img.crop(bbox), bbox[0], bbox[1]


def compact_palette(rows: list[bytearray],
                    colors: list[tuple[int, int, int, int]]):
    """Drop duplicate / fully transparent palette slots and remap rows."""
    mapping = [0] * 256
    out = [(0, 0, 0, 0)]
    seen = {(0, 0, 0, 0): 0}
    for old, col in enumerate(colors[:256]):
        if col[3] == 0:
            mapping[old] = 0
            continue
        idx = seen.get(col)
        if idx is None:
            idx = len(out)
            if idx > 255:
                mapping[old] = 0
                continue
            out.append(col)
            seen[col] = idx
        mapping[old] = idx
    new_rows = [bytearray(mapping[v] for v in row) for row in rows]
    return new_rows, out


def make_edit(sub, img: Image.Image, origin: tuple[int, int]) -> BitmapEdit:
    """Quantize an edited image and build a segment at ``origin``."""
    img, tx, ty = trim_image(img)
    rows, colors = textsub._quantize_image(img)
    if not rows or not any(any(row) for row in rows):
        raise ValueError('image is fully transparent')
    rows, colors = compact_palette(rows, colors)
    ox, oy = origin
    return BitmapEdit(start=sub.start, end=sub.end,
                      x=ox + tx, y=oy + ty,
                      rows=rows, colors=colors,
                      original_x=sub.x, original_y=sub.y)

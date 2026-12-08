#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bitmap edit core tests: crop, erase, trim and palette quantization."""
from __future__ import annotations

import sys
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from sub2sup import bitmapedit  # noqa: E402


class FakeSub:
    start = 90000
    end = 180000
    x = 100
    y = 200
    width = 40
    height = 20
    colors = [(0, 0, 0, 0), (255, 255, 255, 255), (255, 0, 0, 255)]
    rows = []


def main() -> int:
    fs = FakeSub()
    fs.rows = [bytearray([0] * 40) for _ in range(20)]
    for y in range(5, 15):
        for x in range(10, 30):
            fs.rows[y][x] = 1
    fs.rows[8][12] = 2

    img = bitmapedit.subtitle_image(fs)
    assert img.size == (40, 20)
    assert img.getpixel((12, 8)) == (255, 0, 0, 255)
    assert img.getpixel((0, 0))[3] == 0

    # crop keeps the absolute origin of the cropped image
    cropped, left, top = bitmapedit.crop_image(img, (5, 3, 35, 18))
    assert (left, top) == (5, 3)
    assert cropped.size == (30, 15)
    assert cropped.getpixel((12 - 5, 8 - 3)) == (255, 0, 0, 255)

    # erase a rectangle and trim transparent borders
    erased = bitmapedit.erase_image(img, (10, 5, 30, 15))
    assert erased.getpixel((20, 10))[3] == 0
    trimmed, tx, ty = bitmapedit.trim_image(erased)
    assert (tx, ty) == (0, 0)
    assert trimmed.getbbox() is None

    # erase a corner only; trim should move the origin
    erased2 = bitmapedit.erase_image(img, (0, 0, 40, 4))
    trimmed2, tx2, ty2 = bitmapedit.trim_image(erased2)
    assert (tx2, ty2) == (10, 5), (tx2, ty2, trimmed2.size)
    assert trimmed2.size == (20, 10)
    assert trimmed2.size == (20, 10)

    edit = bitmapedit.make_edit(fs, cropped, (fs.x + left, fs.y + top))
    assert (edit.x, edit.y) == (110, 205)
    assert edit.width == 20 and edit.height == 10
    assert edit.start == fs.start and edit.end == fs.end
    assert edit.colors[0][3] == 0
    assert len(edit.colors) == 3
    assert edit.colors[1][0] >= 250 and edit.colors[1][1] >= 250

    # normalize_rect clamps and rejects empty selections
    assert bitmapedit.normalize_rect((-5, -2, 100, 30), 40, 20) == (0, 0, 40, 20)
    assert bitmapedit.normalize_rect((10, 10, 10, 20), 40, 20) is None

    print('PASS: bitmap edit core')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

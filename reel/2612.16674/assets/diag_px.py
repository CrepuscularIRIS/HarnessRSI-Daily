#!/usr/bin/env python3
"""预检像素项（临时截图）：与 qa_pixels.py 同一口径算非背景墨迹包围盒边距、墨迹占比、墨迹框内 ≥24 px 空带；不读 PDF。
Usage: 由 diag_px.js 调用；python3 diag_px.py <png> <css_width> <css_height> <bg_hex>
"""
import sys
from PIL import Image
png, W, H, bg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].lstrip('#')
br, bgc, bb = int(bg[0:2], 16), int(bg[2:4], 16), int(bg[4:6], 16)
im = Image.open(png).convert('RGB'); s = im.width / W; px = im.load()
w, h = im.size
def ink(x, y):
    r, g, b = px[x, y]; return abs(r - br) + abs(g - bgc) + abs(b - bb) > 24
rows = [False] * h; cols = [False] * w
for y in range(h):
    for x in range(0, w, 2):
        if ink(x, y): rows[y] = True; cols[x] = True
top = rows.index(True) / s; bottom = (h - rows[::-1].index(True) - 1) / s
left = cols.index(True) / s; right = (w - cols[::-1].index(True) - 1) / s
inner = rows[int(top * s) + 1:int(bottom * s)]
runs = []; cur = 0
for v in inner:
    if not v: cur += 1
    else:
        if cur: runs.append(cur / s)
        cur = 0
if cur: runs.append(cur / s)
print({'png': png.split('/')[-1], 'device_px': [w, h], 'margins_css_px': {'left': round(left, 1), 'top': round(top, 1), 'right': round(W - right, 1), 'bottom': round(H - bottom, 1)},
       'ink_ratio': round(sum(rows) / h, 3), 'empty_bands_ge24px': [round(r, 1) for r in runs if r >= 24], 'max_empty_band': round(max(runs), 1) if runs else 0})

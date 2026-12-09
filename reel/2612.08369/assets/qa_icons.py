#!/usr/bin/env python3
"""selection-033 追加审计（像素）：2612.08369 ③ 图 17 个检出 / 漏掉 / 未载图标的颜色实检 + ①③ 图 6 条箭头中点。
图标中心按版式常数重算（X0=670, CW=255, STEP=257, RH=60；图标在单元格 x+20, y+27），经 assets/render-check.json 的 svg 几何映射到 2× poster.png。
ok = 绿圈勾（#4ADE80），no = 红圈叉（#F87171），unk = 灰虚线圈加横杠（#98A0AD）。
Usage: python3 qa_icons.py <css_width>   （在 reel/<pid>/ 下）
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path('.').resolve(); W = int(sys.argv[1])
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load(); w, h = im.size
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
def P(si, x, y):
    g = geom[si]; sc = g['scale']*s
    return int((g['left']+g.get('ox',0))*s + x*sc), int((g['top']+g.get('oy',0))*s + y*sc)
def dist(a, b): return sum(abs(a[i]-b[i]) for i in range(3))
GREEN = (74,222,128); RED = (248,113,113); GREY = (152,160,173)
X0, STEP, RH = 670, 257, 60
kinds = [['ok','no','no','ok'], ['no','no','no','ok'], ['no','ok','ok','ok'], ['ok','unk','unk','no']]
items = []
for i, row in enumerate(kinds):
    for j, k in enumerate(row):
        items.append((X0 + j*STEP + 20, 46 + i*RH + 27, k))
items.append((X0 + 20, 46 + 4*RH + 27, 'no'))
out = []; bad = 0
for x, y, k in items:
    X, Y = P(2, x, y); col = {'ok': GREEN, 'no': RED, 'unk': GREY}[k]
    cnt = 0
    for yy in range(Y-9, Y+10):
        for xx in range(X-9, X+10):
            if 0 <= xx < w and 0 <= yy < h and dist(px[xx, yy], col) <= 48: cnt += 1
    other = sum(1 for c in (GREEN, RED, GREY) if c != col and any(dist(px[xx, yy], c) <= 48 for yy in range(Y-9, Y+10, 2) for xx in range(X-9, X+10, 2)))
    if cnt < 12 or other: bad += 1
    out.append({'k': k, 'px': cnt, 'other_color_blocks': other})
arrows = [(0, 194, 64, (103,232,249)), (0, 440, 64, (251,191,36)), (0, 656, 64, GREEN), (2, 235, 64, (54,61,72)), (2, 235, 140, (54,61,72)), (2, 235, 216, (54,61,72))]
ab = []
for si, x, y, col in arrows:
    X, Y = P(si, x, y); hit = any(dist(px[X+dx, Y+dy], col) <= 48 for dx in (-1,0,1) for dy in (-2,-1,0,1,2))
    ab.append(hit)
print(json.dumps({'icons': len(items), 'icons_bad': bad, 'icon_detail': out, 'arrow_midpoints': ab, 'arrows_all_present': all(ab)}, ensure_ascii=False))
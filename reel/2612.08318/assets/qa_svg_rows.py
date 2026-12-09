#!/usr/bin/env python3
"""SVG 文本像素实检（selection-033 浅色底 + 实心条形版；按 render-check.json 的 svg 几何与墨迹盒映射到 2× PNG）：
(a) 每条文本墨迹盒内以盒内众数色为局部底色，偏离局部底色 >48 的像素计为自身墨迹——白字落在实心条上同样可判；
(b) 同列（x 区间相交 >4 设备px）相邻文本行之间，逐设备行检查行内像素是否一致（与行首像素色差 ≤24）——实心条内部的行同样算干净行。
Usage: python3 qa_svg_rows.py <reel_dir> <css_width> <bg_hex> [dev=48]
"""
import sys, json, pathlib
from collections import Counter
from PIL import Image
reel = pathlib.Path(sys.argv[1]).resolve(); W = int(sys.argv[2]); DEV = int(sys.argv[4]) if len(sys.argv) > 4 else 48
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load(); w, h = im.size
geom = {g['svg']: g for g in d.get('qa_extra_svgGeom', [])}
def dst(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2])
rows = []
for b in d.get('qa_extra_svgInkBoxes', []):
    g = geom[b['svg']]; sc = g['scale'] * s
    l = int((g['left'] + g.get('ox', 0)) * s + b['l'] * sc) + 1; r = int((g['left'] + g.get('ox', 0)) * s + b['r'] * sc) - 1
    t = int((g['top'] + g.get('oy', 0)) * s + b['t'] * sc) + 1; bt = int((g['top'] + g.get('oy', 0)) * s + b['b'] * sc) - 1
    cols = Counter((px[x, y][0]//8, px[x, y][1]//8, px[x, y][2]//8) for y in range(max(t,0), min(bt, h-1)+1) for x in range(max(l,0), min(r, w-1)+1))
    if not cols: rows.append({'svg': b['svg'], 'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt, 'ink': 0, 'mode_share': 0}); continue
    (mr, mg, mb), n = cols.most_common(1)[0]; mode = (mr*8+4, mg*8+4, mb*8+4)
    ink = sum(1 for y in range(max(t,0), min(bt, h-1)+1) for x in range(max(l,0), min(r, w-1)+1) if dst(px[x, y], mode) > DEV)
    rows.append({'svg': b['svg'], 'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt, 'ink': ink, 'mode_share': round(n / sum(cols.values()), 2)})
empty = [r for r in rows if r['ink'] == 0]
by = {}
for r in rows: by.setdefault(r['svg'], []).append(r)
gaps = []
for si, rs in by.items():
    rs.sort(key=lambda r: r['t'])
    for a, b in zip(rs, rs[1:]):
        if min(a['r'], b['r']) - max(a['l'], b['l']) <= 4: continue
        x0 = max(a['l'], b['l']); x1 = min(a['r'], b['r']); blank = 0
        for y in range(a['b'] + 1, b['t']):
            ref = px[x0, y]
            if all(dst(px[x, y], ref) <= 24 for x in range(x0, x1 + 1, 2)): blank += 1
        gaps.append({'svg': si, 'a': a['txt'][:14], 'b': b['txt'][:14], 'device_rows_between': max(0, b['t'] - a['b'] - 1), 'blank_rows': blank})
bad = [g for g in gaps if g['blank_rows'] == 0]
print({'svg_texts': len(rows), 'texts_without_ink': len(empty), 'adjacent_pairs': len(gaps), 'pairs_without_blank_row': len(bad),
       'min_blank_rows': min([g['blank_rows'] for g in gaps]) if gaps else None, 'min_mode_share': min(r['mode_share'] for r in rows),
       'empty_samples': [e['txt'][:16] for e in empty[:5]], 'bad_samples': bad[:5]})

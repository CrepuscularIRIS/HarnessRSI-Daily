#!/usr/bin/env python3
"""SVG 文本像素实检：按 render-check.json 的 svg 几何与墨迹盒（viewBox 坐标）映射到 2× PNG，
(a) 每条文本墨迹盒内是否有墨迹（渲染存在性）；(b) 同列（x 区间相交）相邻文本行之间是否有 ≥1 设备行全空白。
Usage: python3 qa_svg_rows.py <reel_dir> <css_width> <bg_hex> [ink_threshold=80]   （墨迹阈值默认 80：面板底色与页面底色差小于阈值，不计入墨迹；着色卡片底色差约 85 时可传 100）
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path(sys.argv[1]).resolve(); W = int(sys.argv[2]); bg = sys.argv[3].lstrip('#')
br, bgc, bb = int(bg[0:2],16), int(bg[2:4],16), int(bg[4:6],16)
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load()
THR = int(sys.argv[4]) if len(sys.argv) > 4 else 80
def ink(x, y):
    r, g, b = px[x, y]; return abs(r-br)+abs(g-bgc)+abs(b-bb) > THR
geom = {g['svg']: g for g in d.get('qa_extra_svgGeom', [])}
boxes = d.get('qa_extra_svgInkBoxes', [])
rows = []
for b in boxes:
    g = geom[b['svg']]; sc = g['scale'] * s
    l = int((g['left'] + g.get('ox', 0)) * s + b['l'] * sc) + 1; r = int((g['left'] + g.get('ox', 0)) * s + b['r'] * sc) - 1
    t = int((g['top'] + g.get('oy', 0)) * s + b['t'] * sc) + 1; bt = int((g['top'] + g.get('oy', 0)) * s + b['b'] * sc) - 1
    cnt = 0
    for y in range(max(t,0), min(bt, im.height-1)+1):
        for x in range(max(l,0), min(r, im.width-1)+1):
            if ink(x, y): cnt += 1
    rows.append({'svg': b['svg'], 'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt, 'ink': cnt})
empty = [r for r in rows if r['ink'] == 0]
# adjacent lines in same svg with overlapping x ranges
gaps = []
by = {}
for r in rows: by.setdefault(r['svg'], []).append(r)
for si, rs in by.items():
    rs.sort(key=lambda r: r['t'])
    for a, b in zip(rs, rs[1:]):
        if min(a['r'], b['r']) - max(a['l'], b['l']) <= 4: continue
        x0 = max(a['l'], b['l']); x1 = min(a['r'], b['r'])
        blank_rows = 0; y = a['b'] + 1
        while y < b['t']:
            if not any(ink(x, y) for x in range(x0, x1+1)): blank_rows += 1
            y += 1
        gaps.append({'svg': si, 'a': a['txt'][:14], 'b': b['txt'][:14], 'device_rows_between': max(0, b['t'] - a['b'] - 1), 'blank_rows': blank_rows})
bad = [g for g in gaps if g['blank_rows'] == 0]
print({'ink_threshold': THR, 'svg_texts': len(rows), 'texts_without_ink': len(empty), 'adjacent_pairs': len(gaps), 'pairs_without_blank_row': len(bad),
       'min_blank_rows': min([g['blank_rows'] for g in gaps]) if gaps else None,
       'empty_samples': [e['txt'][:16] for e in empty[:5]], 'bad_samples': bad[:5]})

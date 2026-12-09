#!/usr/bin/env python3
"""selection-033 追加审计（像素，浅色底版）：SVG 文本行间空白的全配对检查——qa_svg_rows.py 只比较"按顶边排序后相邻"的两条文本，
图标 / 相邻列的文本会插在中间使同一单元内的两行漏比。本脚本对每条文本找"x 区间相交 >4px 且在其下方最近"的文本，
逐设备行检查两行墨迹盒之间是否存在"一致行"（行内各像素与行首像素色差 ≤24；实心条内部的行也算）。
Usage: python3 qa_rows_all.py <reel_dir> <css_width>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path(sys.argv[1]).resolve(); W = int(sys.argv[2])
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load(); h = im.height
def dst(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2])
geom = {g['svg']: g for g in d.get('qa_extra_svgGeom', [])}
rows = []
for b in d.get('qa_extra_svgInkBoxes', []):
    g = geom[b['svg']]; sc = g['scale']*s
    l = int((g['left']+g.get('ox',0))*s + b['l']*sc); r = int((g['left']+g.get('ox',0))*s + b['r']*sc)
    t = int((g['top']+g.get('oy',0))*s + b['t']*sc); bt = int((g['top']+g.get('oy',0))*s + b['b']*sc)
    rows.append({'svg': b['svg'], 'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt})
pairs = []; bad = []
for a in rows:
    cand = [b for b in rows if b is not a and b['svg'] == a['svg'] and b['t'] >= a['b'] and min(a['r'], b['r']) - max(a['l'], b['l']) > 4]
    if not cand: continue
    b = min(cand, key=lambda b: b['t'])
    x0 = max(a['l'], b['l']); x1 = min(a['r'], b['r']); blank = 0
    for y in range(a['b'] + 1, b['t']):
        ref = px[x0, y]
        if all(dst(px[x, y], ref) <= 24 for x in range(x0, x1+1, 2)): blank += 1
    rec = {'svg': a['svg'], 'a': a['txt'][:12], 'b': b['txt'][:12], 'gap_rows': max(0, b['t'] - a['b'] - 1), 'blank_rows': blank}
    pairs.append(rec)
    if blank == 0: bad.append(rec)
print({'texts': len(rows), 'pairs': len(pairs), 'pairs_without_blank_row': len(bad), 'min_blank_rows': min([p['blank_rows'] for p in pairs]) if pairs else None, 'bad': bad[:8]})

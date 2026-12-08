#!/usr/bin/env python3
"""selection-032 追加审计：qa_svg_rows 以页面底色计墨迹，对"文本落在着色方框 / 卡片上"的 SVG 会把整段行间带判成墨迹。
本脚本对所有 SVG 的同列相邻文本行做逐行一致性检查：行间每一设备行以该行首像素为局部底色，行内偏离 >24 的像素计为杂散；
输出每对相邻行之间"一致行 / 非一致行"数与杂散像素。Usage: python3 qa_bands.py <reel_dir> <css_width>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path(sys.argv[1]).resolve(); W = int(sys.argv[2])
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load(); w, h = im.size
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
out = {}
for si, g in geom.items():
    def dev(x, y):
        sc = g['scale']*s
        return (g['left']+g.get('ox',0))*s + x*sc, (g['top']+g.get('oy',0))*s + y*sc
    items = []
    for b in d['qa_extra_svgInkBoxes']:
        if b['svg'] != si: continue
        l, t = dev(b['l'], b['t']); r, bt = dev(b['r'], b['b'])
        items.append({'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt})
    items.sort(key=lambda it: it['t'])
    pairs = []
    for a, b in zip(items, items[1:]):
        x0 = int(max(a['l'], b['l'])); x1 = int(min(a['r'], b['r']))
        if x1 - x0 <= 4: continue
        ya = int(a['b'])+1; yb = int(b['t'])-1
        if yb <= ya: continue
        uniform = 0; nonuniform = 0; stray = 0
        for y in range(max(0,ya), min(h-1,yb)+1):
            ref = px[x0, y]; bad = 0
            for x in range(x0, x1+1, 2):
                c = px[x, y]
                if abs(c[0]-ref[0])+abs(c[1]-ref[1])+abs(c[2]-ref[2]) > 24: bad += 1
            if bad == 0: uniform += 1
            else: nonuniform += 1; stray += bad
        pairs.append({'a': a['txt'][:12], 'b': b['txt'][:12], 'rows': yb-ya+1, 'uniform': uniform, 'nonuniform': nonuniform, 'stray_px': stray})
    out[si] = {'texts': len(items), 'pairs': len(pairs), 'pairs_without_uniform_row': sum(1 for p in pairs if p['uniform'] == 0), 'detail': pairs}
print(json.dumps(out, ensure_ascii=False))

#!/usr/bin/env python3
"""selection-033 追加审计（几何）：SVG 里全部 polygon（箭头头部）包围盒 vs 该 SVG 全部文本墨迹盒（canvas measureText，viewBox 坐标，
取自 assets/render-check.json 的 qa_extra_svgInkBoxes）——不得相交；polyline / line 穿墨迹已由 render_poster.js 检查。
Usage: python3 qa_shapes.py   （在 reel/<pid>/ 下）
"""
import sys, re, json, pathlib
reel = pathlib.Path('.').resolve()
html = (reel/'poster.html').read_text(encoding='utf-8')
svgs = re.findall(r'<svg.*?</svg>', html, flags=re.S)
d = json.load(open(reel/'assets'/'render-check.json'))
boxes = {}
for b in d['qa_extra_svgInkBoxes']: boxes.setdefault(b['svg'], []).append(b)
hits = []; npoly = 0
for si, svg in enumerate(svgs):
    for m in re.finditer(r'<polygon points="([^"]+)"', svg):
        pts = [tuple(float(v) for v in p.split(',')) for p in m.group(1).split()]
        x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
        npoly += 1
        for b in boxes.get(si, []):
            ix = min(x1, b['r']) - max(x0, b['l']); iy = min(y1, b['b']) - max(y0, b['t'])
            if ix > 0.5 and iy > 0.5: hits.append({'svg': si, 'poly': m.group(1), 'txt': b['txt'], 'ix': round(ix,1), 'iy': round(iy,1)})
print(json.dumps({'svgs': len(svgs), 'polygons': npoly, 'text_boxes': sum(len(v) for v in boxes.values()), 'polygon_text_hits': hits}, ensure_ascii=False))

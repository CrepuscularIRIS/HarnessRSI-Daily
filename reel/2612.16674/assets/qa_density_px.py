#!/usr/bin/env python3
"""qa_density.js 的像素侧：读 stdin JSON（区块矩形 + CSS 底色），在 2× poster.png 里按区块众数颜色计墨迹占比。
Usage: 由 qa_density.js 调用；python3 qa_density_px.py <css_width> < rects.json
"""
import sys, json, collections
from PIL import Image
W = int(sys.argv[1])
rects = json.load(sys.stdin)
im = Image.open('poster.png').convert('RGB'); s = im.width / W; px = im.load()
out = []
for r in rects:
    x0, y0, x1, y1 = int(r['x'] * s) + 2, int(r['y'] * s) + 2, int((r['x'] + r['w']) * s) - 2, int((r['y'] + r['h']) * s) - 2
    cnt = collections.Counter()
    for y in range(y0, y1, 2):
        for x in range(x0, x1, 2):
            cnt[px[x, y]] += 1
    if not cnt: continue
    (mc, n), total = cnt.most_common(1)[0], sum(cnt.values())
    mr, mg, mb = mc
    ink = sum(c for (cr, cg, cb), c in cnt.items() if abs(cr - mr) + abs(cg - mg) + abs(cb - mb) > 48)
    out.append({'sel': r['sel'], 'i': r['i'], 'css': [round(r['x']), round(r['y']), round(r['w']), round(r['h'])], 'modal': '#%02X%02X%02X' % mc,
                'modal_share': round(n / total, 3), 'ink_ratio': round(ink / total, 3)})
print(json.dumps(out, ensure_ascii=False))

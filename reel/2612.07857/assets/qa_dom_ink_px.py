#!/usr/bin/env python3
"""qa_dom_ink.js 的像素侧：读 stdin JSON（DOM 叶文本矩形 + 文字色 + 有效背景色），在 2× poster.png 里数
"更接近文字色而非背景色"的像素（每像素步进 2）。输出没有自身墨迹的文本列表。
Usage: 由 qa_dom_ink.js 调用；python3 qa_dom_ink_px.py <css_width> < items.json
"""
import sys, json
from PIL import Image
W = int(sys.argv[1])
d = json.load(sys.stdin)
im = Image.open('poster.png').convert('RGB'); s = im.width / W; px = im.load()
no_ink = []
for it in d['items']:
    c, bg = it['color'], it['bg']; cnt = 0
    for y in range(int(it['t'] * s), int(it['b'] * s), 2):
        for x in range(int(it['l'] * s), int(it['r'] * s), 2):
            r, g, b = px[x, y]
            dt = abs(r - c['r']) + abs(g - c['g']) + abs(b - c['b']); db = abs(r - bg['r']) + abs(g - bg['g']) + abs(b - bg['b'])
            if dt < db: cnt += 1
    if cnt == 0: no_ink.append({'el': it['el'], 'text': it['text']})
print(json.dumps({'no_ink': no_ink}, ensure_ascii=False))

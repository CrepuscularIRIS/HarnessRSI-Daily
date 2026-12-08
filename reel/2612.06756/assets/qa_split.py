#!/usr/bin/env python3
"""selection-032 追加审计（分栏版式）：左深色通栏 + 右浅色纸面，通用 qa_pixels / qa_svg_rows 以单一页面底色计墨迹，
对通栏不适用。本脚本分别量：
(a) 右侧纸面区（x>=split）对纸面底色的墨迹包围盒边距、内部空带；
(b) 左侧深色栏内亮像素（文字/描边）对栏四边的边距；
(c) 左栏 SVG 内相邻文本行之间的空带是否只有局部底色（无杂散墨迹）。
Usage: python3 qa_split.py <reel_dir> <css_width> <css_height> <split_x> <paper_bg_hex> <thr>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path(sys.argv[1]).resolve(); W = int(sys.argv[2]); H = int(sys.argv[3]); SX = int(sys.argv[4])
paper = sys.argv[5].lstrip('#'); THR = int(sys.argv[6])
def rgb(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
P = rgb(paper)
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load()
w, h = im.size
def ink_paper(x, y):
    r, g, b = px[x, y]; return abs(r-P[0]) + abs(g-P[1]) + abs(b-P[2]) > THR
# (a) paper region
xs0 = int(SX*s)
rows = [False]*h; cols = [False]*w
for y in range(h):
    for x in range(xs0, w, 2):
        if ink_paper(x, y): rows[y] = True; cols[x] = True
for x in range(xs0, w):
    if not cols[x] and rows[y]:
        for y in range(0, h, 4):
            if ink_paper(x, y): cols[x] = True; break
top = rows.index(True)/s; bottom = (h - rows[::-1].index(True) - 1)/s
left = (min(i for i,v in enumerate(cols) if v))/s; right = (max(i for i,v in enumerate(cols) if v)+1)/s
inner = rows[int(top*s)+1:int(bottom*s)]
runs=[]; cur=0
for v in inner:
    if not v: cur += 1
    else:
        if cur: runs.append(cur/s)
        cur = 0
if cur: runs.append(cur/s)
# (b) left column bright pixels
def lum(c): return 0.299*c[0]+0.587*c[1]+0.114*c[2]
lx0, lx1, ly0, ly1 = w, -1, h, -1
for y in range(0, h, 1):
    for x in range(0, xs0, 1):
        if lum(px[x, y]) > 110:
            if x < lx0: lx0 = x
            if x > lx1: lx1 = x
            if y < ly0: ly0 = y
            if y > ly1: ly1 = y
lm = {'left': round(lx0/s,1), 'right': round(SX - (lx1+1)/s,1), 'top': round(ly0/s,1), 'bottom': round(H - (ly1+1)/s,1)}
# (c) svg bands in left svg (svg index 0)
d = json.load(open(reel/'assets'/'render-check.json'))
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
boxes = [b for b in d['qa_extra_svgInkBoxes'] if b['svg'] == 0]
g = geom[0]
def dev(x, y):
    sc = g['scale']*s
    return (g['left']+g.get('ox',0))*s + x*sc, (g['top']+g.get('oy',0))*s + y*sc
items = []
for b in boxes:
    l, t = dev(b['l'], b['t']); r, bt = dev(b['r'], b['b'])
    items.append({'txt': b['txt'], 'l': l, 'r': r, 't': t, 'b': bt})
items.sort(key=lambda it: it['t'])
bands = []
for a, b in zip(items, items[1:]):
    x0 = int(max(a['r'], 0) and max(a['l'], b['l'])); x1 = int(min(a['r'], b['r']))
    if x1 - x0 <= 4: continue
    ya = int(a['b'])+1; yb = int(b['t'])-1
    if yb <= ya: continue
    # 逐行一致性：每行以该行首像素为局部底色，行内偏离 >24 的像素计为杂散；整行一致 = 空白行
    uniform = 0; nonuniform = 0; stray = 0; tot = 0
    for y in range(ya, yb+1):
        ref = px[x0, y]; bad = 0
        for x in range(x0, x1+1, 2):
            tot += 1
            c = px[x, y]
            if abs(c[0]-ref[0])+abs(c[1]-ref[1])+abs(c[2]-ref[2]) > 24: bad += 1
        if bad == 0: uniform += 1
        else: nonuniform += 1; stray += bad
    bands.append({'a': a['txt'][:12], 'b': b['txt'][:12], 'rows': yb-ya+1, 'uniform_rows': uniform, 'nonuniform_rows': nonuniform, 'stray_px': stray})
# also check every svg-0 text ink box has bright ink (text is light on dark)
noink = []
for it in items:
    cnt = 0
    for y in range(max(0,int(it['t'])), min(h-1,int(it['b']))+1, 2):
        for x in range(max(0,int(it['l'])), min(w-1,int(it['r']))+1, 2):
            if lum(px[x, y]) > 110: cnt += 1
    if cnt == 0: noink.append(it['txt'])
print(json.dumps({'paper_region': {'margins_css_px': {'left': round(left-SX,1), 'top': round(top,1), 'right': round(W-right,1), 'bottom': round(H-bottom,1)}, 'empty_bands_ge24px': [round(r,1) for r in runs if r >= 24]},
                  'left_column_bright_ink_margins': lm, 'left_svg_texts': len(items), 'left_svg_texts_without_ink': noink,
                  'left_svg_bands': bands, 'bands_without_uniform_row': sum(1 for b in bands if b['uniform_rows'] == 0)}, ensure_ascii=False))

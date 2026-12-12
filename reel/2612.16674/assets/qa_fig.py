#!/usr/bin/env python3
"""selection-035 · 2612.16674 海报专属实检（像素 + 几何）：读 poster.png（2×）与 assets/render-check.json。
SVG 顺序：0 审计条形图 ｜ 1 五步流程 ｜ 2 胜 / 平 / 负计账格。
  A 审计条：自基线向上量同色段，条顶 = 250 − 2·百分比（±1.5 设备 px），条高与数值成比例，条色；
  B 自噪声虚线：只在空档出现（空档内虚线像素占比 20%–70%），条所在 x 区间内该行是条色；
  C 流程：5 个方框的边框、框内底色、4 支箭头的线与箭头头部像素；
  D 计账格：逐格中心像素计胜 / 平 / 负，等于 28/1/11、38/1/1、30/4/6，第 41 格起为纸底；
  E 墨迹盒不出 viewBox；F 全部 SVG 文本有墨迹；G PDF 文本层数字记号（词框按视觉行重排）；
  H 纸面内部空带（排除左侧账页红线一列，≥ 24 px 应为 0 条——红线让通用 qa_pixels 的空带项恒为 0，故在此补量）。
Usage: python3 assets/qa_fig.py   （在 reel/2612.16674/ 下）
"""
import html, json, re, subprocess
from PIL import Image
W, H = 2160, 1646; PB = (0xF5, 0xEF, 0xE1); WHITE = (255, 255, 255)
d = json.load(open('assets/render-check.json'))
im = Image.open('poster.png').convert('RGB'); s = im.width / W; px = im.load()
geom = d['qa_extra_svgGeom']; assert len(geom) == 3, geom
def dx(si, x): g = geom[si]; return (g['left'] + g.get('ox', 0)) * s + x * g['scale'] * s
def dy(si, y): g = geom[si]; return (g['top'] + g.get('oy', 0)) * s + y * g['scale'] * s
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def dist(c, ref): return abs(c[0] - ref[0]) + abs(c[1] - ref[1]) + abs(c[2] - ref[2])
def hx(c): return '#%02X%02X%02X' % c
EV, BASE, REDL, GREEN, RED, RING, STROKE, ARROW = rgb('#24505C'), rgb('#8A9490'), rgb('#C8433A'), rgb('#276B47'), rgb('#B23A2E'), rgb('#A9B4AE'), rgb('#B9AF9C'), rgb('#5A6A62')
res = []
def chk(name, ok, detail=''): res.append((name, bool(ok), detail))
def pxat(si, x, y): return px[int(round(dx(si, x))), int(round(dy(si, y)))]
# ---- A 审计条 ----
AUDIT = [(280, 93.3, 29.2), (520, 16.3, 10.5), (760, 17.8, 20.1)]; hs = []
for c, a, b in AUDIT:
    for cx, v, col, nm in ((c - 30, a, EV, '演化'), (c + 30, b, BASE, '基线')):
        X = int(round(dx(0, cx))); y = int(round(dy(0, 250))) - 2
        while dist(px[X, y], col) <= 30: y -= 1
        top = (y + 1) / s; hs.append((v, int(round(dy(0, 250))) - (y + 1)))
        chk('A 条顶 %s %.1f%%' % (nm, v), abs(top - dy(0, 250 - 2 * v) / s) <= 1.5 and dist(px[X, int(round(dy(0, 250))) - 6], col) <= 30, {'top_css': round(top, 1), 'expect_css': round(dy(0, 250 - 2 * v) / s, 1), 'color': hx(px[X, int(round(dy(0, 250))) - 6])})
chk('A 条高与数值成比例', all(abs(hs[i][1] / hs[0][1] - hs[i][0] / hs[0][0]) <= 0.03 for i in range(1, 6)), {'px': [h for _, h in hs], 'expect_ratio': [round(v / 93.3, 4) for v, _ in hs]})
# ---- B 自噪声虚线 ----
for x1, x2 in ((60, 220), (340, 460), (580, 700), (820, 860)):
    seg = [pxat(0, x, 224) for x in range(x1 + 2, x2 - 2)]
    frac = sum(1 for c in seg if dist(c, REDL) <= 60) / len(seg)
    chk('B 虚线空档 %d–%d' % (x1, x2), 0.2 <= frac <= 0.7, {'line_px_share': round(frac, 3)})
chk('B 条所在区间该行为条色', dist(pxat(0, 250, 224), EV) <= 30 and dist(pxat(0, 490, 224), EV) <= 30 and dist(pxat(0, 730, 224), EV) <= 30,
    {'g1': hx(pxat(0, 250, 224)), 'g2': hx(pxat(0, 490, 224)), 'g3': hx(pxat(0, 730, 224))})
# ---- C 流程 ----
bw, gap = 350, 60
for i in range(5):
    x = i * (bw + gap)
    okb = dist(pxat(1, x, 85), PB) >= 90 and dist(pxat(1, x + bw, 85), PB) >= 90 and dist(pxat(1, x + bw / 2, 150), WHITE) <= 12   # 边框 1.4 px 带抗锯齿：按“比纸底暗”判左右边
    chk('C 方框 %d 边框与底色' % (i + 1), okb, {'border': hx(pxat(1, x, 85)), 'border_r': hx(pxat(1, x + bw, 85)), 'fill': hx(pxat(1, x + bw / 2, 150))})
    if i < 4:
        chk('C 箭头 %d 线与头部' % (i + 1), dist(pxat(1, x + bw + 20, 85), ARROW) <= 60 and dist(pxat(1, x + bw + gap - 12, 85), ARROW) <= 60,
            {'line': hx(pxat(1, x + bw + 20, 85)), 'head': hx(pxat(1, x + bw + gap - 12, 85))})
# ---- D 计账格 ----
TALLY = [(28, 1, 11), (38, 1, 1), (30, 4, 6)]
for i, (w, t, l) in enumerate(TALLY):
    top = 40 + 36 * i; cnt = {'W': 0, 'T': 0, 'L': 0, 'bg': 0}
    for j in range(41):
        cp = pxat(2, 400 + 20 * j + 7.5, top + 7.5)
        if dist(cp, GREEN) <= 40: cnt['W'] += 1
        elif dist(cp, RED) <= 40: cnt['L'] += 1
        elif dist(cp, WHITE) <= 12 and dist(pxat(2, 400 + 20 * j, top + 7.5), PB) >= 90: cnt['T'] += 1   # 空心格的环描边压在格左边线上
        else: cnt['bg'] += 1
    chk('D 计账格 第%d行' % (i + 1), cnt['W'] == w and cnt['T'] == t and cnt['L'] == l and cnt['bg'] == 1, dict(cnt, expect=[w, t, l, 1]))
# ---- E / F ----
VB = {0: (880, 284), 1: (2000, 198), 2: (1300, 134)}
out = [b for b in d['qa_extra_svgInkBoxes'] if b['l'] < -0.5 or b['t'] < -0.5 or b['r'] > VB[b['svg']][0] + 0.5 or b['b'] > VB[b['svg']][1] + 0.5]
chk('E SVG 文本墨迹盒不出 viewBox', not out, {'boxes': len(d['qa_extra_svgInkBoxes']), 'out': out})
nb = []
for b in d['qa_extra_svgInkBoxes']:
    g = geom[b['svg']]
    l, t = int((g['left'] + g.get('ox', 0)) * s + b['l'] * g['scale'] * s), int((g['top'] + g.get('oy', 0)) * s + b['t'] * g['scale'] * s)
    r, bt = int((g['left'] + g.get('ox', 0)) * s + b['r'] * g['scale'] * s), int((g['top'] + g.get('oy', 0)) * s + b['b'] * g['scale'] * s)
    if not any(dist(px[x, y], PB) > 80 and dist(px[x, y], WHITE) > 80 for y in range(max(t, 0), min(bt, im.height - 1) + 1) for x in range(max(l, 0), min(r, im.width - 1) + 1, 2)): nb.append(b['txt'])
chk('F SVG 文本全部有墨迹', not nb, {'texts': len(d['qa_extra_svgInkBoxes']), 'without': nb})
# ---- G PDF 文本层 ----
txt = subprocess.run(['pdftotext', 'poster.pdf', '-'], capture_output=True, text=True).stdout
bb = subprocess.run(['pdftotext', '-bbox-layout', 'poster.pdf', '-'], capture_output=True, text=True).stdout
words = [(float(a), float(b), html.unescape(w)) for a, b, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+"[^>]*>([^<]*)</word>', bb)]
lines = {}
for xmin, ymin, w in words: lines.setdefault(round(ymin), []).append((xmin, w))
vis = [''.join(w for _, w in sorted(v)) for v in lines.values()]
flat = re.sub(r'\s+', '', '\n'.join(vis))
tok = ['93.3%', '29.2%', '16.3%', '10.5%', 'p<0.0001', '17.8%', '20.1%', '13.0%', '812', '711', '258个', '0invalidoutputs', '28/1/11', '38/1/1', '30/4/6',
       '8胜2平0负', '+3.6pp', 'p=0.0039', '4.0pp', '64.1%', '77.5%', '10条', '8/10', '5/5', '17/28', '11次', '30步', '3次', '2次', '90%', '56.7%',
       '−1.4pp', '7个', '4个', '3个', '1/4', '2612.16674', 'M_T', 'EB-Task(init)', 'Loss-GateOnly']
miss = [t for t in tok if t not in flat]
chk('G PDF 文本层含海报数字记号', not miss, {'tokens': len(tok), 'missing': miss, 'visual_lines': len(vis), 'words': len(words), 'cjk': sum(1 for c in txt if '\u4e00' <= c <= '\u9fff')})
# ---- H 纸面内部空带（排除红线列） ----
x0 = int(74 * s); rows = [any(dist(px[x, y], PB) > 24 for x in range(x0, im.width, 2)) for y in range(im.height)]
runs = []; cur = 0; start = None
for y, v in enumerate(rows + [True]):
    if not v:
        if cur == 0: start = y
        cur += 1
    else:
        if cur: runs.append((start / s, cur / s))
        cur = 0
inner = [r for r in runs if r[0] > 0 and r[0] + r[1] < H - 0.5]
chk('H 纸面内部空带（排除红线列）≥24px 为 0 条', not [r for r in inner if r[1] >= 24], {'inner_bands_ge24px': [(round(a, 1), round(b, 1)) for a, b in inner if b >= 24], 'max_inner_band': round(max(b for _, b in inner), 1)})
json.dump({'results': [{'check': n, 'ok': o, 'detail': dt} for n, o, dt in res]}, open('assets/qa_fig.json', 'w'), ensure_ascii=False, indent=1)
bad = [(n, dt) for n, o, dt in res if not o]
print({'checks': len(res), 'passed': len(res) - len(bad), 'failed': len(bad), 'bad': bad})

#!/usr/bin/env python3
"""海报专属几何实检（2612.12902）：点位 / 条长是否按 SOURCE.md 数字表成比例，并在 2× PNG 上核对像素。
检查：① 斜线图 8 个圆点的坐标 = top + (75 − v) × k（k = 2，独立于 build.py 重算），圆心与 ±2 CSS px 像素 = 该系列颜色，上下 6.5 CSS px 不再是该色（横向为同色系列线，不测）；
     ② 两条系列线在 x = 200 / 300 / 400 处的像素行落在按数值内插的 y ± 3 CSS px 内；
     ③ 两条线之间的斜线带（x = 240 / 360）全部为粉色系像素（hatch 图案确实铺满）；
     ④ 选择器条与分层增益条的像素左右沿 = x0 … x0 + w（w 由数值按比例算出），误差 ≤ 2 设备像素；
     ④b 数值标签墨迹盒内无斜线带像素（复核 qa_shapes 的 bbox 命中）；
     ⑤ 全部 SVG 文本墨迹盒不越出各自 viewBox（四边）；
     ⑥ 海报可见文本里的每个数字记号都出现在 PDF 文本层（pdftotext，去空白比对）。
Usage: python3 assets/qa_fig.py   （在 reel/2612.12902/ 下；先 node assets/render_poster.js 生成 assets/render-check.json）
"""
import json, re, sys, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'poster.html').read_text(encoding='utf-8')
chk = json.load(open(root / 'assets/render-check.json'))
img = Image.open(root / 'poster.png').convert('RGB')
W, H = map(int, re.search(r'@page\{size:(\d+)px (\d+)px', html).groups())
S = 2  # deviceScaleFactor
res = {'canvas': [W, H], 'png': list(img.size), 'checks': [], 'fail': 0}
def ok(name, cond, detail=''):
    res['checks'].append({'check': name, 'pass': bool(cond), 'detail': detail})
    if not cond: res['fail'] += 1
ok('PNG 尺寸 = 画布 × 2', img.size == (W * S, H * S), '%s vs %s' % (img.size, (W * S, H * S)))

# render-check.json 的 svg 序号按 DOM 顺序（含 2 个幕间 chevron）：0 池示意、2 斜线图、4 锁图、5 选择器条、6 分层条、7 门控
DOM = {'slope': 2, 'sel': 5, 'strata': 6}
geom = chk['qa_extra_svgGeom']
def dp(si, x, y):  # SVG 用户坐标 → 设备像素
    g = geom[si]
    return (round((g['left'] + g['ox'] + x * g['scale']) * S), round((g['top'] + g['oy'] + y * g['scale']) * S))
def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def dist(a, b): return sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5
svgs = [m.group(0) for m in re.finditer(r'<svg class="chart".*?</svg>', html, re.S)]  # 仅图（不含 chevron）：0 池 1 斜线 2 锁 3 选择器 4 分层 5 门控
ok('class="chart" 的图 = 6 个（另 2 个为幕间 chevron）', len(svgs) == 6 and html.count('<svg') == 8, (len(svgs), html.count('<svg')))

# 数字表（SOURCE.md；与 build.py 独立重算）
P = {'AppWorld': (39.0, 30.3, 57.6, 33.8), 'LiveCodeBench': (48.9, 43.8, 68.9, 50.9)}
TOP = {'AppWorld': 56, 'LiveCodeBench': 222}; K = 2.0
COV = hexrgb('#2F4858'); REA = hexrgb('#B5522A')
PANEL = hexrgb('#F9F9F2'); BG = hexrgb('#E8EDDD'); WHITE = (255, 255, 255)
def ink(c): return dist(c, PANEL) > 40 and dist(c, BG) > 40 and dist(c, WHITE) > 40

# ① 斜线图圆点
circles = re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)" fill="(#[0-9A-Fa-f]{6})"', svgs[1])
exp = []
for name in ('AppWorld', 'LiveCodeBench'):
    cov0, rea0, cov10, rea10 = P[name]
    for x, v, col in ((150, cov0, COV), (480, cov10, COV), (150, rea0, REA), (480, rea10, REA)):
        exp.append((x, TOP[name] + (75 - v) * K, 4.5, col))
ok('斜线图圆点个数 = 8', len(circles) == 8, len(circles))
bad = []
for (cxs, cys, rs, fill), (ex, ey, er, ec) in zip(circles, exp):
    cx, cy, r = float(cxs), float(cys), float(rs)
    if abs(cx - ex) > 0.01 or abs(cy - ey) > 0.01 or r != er or hexrgb(fill) != ec: bad.append((cxs, cys, fill, ex, round(ey, 2)))
ok('圆点坐标 = top + (75 − v) × 2，半径 4.5，颜色按系列', not bad, bad)
for (cxs, cys, rs, fill) in circles:
    cx, cy, col = float(cxs), float(cys), hexrgb(fill)
    px, py = dp(DOM['slope'], cx, cy)
    inside = all(dist(img.getpixel((px + dx * S, py + dy * S)), col) < 12 for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2), (0, 0)))   # 白描边环占 r 3.75–5.25
    outside = all(dist(img.getpixel((px, py + dy * S)), col) >= 40 for dy in (6.5, -6.5))   # 只测竖向：横向是同色系列线
    ok('圆点像素：圆心与 ±2px 为该色、上下 6.5px 不是该色 (%s, %s)' % (cxs, cys), inside and outside, 'in=%s out=%s' % (inside, outside))

# ② 系列线与 ③ 斜线带
def yline(name_, v0, v1, x): return TOP[name_] + (75 - (v0 + (v1 - v0) * (x - 150) / 330.0)) * K
for name_ in ('AppWorld', 'LiveCodeBench'):
    cov0, rea0, cov10, rea10 = P[name_]
    for x in (200, 300, 400):
        rowinfo = []
        for v0, v1, col in ((cov0, cov10, COV), (rea0, rea10, REA)):
            ye = yline(name_, v0, v1, x); _, py = dp(DOM['slope'], x, ye); pxe, _ = dp(DOM['slope'], x, 0)
            rows = [dy for dy in range(-6, 7) if dist(img.getpixel((pxe, py + dy)), col) < 40]
            rowinfo.append(len(rows) >= 3)
        ok('系列线像素落在内插 y ± 3 CSS px 内 (%s, x=%d)' % (name_, x), all(rowinfo), rowinfo)
    for x in (240, 360):
        y1 = yline(name_, cov0, cov10, x) + 4; y2 = yline(name_, rea0, rea10, x) - 4
        _, py1 = dp(DOM['slope'], x, y1); _, py2 = dp(DOM['slope'], x, y2); pxe, _ = dp(DOM['slope'], x, 0)
        pix = [img.getpixel((pxe, py)) for py in range(py1, py2 + 1)]
        pink = all(p[0] - p[2] > 12 and p[0] > 150 for p in pix)
        ok('两线之间为粉色斜线带，无空白 (%s, x=%d, %d 行)' % (name_, x, len(pix)), pink and len(pix) >= 8, 'rows=%d pink=%s' % (len(pix), pink))

# ④ 条形：像素左右沿
def bar_extent(si, x0, ymid, xend):
    _, py = dp(si, 0, ymid); pxl, _ = dp(si, x0, 0); pxe, _ = dp(si, xend, 0)
    xs = [px for px in range(pxl - 2 * S, pxe) if ink(img.getpixel((px, py)))]
    if not xs: return None
    l = xs[0]; r = l; gap = 0; p = l   # 从最左墨迹像素向右延伸，遇 ≥ 6 个连续非墨迹像素为止
    while p < pxe:
        p += 1
        if ink(img.getpixel((p, py))): r = p; gap = 0
        else:
            gap += 1
            if gap >= 6: break
    return (l, r)
SEL = [(43.1, '#8A97A3'), (42.9, '#8A97A3'), (44.2, '#2F4858'), (47.4, '#B5522A')]
rects = re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="18" rx="[\d.]+" fill="(#[0-9A-Fa-f]{6})"', svgs[3])
ok('选择器条个数 = 4', len(rects) == 4, len(rects))
for (xs, ys, ws, fill), (v, col) in zip(rects, SEL):
    x0, y0, w = float(xs), float(ys), float(ws); we = (v - 40) * 42
    ext = bar_extent(DOM['sel'], x0, y0 + 9, x0 + we + 6)
    el, er = dp(DOM['sel'], x0, 0)[0], dp(DOM['sel'], x0 + we, 0)[0]
    ok('选择器条 w = (v − 40) × 42 且像素左右沿吻合 (v=%s)' % v, abs(w - we) < 0.01 and fill.lower() == col.lower() and bool(ext) and abs(ext[0] - el) <= 2 and abs(ext[1] - er) <= 2,
       'w=%s we=%.2f ext=%s exp=(%d,%d)' % (ws, we, ext, el, er))
STR = [(11.7, '#B5522A'), (8.6, '#B5522A'), (4.6, '#B5522A')]
rects2 = re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="16" rx="[\d.]+" fill="(#[0-9A-Fa-f]{6})"', svgs[4])
ok('分层增益条个数 = 3', len(rects2) == 3, len(rects2))
for (xs, ys, ws, fill), (v, col) in zip(rects2, STR):
    x0, y0, w = float(xs), float(ys), float(ws); we = v * (300 / 11.7)
    ext = bar_extent(DOM['strata'], x0, y0 + 8, x0 + we + 6)
    el, er = dp(DOM['strata'], x0, 0)[0], dp(DOM['strata'], x0 + we, 0)[0]
    ok('分层增益条 w = v × 300 / 11.7 且像素左右沿吻合 (v=%s)' % v, abs(w - we) < 0.01 and fill.lower() == col.lower() and bool(ext) and abs(ext[0] - el) <= 2 and abs(ext[1] - er) <= 2,
       'w=%s we=%.2f ext=%s exp=(%d,%d)' % (ws, we, ext, el, er))

# ④b 数值标签与楔形斜线带：qa_shapes 的 bbox 相交命中项，按像素复核（标签墨迹盒内不得有粉色斜线带像素）
boxes = chk['qa_extra_svgInkBoxes']
for b in boxes:
    if b['svg'] == DOM['slope'] and b['txt'] in ('39.0', '48.9', '50.9'):
        l, t = dp(DOM['slope'], b['l'], b['t']); r_, bt = dp(DOM['slope'], b['r'], b['b'])
        pix = [img.getpixel((x, y)) for x in range(l, r_ + 1) for y in range(t, bt + 1)]
        pink = sum(1 for c in pix if c[0] >= 220 and c[1] <= 222 and abs(c[1] - c[2]) <= 8 and c[0] - c[1] >= 20)   # 斜线带粉 = (246,217,218)/(227,160,166)：G≈B；排除文字次像素抗锯齿的橙黄描边（B 明显低于 G）
        ok('标签墨迹盒内无斜线带像素 (%s)' % b['txt'], pink == 0, 'pink=%d of %d' % (pink, len(pix)))

# ⑤ 文本墨迹盒不越出各自 viewBox
vbs = [(float(w), float(h)) for w, h in re.findall(r'<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"', html)]
out = [b for b in chk['qa_extra_svgInkBoxes'] if b['l'] < 0 or b['t'] < 0 or b['r'] > vbs[b['svg']][0] or b['b'] > vbs[b['svg']][1]]
ok('SVG 文本墨迹盒不越出各自 viewBox（四边）', not out and len(vbs) == 8, out)
# ⑥ PDF 文本层：海报可见文本里的每个数字记号都能在 pdftotext 输出里找到（去空白后比对）
import subprocess
vis = re.sub(r'<style.*?</style>', '', html, flags=re.S); vis = re.sub(r'<[^>]+>', ' ', vis)
toks = sorted(set(re.findall(r'\d+(?:\.\d+)?%?', vis)), key=lambda s: (len(s), s))
pdf = re.sub(r'\s+', '', subprocess.run(['pdftotext', str(root / 'poster.pdf'), '-'], capture_output=True, text=True).stdout)
lost = [tk for tk in toks if tk not in pdf]
ok('PDF 文本层含海报全部数字记号（%d 个）' % len(toks), not lost, lost)

res['pass'] = res['fail'] == 0
print(json.dumps(res, ensure_ascii=False))
sys.exit(0 if res['pass'] else 1)

#!/usr/bin/env python3
"""海报专属几何 / 像素实检（2612.11786，竖版上暗下亮）。
检查：① 暗带内文字与卡片相对画布左 / 上 / 右的像素边距（以暗带底色为参考），浅底区内容相对左 / 右的边距与页面下边距；
     ② 三泳道记录令牌：每条泳道 4 个（每轮一个），Root-local 全部标“1 条”，两个历史臂逐轮标签为 1 / 2 / 3 / t 条且两臂相同；
        每个令牌角内像素 = 令牌底色（确为实心）；
     ③ 阶梯图三行的阶段框数 = 2 / 4 / 3，同行框横向不重叠且间隙 ≥ 20，箭头 6 个；
     ④ 探针图 5 个框：前三个（数据角色）两两间隙 ≥ 16、全部在 viewBox 内，箭头 2 个；
     ⑤ 全部 SVG 文本墨迹盒不越出各自 viewBox（四边）；
     ⑥ 海报可见文本里的每个数字记号都出现在 PDF 文本层。
Usage: python3 assets/qa_fig.py   （在 reel/2612.11786/ 下；先 node assets/render_poster.js）
"""
import json, re, sys, subprocess, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'poster.html').read_text(encoding='utf-8')
chk = json.load(open(root / 'assets/render-check.json'))
img = Image.open(root / 'poster.png').convert('RGB')
W, H = map(int, re.search(r'@page\{size:(\d+)px (\d+)px', html).groups())
S = 2
res = {'canvas': [W, H], 'png': list(img.size), 'checks': [], 'fail': 0}
def ok(name, cond, detail=''):
    res['checks'].append({'check': name, 'pass': bool(cond), 'detail': detail})
    if not cond: res['fail'] += 1
ok('PNG 尺寸 = 画布 × 2', img.size == (W * S, H * S), '%s vs %s' % (img.size, (W * S, H * S)))
def hexrgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def dist(a, b): return sum((a[i] - b[i]) ** 2 for i in range(3)) ** 0.5
BAND = hexrgb('#2A1418'); BG = hexrgb('#F5EFE8')
geom = chk['qa_extra_svgGeom']
DOM = {'lanes': 2, 'ladder': 3, 'probe': 4}
def dp(si, x, y):
    g = geom[si]
    return (round((g['left'] + g['ox'] + x * g['scale']) * S), round((g['top'] + g['oy'] + y * g['scale']) * S))

# ① 暗带 / 浅底边距（最左一列在暗带内整列为暗带色，用它找暗带下沿）
band_rows = 0
for y in range(0, img.size[1], 2):
    if dist(img.getpixel((4, y)), BAND) < 12: band_rows += 1
    else: break
band_bottom = band_rows * 2
def margins(y0, y1, ref):
    l = r_ = None; t = b = None
    for y in range(y0, y1):
        row = [x for x in range(0, img.size[0], 2) if dist(img.getpixel((x, y)), ref) > 24]
        if row:
            if t is None: t = y
            b = y
            l = row[0] if l is None else min(l, row[0]); r_ = row[-1] if r_ is None else max(r_, row[-1])
    return {'left': l / S, 'top': t / S - y0 / S, 'right': (W - r_ / S - 0.5), 'bottom_px_rows': (y1 - b) / S}
mb = margins(0, band_bottom, BAND); ml = margins(band_bottom, img.size[1], BG)
res['band_margins_css_px'] = {k: round(v, 1) for k, v in mb.items()}; res['light_margins_css_px'] = {k: round(v, 1) for k, v in ml.items()}
res['band_bottom_css_px'] = band_bottom / S
ok('暗带内容边距：左 / 上 / 右均 ≥ 40 px（实测 %s）' % {k: round(v, 1) for k, v in mb.items() if k != 'bottom_px_rows'}, mb['left'] >= 40 and mb['top'] >= 40 and mb['right'] >= 40)
ok('浅底内容左右边距与暗带一致（±3 px）', abs(ml['left'] - mb['left']) <= 3 and abs(ml['right'] - mb['right']) <= 3, (ml['left'], mb['left'], ml['right'], mb['right']))
ok('页面下边距 28–50 px', 28 <= ml['bottom_px_rows'] <= 50, round(ml['bottom_px_rows'], 1))
ok('暗带与浅底分界处无渐变杂带（分界行上 2px 为暗带色、下 2px 为页底色）',
   dist(img.getpixel((800, band_bottom - 2)), BAND) < 12 and dist(img.getpixel((800, band_bottom + 2)), BG) < 12, band_bottom / S)

svgs = [m.group(0) for m in re.finditer(r'<svg.*?</svg>', html, re.S)]
ok('SVG 个数 = 5（2 个小图 + 3 个图）', len(svgs) == 5, len(svgs))

# ② 泳道令牌
toks = re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="40" height="30" rx="7" fill="([^"]+)"', svgs[DOM['lanes']])
ok('记录令牌总数 = 12（3 泳道 × 4 轮）', len(toks) == 12, len(toks))
LANEBG = {67: '#E6E9EE', 159: '#E1EDF6', 251: '#F7E4DC'}
px_ok = all(dist(img.getpixel(dp(DOM['lanes'], float(x) + 6, float(y) + 6)), hexrgb('#F9EDCB')) <= 12 and f == '#F9EDCB' for x, y, f in toks)
ok('令牌像素：角内 = 令牌底色（全部实心）', px_ok)
lab = re.findall(r'<text x="([\d.]+)" y="([\d.]+)" font-size="13" font-weight="bold" fill="#4A3204" text-anchor="middle">([^<]*)</text>', svgs[DOM['lanes']])
lanes = {}
for x, y, s in lab: lanes.setdefault(int(float(y)) - 19, []).append((float(x), s))
L = {k: [s for _, s in sorted(v)] for k, v in lanes.items()}
ok('Root-local 四轮令牌全为“1 条”；两个历史臂逐轮为 1 / 2 / 3 / t 条且两臂相同', L.get(67) == ['1 条'] * 4 and L.get(159) == ['1 条', '2 条', '3 条', 't 条'] and L.get(251) == L.get(159), L)

# ③ 阶梯图
boxes = re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="32" rx="8"', svgs[DOM['ladder']])
rows = {}
for xs, ys, ws in boxes: rows.setdefault(float(ys), []).append((float(xs), float(xs) + float(ws)))
cnt = sorted(len(v) for v in rows.values())
ok('阶梯图三行阶段框数 = 2 / 4 / 3', cnt == [2, 3, 4], cnt)
gapmin = min(b[0] - a[1] for v in rows.values() for a, b in zip(sorted(v), sorted(v)[1:]))
ok('同行阶段框横向不重叠且间隙 ≥ 20', gapmin >= 20, round(gapmin, 1))
ok('阶梯图箭头 = 6 个（各行为阶段数减一：1 + 3 + 2）', svgs[DOM['ladder']].count('<polygon') == 6, svgs[DOM['ladder']].count('<polygon'))

# ④ 探针图
pb = sorted((float(a), float(a) + float(w)) for a, w in re.findall(r'<rect x="([\d.]+)" y="14" width="([\d.]+)" height="80"', svgs[DOM['probe']]))
ok('探针图框 = 5 个且全部在 viewBox 内', len(pb) == 5 and pb[0][0] >= 0 and pb[-1][1] <= 1460, pb)
g12 = pb[1][0] - pb[0][1]; g23 = pb[2][0] - pb[1][1]
ok('三个数据角色框两两间隙 ≥ 16', g12 >= 16 and g23 >= 16, (g12, g23))
ok('探针图箭头 = 2 个', svgs[DOM['probe']].count('<polygon') == 2, svgs[DOM['probe']].count('<polygon'))

# ⑤ 文本墨迹盒不越出 viewBox
vbs = [(float(w), float(h)) for w, h in re.findall(r'<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"', html)]
out = [b for b in chk['qa_extra_svgInkBoxes'] if b['l'] < 0 or b['t'] < 0 or b['r'] > vbs[b['svg']][0] or b['b'] > vbs[b['svg']][1]]
ok('SVG 文本墨迹盒不越出各自 viewBox（四边）', not out and len(vbs) == 5, out)

# ⑥ PDF 文本层数字记号
vis = re.sub(r'<style.*?</style>', '', html, flags=re.S); vis = re.sub(r'<[^>]+>', ' ', vis)
toks = sorted(set(re.findall(r'\d+(?:\.\d+)?%?', vis)), key=lambda s: (len(s), s))
pdf = re.sub(r'\s+', '', subprocess.run(['pdftotext', str(root / 'poster.pdf'), '-'], capture_output=True, text=True).stdout)
lost = [tk for tk in toks if tk not in pdf]
ok('PDF 文本层含海报全部数字记号（%d 个）' % len(toks), not lost, lost)
res['pass'] = res['fail'] == 0
print(json.dumps(res, ensure_ascii=False))
sys.exit(0 if res['pass'] else 1)

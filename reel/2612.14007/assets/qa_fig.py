#!/usr/bin/env python3
"""selection-035 · 2612.14007 海报专属实检（像素 + 几何）：读 poster.png（2×）与 assets/render-check.json。
SVG 顺序：0 分叉树（viewBox 1000×534，K = 1） ｜ 1 两条流车道图（viewBox 1000×160）。
  A 树：七层的底色与左边框——根 = 深蓝实底；日志 = 白底蓝框；三探查 = 浅蓝；选证条 = 浅橙；四原因 = 白底蓝框；三写入 = 浅橙橙框；检索 = 深蓝实底；
  B 树：三条横母线、全部竖连线与箭头落在预期坐标上，颜色都是连线蓝；
  C 树：任何连线采样点都不进入方框内部（连线只出现在方框之间）；
  D 车道图：两条流各三个框的底色与边框、两支箭头、读数瓦片的底色与数字颜色；
  E 实底框内相邻两行文字之间只有填充色（qa_svg_rows / qa_rows_all 按纸色计空白行，对实底框不适用，在此补量）；
  F 文本墨迹盒不出 viewBox；G 全部 SVG 文本有墨迹；H PDF 文本层记号。
Usage: python3 assets/qa_fig.py   （在 reel/2612.14007/ 下）
"""
import html, json, re, subprocess
from PIL import Image
W, H = 2000, 1385; S = 2
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def dist(c, ref): return abs(c[0] - ref[0]) + abs(c[1] - ref[1]) + abs(c[2] - ref[2])
def hx(c): return '#%02X%02X%02X' % c
PAPER, WHITE, INK, MUTED, RULE = rgb('#F6F8FB'), rgb('#FFFFFF'), rgb('#16202B'), rgb('#5A6876'), rgb('#C7D1DD')
BLUE, BLUEL, BLUEM = rgb('#1F4E8C'), rgb('#DCE8F6'), rgb('#5B82B4')
ORANGE, ORANGEL, ORANGED = rgb('#D9641E'), rgb('#FBE6D4'), rgb('#A8450A')
d = json.load(open('assets/render-check.json'))
im = Image.open('poster.png').convert('RGB'); px = im.load()
assert im.size == (W * S, H * S), im.size
geom = d['qa_extra_svgGeom']; assert len(geom) == 2, geom
def X(si, x): g = geom[si]; return int(round((g['left'] + g.get('ox', 0)) * S + x * g['scale'] * S))
def Y(si, y): g = geom[si]; return int(round((g['top'] + g.get('oy', 0)) * S + y * g['scale'] * S))
def pxat(si, x, y): return px[X(si, x), Y(si, y)]
res = []
def chk(name, ok, detail=''): res.append((name, bool(ok), detail))

# ---------- 树的几何（与 assets/build.py 的 svg_tree 一致，viewBox 单位） ----------
ROOT = (250, 6, 500, 40)
L1 = (70, 60, 860, 58)
PX = (13, 347, 681); CX = (166, 500, 834); PROBE = (146, 306, 80)
BAR = (13, 238, 974, 32)
CHX = (75, 294, 513, 732); CHIP = (298, 192, 34); CCX = (171, 390, 609, 828)
WR = ((75, 364, 192, 80), (294, 364, 192, 80), (513, 364, 411, 80))
RET = (13, 472, 974, 56)
FILLED = [(RET, BLUE), (BAR, ORANGEL)] + [((x, PROBE[0], PROBE[1], PROBE[2]), BLUEL) for x in PX] + [(w, ORANGEL) for w in WR]
# ---- A 底色与边框 ----
def inside(x, y, w, h, fx, fy):   # 取框内靠左下 / 左上、避开圆角与文字的取样点
    return (x + fx, y + fy)
def fill_ok(r, col, pt):
    return dist(pxat(0, *pt), col) <= 14
def border_dark(r, ymid):
    x, y, w, h = r; return dist(pxat(0, x, y + h * ymid), PAPER) >= 90   # 左边框：1.4 单位描边带抗锯齿，按“比纸底暗”判
chk('A 根 = 深蓝实底', fill_ok(ROOT, BLUE, inside(*ROOT, 8, 20)), {'px': hx(pxat(0, *inside(*ROOT, 8, 20)))})
chk('A 日志 = 白底 + 蓝框', fill_ok(L1, WHITE, inside(*L1, 7, 29)) and border_dark(L1, 0.5), {'fill': hx(pxat(0, *inside(*L1, 7, 0.5))), 'border': hx(pxat(0, L1[0], L1[1] + L1[3] / 2))})
for i, x in enumerate(PX):
    r = (x, PROBE[0], PROBE[1], PROBE[2]); pt = inside(*r, 6, 72)
    chk('A 探查 %d = 浅蓝 + 蓝框' % (i + 1), fill_ok(r, BLUEL, pt) and border_dark(r, 0.5), {'fill': hx(pxat(0, *pt)), 'border': hx(pxat(0, x, PROBE[0] + 40))})
pt = inside(*BAR, 20, 6)
chk('A 选证条 = 浅橙 + 橙框', dist(pxat(0, *pt), ORANGEL) <= 14 and dist(pxat(0, BAR[0] + 100, BAR[1]), ORANGE) <= 70, {'fill': hx(pxat(0, *pt)), 'top_border': hx(pxat(0, BAR[0] + 100, BAR[1]))})
for i, x in enumerate(CHX):
    r = (x, CHIP[0], CHIP[1], CHIP[2]); pt = inside(*r, 5, 17)
    chk('A 原因 %d = 白底 + 蓝框' % (i + 1), fill_ok(r, WHITE, pt) and border_dark(r, 0.5), {'fill': hx(pxat(0, *pt)), 'border': hx(pxat(0, x, CHIP[0] + 17))})
for i, w in enumerate(WR):
    pt = inside(*w, 7, 76)
    chk('A 写入 %d = 浅橙 + 橙框' % (i + 1), fill_ok(w, ORANGEL, pt) and dist(pxat(0, w[0] + 50, w[1]), ORANGE) <= 70, {'fill': hx(pxat(0, *pt)), 'top_border': hx(pxat(0, w[0] + 50, w[1]))})
chk('A 检索 = 深蓝实底', fill_ok(RET, BLUE, inside(*RET, 7, 50)), {'px': hx(pxat(0, *inside(*RET, 7, 50)))})
# ---- B 连线 ----
SEGS = [((500, 46), (500, 51)), ((500, 118), (500, 130)), ((166, 130), (834, 130)), ((500, 270), (500, 282)), ((171, 282), (828, 282)),
        ((171, 444), (171, 458)), ((390, 444), (390, 458)), ((718, 444), (718, 458)), ((171, 458), (718, 458)), ((500, 458), (500, 463))]
SEGS += [((cx, 130), (cx, 137)) for cx in CX] + [((cx, 226), (cx, 232.6)) for cx in CX]
SEGS += [((cx, 282), (cx, 289)) for cx in CCX] + [((cx, 332), (cx, 355)) for cx in CCX]
bad = []
for (x1, y1), (x2, y2) in SEGS:
    n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5))
    for k in range(1, n):      # 不取两端：线端平头带抗锯齿
        x = x1 + (x2 - x1) * k / n; y = y1 + (y2 - y1) * k / n
        if dist(pxat(0, x, y), BLUEM) > 90: bad.append(((round(x, 1), round(y, 1)), hx(pxat(0, x, y)))); break
chk('B 24 段连线（3 条母线 + 21 条竖线）逐段取样为连线蓝（不取端点）', not bad, {'segments': len(SEGS), 'bad': bad})
HEADS = [(500, 57), (166, 143), (500, 143), (834, 143), (166, 236), (500, 236), (834, 236), (171, 295.5), (390, 295.5), (609, 295.5), (828, 295.5),
         (171, 361), (390, 361), (609, 361), (828, 361), (500, 469)]
bh = [(x, y, hx(pxat(0, x, y))) for x, y in HEADS if dist(pxat(0, x, y), BLUEM) > 90]
chk('B 16 个箭头头部', not bh, {'heads': len(HEADS), 'bad': bh})
# ---- C 连线不进方框 ----
RECTS = [ROOT, L1, BAR, RET] + [(x, PROBE[0], PROBE[1], PROBE[2]) for x in PX] + [(x, CHIP[0], CHIP[1], CHIP[2]) for x in CHX] + list(WR)
viol = []
for (x1, y1), (x2, y2) in SEGS:
    n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 * 2))
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n; y = y1 + (y2 - y1) * k / n
        for r in RECTS:
            if r[0] + 1.5 < x < r[0] + r[2] - 1.5 and r[1] + 1.5 < y < r[1] + r[3] - 1.5: viol.append(((round(x, 1), round(y, 1)), r)); break
chk('C 连线不进入任何方框内部', not viol, {'rects': len(RECTS), 'violations': viol[:5]})
# ---- D 车道图 ----
LANE = [(4, WHITE, BLUEM, WHITE, RULE, MUTED, '0.8842'), (86, WHITE, BLUE, BLUE, BLUE, WHITE, '0.9192')]   # 车道 B 顶沿 86（与 build.py 一致）
for li, (top, bfill, bstroke, tfill, tstroke, tcol, num) in enumerate(LANE):
    ok = all(dist(pxat(1, x + 7, top + 62), bfill) <= 14 and dist(pxat(1, x, top + 35), bstroke) <= 70 for x in (170, 500))
    chk('D 车道 %d 两个步骤框底色 / 左边框' % (li + 1), ok, {'fill': hx(pxat(1, 177, top + 62)), 'border': hx(pxat(1, 170, top + 35)), 'border2': hx(pxat(1, 500, top + 35))})
    ok = dist(pxat(1, 480, top + 35), BLUEM) <= 90 and dist(pxat(1, 497, top + 35), BLUEM) <= 90 and dist(pxat(1, 810, top + 35), BLUEM) <= 90 and dist(pxat(1, 827, top + 35), BLUEM) <= 90
    chk('D 车道 %d 两支箭头（线 + 头）' % (li + 1), ok, {'a1': hx(pxat(1, 480, top + 35)), 'a1h': hx(pxat(1, 497, top + 35)), 'a2': hx(pxat(1, 810, top + 35)), 'a2h': hx(pxat(1, 827, top + 35))})
    chk('D 车道 %d 读数瓦片底色' % (li + 1), dist(pxat(1, 837, top + 62), tfill) <= 14, {'px': hx(pxat(1, 837, top + 62))})
    # 数字颜色：瓦片内、数字墨迹盒附近，接近数字色的像素数
    x0, x1_, y0, y1_ = X(1, 870), X(1, 960), Y(1, top + 18), Y(1, top + 42)
    cnt = sum(1 for yy in range(y0, y1_) for xx in range(x0, x1_) if dist(px[xx, yy], tcol) <= 40)
    chk('D 车道 %d 读数数字颜色像素 ≥ 300' % (li + 1), cnt >= 300, {'px': cnt, 'color': hx(tcol)})
# ---- E 实底框内相邻两行之间只有填充色 ----
boxes = d['qa_extra_svgInkBoxes']
def fill_of(si, b):
    for r, col in (FILLED if si == 0 else []): 
        if r[0] <= b['l'] and b['r'] <= r[0] + r[2] and r[1] <= b['t'] and b['b'] <= r[1] + r[3]: return r, col
    if si == 1:
        for top, bfill, bstroke, tfill, tstroke, tcol, num in LANE:
            r = (830, top, 170, 70)
            if r[0] <= b['l'] and b['r'] <= r[0] + r[2] and r[1] <= b['t'] and b['b'] <= r[1] + r[3]: return r, tfill
            r = (500, top, 300, 70)
            if r[0] <= b['l'] and b['r'] <= r[0] + r[2] and r[1] <= b['t'] and b['b'] <= r[1] + r[3]: return r, bfill
    return None
pairs = 0; eb = []
for si in (0, 1):
    tb = [b for b in boxes if b['svg'] == si]
    for a in tb:
        fa = fill_of(si, a)
        if not fa: continue
        for b in tb:
            if b is a or min(a['r'], b['r']) - max(a['l'], b['l']) < 4 or not (a['b'] <= b['t']): continue
            if any(c is not a and c is not b and a['b'] <= c['t'] and c['b'] <= b['t'] and min(a['r'], c['r']) - max(a['l'], c['l']) >= 4 and fill_of(si, c) == fa for c in tb): continue   # 只取紧邻的一对
            fb = fill_of(si, b)
            if fb != fa: continue
            pairs += 1
            l, r = max(a['l'], b['l']), min(a['r'], b['r']); t, bt = a['b'], b['t']
            G = 3   # 两端各让 3 个设备行（约 1.2 viewBox 单位）给墨迹盒外沿的抗锯齿
            off = [hx(px[xx, yy]) for yy in range(Y(si, t) + G, Y(si, bt) - G) for xx in range(X(si, l), X(si, r), 2) if dist(px[xx, yy], fa[1]) > 24]
            rows = max(0, Y(si, bt) - Y(si, t) - 2 * G)
            chk('E 实底框内两行之间只有填充色（svg %d：%s ｜ %s）' % (si, a['txt'][:10], b['txt'][:8]), not off and rows >= 2, {'device_rows': rows, 'fill': hx(fa[1]), 'off_fill_px_sample': off[:4]})
chk('E 至少量到 12 对实底框内紧邻行（应为 15：三探查 6 + 三写入 6 + 检索 1 + 瓦片 2）', pairs >= 12, {'pairs': pairs})
# ---- F / G ----
VB = {0: (1000, 534), 1: (1000, 160)}
out = [b for b in boxes if b['l'] < -0.5 or b['t'] < -0.5 or b['r'] > VB[b['svg']][0] + 0.5 or b['b'] > VB[b['svg']][1] + 0.5]
chk('F SVG 文本墨迹盒不出 viewBox', not out, {'boxes': len(boxes), 'out': out})
nb = []
for b in boxes:
    l, t, r, bt = X(b['svg'], b['l']) - 2, Y(b['svg'], b['t']) - 2, X(b['svg'], b['r']) + 2, Y(b['svg'], b['b']) + 2
    if not any(dist(px[x, y], PAPER) > 80 and dist(px[x, y], WHITE) > 80 for y in range(max(t, 0), min(bt, im.height - 1) + 1) for x in range(max(l, 0), min(r, im.width - 1) + 1, 2)): nb.append(b['txt'])
chk('G SVG 文本全部有墨迹', not nb, {'texts': len(boxes), 'without': nb})
# ---- H PDF 文本层 ----
txt = subprocess.run(['pdftotext', 'poster.pdf', '-'], capture_output=True, text=True).stdout
bb = subprocess.run(['pdftotext', '-bbox-layout', 'poster.pdf', '-'], capture_output=True, text=True).stdout
words = [(float(a), float(b), html.unescape(w)) for a, b, w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+"[^>]*>([^<]*)</word>', bb)]
lines = {}
for xmin, ymin, w in words: lines.setdefault(round(ymin), []).append((xmin, w))
vis = [''.join(w for _, w in sorted(v)) for v in lines.values()]
flat = re.sub(r'\s+', '', '\n'.join(vis))
tok = ['0.9192', '0.8842', 'macro-F1', '12个假设（半对半错）', '4档算力预算', '2个性能指标', '8个任务', 'GTPOSS120B', 'Qwen3.5397B', 'DeepSeek-v4-pro',
       '4个数据集', '5个种子', 'Figure3', 'Tables1–2', 'FNLR', 'FNF1', 'CPG', 'HYP', 'HNS', 'CPT', 'MSN', 'LE', 'CA', 'CW', 'FR', 'Remark1',
       'ADeconfoundedMemoryMechanismforMachineLearningEngineerAgentSystems', '2612.14007v1', 'AIDE+DEC-MEM', '原版AIDE']
tok[7] = 'GPTOSS120B'
miss = [t for t in tok if t not in flat]
chk('H PDF 文本层含海报数字记号', not miss, {'tokens': len(tok), 'missing': miss, 'visual_lines': len(vis), 'words': len(words), 'cjk': sum(1 for c in txt if '\u4e00' <= c <= '\u9fff')})
json.dump({'results': [{'check': n, 'ok': o, 'detail': dt} for n, o, dt in res]}, open('assets/qa_fig.json', 'w'), ensure_ascii=False, indent=1)
bad = [(n, dt) for n, o, dt in res if not o]
print({'checks': len(res), 'passed': len(res) - len(bad), 'failed': len(bad), 'bad': bad})

#!/usr/bin/env python3
"""selection-030 追加审计（像素）：按 assets/render-check.json 的 SVG 几何把 viewBox 坐标映射到 2× poster.png，
(a) 箭头线段 / 箭头尖端 / 分段底色处是否确有对应颜色的像素；(b) 小图（svg 1）相邻文本行之间的空带是否只有卡片底色（无杂散墨迹）。
Usage: python3 qa_svg_shapes.py <css_width>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path('.').resolve(); W = int(sys.argv[1])
d = json.load(open(reel / 'assets' / 'render-check.json'))
im = Image.open(reel / 'poster.png').convert('RGB'); s = im.width / W; px = im.load()
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
def P(si, x, y):
    g = geom[si]; sc = g['scale'] * s
    return int((g['left'] + g.get('ox', 0)) * s + x * sc), int((g['top'] + g.get('oy', 0)) * s + y * sc)
def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def dist(a, b): return sum(abs(a[i] - b[i]) for i in range(3))
def near(x, y, col, tol=60):
    """ 3×3 邻域内是否有接近 col 的像素 """
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dist(px[x + dx, y + dy], col) <= tol: return True
    return False
out = {}
# (a) 箭头：line A 珊瑚色 (1152,74)->(1360.1,189.6)，line B 薄荷色 (1152,194)->(1360.1,78.4)；尖端 (1368,194)/(1368,74)
Coral, Mint, Gold = hexrgb('#f08a6e'), hexrgb('#6fd3a8'), hexrgb('#f0b860')
res = {}
for name, (x1, y1, x2, y2), col in (('arrowA_coral', (1152, 74, 1360.1, 189.6), Coral), ('arrowB_mint', (1152, 194, 1360.1, 78.4), Mint)):
    miss = 0; n = 24
    for k in range(1, n):
        t = k / n; X, Y = P(0, x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
        if not near(X, Y, col): miss += 1
    tipx, tipy = P(0, x2 + 5, y2 + (2 if name == 'arrowA_coral' else -2))
    res[name] = {'samples': n - 1, 'samples_missing_colour': miss, 'tip_has_colour': near(tipx, tipy, col)}
# 描边取样点落在描边中心线上（矩形边）：自改提示段左边 x=576 / 上边 y=246；第 1 名方框上边 y=56（x=1000 / 1520）
for name, (x, y), col in (('seg_self_gold_left_edge', (576, 260), Gold), ('seg_self_gold_top_edge', (618, 246), Gold), ('seg_self_gold2_left_edge', (576, 298), Gold), ('rank1_codevolve_coral_box_top_edge', (1000, 56), Coral), ('rank1_pg_mint_box_top_edge', (1520, 56), Mint)):
    X, Y = P(0, x, y); res[name] = near(X, Y, col, tol=60)
out['shapes'] = res
# (b) 小图行间空带：只允许卡片底色
g = geom[1]; X0, Y0 = P(1, 200, 20); card = px[X0, Y0]
bands = [('title->row1', 0, 62, 15.5, 22.5), ('row1->row2', 0, 62, 36.5, 41.5), ('row2->row3', 74, 162, 55.5, 57.5)]
bad = []
for name, xa, xb, ya, yb in bands:
    stray = 0; tot = 0
    y = ya
    while y <= yb:
        x = xa
        while x <= xb:
            X, Y = P(1, x, y); tot += 1
            if dist(px[X, Y], card) > 12: stray += 1
            x += 0.5
        y += 0.5
    bad.append({'band': name, 'px': tot, 'stray': stray})
out['mini_gap_bands'] = {'card_bg_rgb': card, 'bands': bad, 'all_clean': all(b['stray'] == 0 for b in bad)}
# 小图条形：1,000 条长 48、3,000 条长 144（2× 后 96 / 284~288 设备像素）：沿条中线数金色像素长度
def blend(top, base, a): return tuple(a * top[i] + (1 - a) * base[i] for i in range(3))
def run_len(x_start, y, col, tol=40):
    X, Y = P(1, x_start, y); n = 0
    while X + n < im.width and dist(px[X + n, Y], col) <= tol: n += 1
    return n
c1, c2 = blend(Gold, card, .55), blend(Gold, card, .95)
out['mini_bar_lengths_device_px'] = {'bar_1000_from_x78': run_len(78, 30, c1), 'bar_3000_from_x78': run_len(78, 49, c2), 'expected_ratio_3x': round(run_len(78, 49, c2) / max(1, run_len(78, 30, c1)), 2)}
print(json.dumps(out, ensure_ascii=False))

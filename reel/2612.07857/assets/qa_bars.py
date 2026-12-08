#!/usr/bin/env python3
"""selection-032 追加审计（像素）：2612.07857 ③ 图六条比值条的长度、④ 图三条代际条与最终条的高度、① 图四条箭头。
按 assets/render-check.json 的 svg 几何把 viewBox 坐标映射到 2× poster.png；条 = "非面板底色"的连续像素。
Usage: python3 qa_bars.py <css_width>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path('.').resolve(); W = int(sys.argv[1])
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load(); w, h = im.size
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
def P(si, x, y):
    g = geom[si]; sc = g['scale']*s
    return int((g['left']+g.get('ox',0))*s + x*sc), int((g['top']+g.get('oy',0))*s + y*sc)
def dist(a, b): return sum(abs(a[i]-b[i]) for i in range(3))
panel = (44, 32, 52)
def run_x(si, x0, y, thr=40):
    X, Y = P(si, x0, y); n = 0
    while X + n < w and dist(px[X+n, Y], panel) > thr: n += 1
    return n
def run_y(si, x, y0, thr=40):
    X, Y = P(si, x, y0); n = 0
    while Y - n >= 0 and dist(px[X, Y-n], panel) > thr: n += 1
    return n
ratios = [1.8, 1.9, 1.7, 1.8, 2.3, 3.2]
exp = [70*r for r in ratios]
got = [run_x(2, 151, 28 + i*26 + 9) for i in range(6)]
gen_exp = [90*p/100 for p in (59, 74, 79, 100)]
gen_got = [run_y(3, 250 + i*80 + 15, 189) for i in range(3)] + [run_y(3, 800, 189)]
lilac = (201, 184, 255)
def near(x, y, col, tol=60):
    X, Y = P(0, x, y)
    return any(dist(px[X+dx, Y+dy], col) <= tol for dx in (-1,0,1) for dy in (-1,0,1))
arrows = [near(187, 67, lilac), near(389, 67, lilac), near(593, 67, lilac), near(795, 67, lilac)]
print(json.dumps({'ratio_bar_px': got, 'ratio_bar_expected_viewBox': exp, 'ratio_bar_ratio_to_expected': [round(g/(e*geom[2]['scale']*s), 3) for g, e in zip(got, exp)],
  'gen_bar_px': gen_got, 'gen_bar_expected_viewBox': gen_exp, 'gen_bar_ratio_to_expected': [round(g/(e*geom[3]['scale']*s), 3) for g, e in zip(gen_got, gen_exp)],
  'clinic_arrows': arrows}, ensure_ascii=False))

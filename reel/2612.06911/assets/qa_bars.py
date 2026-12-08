#!/usr/bin/env python3
"""selection-032 追加审计（像素）：2612.06911 ③ 图的两条 TSR 条与斜线"幸运成功"段、① 图的箭头。
按 assets/render-check.json 的 svg 1 几何把 viewBox 坐标映射到 2× poster.png。
Usage: python3 qa_bars.py <css_width>
"""
import sys, json, pathlib
from PIL import Image
reel = pathlib.Path('.').resolve(); W = int(sys.argv[1])
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / W; px = im.load()
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
def P(si, x, y):
    g = geom[si]; sc = g['scale']*s
    return int((g['left']+g.get('ox',0))*s + x*sc), int((g['top']+g.get('oy',0))*s + y*sc)
def dist(a, b): return sum(abs(a[i]-b[i]) for i in range(3))
card = (255, 253, 246)
# 条的底是灰色轨道 rect (#e9e1cb)，teal 以 .55 叠在其上
track = (233, 225, 203)
teal = tuple(round(.55*c + .45*k) for c, k in zip((31,111,107), track))
def run_len(si, x_start, y, col, tol=36):
    X, Y = P(si, x_start, y); n = 0
    while X + n < im.width and dist(px[X+n, Y], col) <= tol: n += 1
    return n
# 起点放在圆角 (rx=4) 之后，沿条中线向右数连续 teal 像素；条长 = 起点偏移 + 连续段
# 取样线避开条内的白色标签（基线 83 / 149）：取条上部 y=65 / y=131
b1 = 8 + run_len(1, 8, 65, teal)
# 空白条 = teal 段 + 实斜线段（接受 teal 或实斜线色）
def run_len2(si, x_start, y, cols, tol=40):
    X, Y = P(si, x_start, y); n = 0
    while X + n < im.width and any(dist(px[X+n, Y], c) <= tol for c in cols): n += 1
    return n
hatch_pre = tuple(round(.85*c + .15*k) for c, k in zip((181,71,42), teal))
# 斜线段有抗锯齿混色，改为数"非轨道灰"（与轨道色差 > 60）的连续像素
def run_not(si, x_start, y, base, thr=60):
    X, Y = P(si, x_start, y); n = 0
    while X + n < im.width and dist(px[X+n, Y], base) > thr: n += 1
    return n
b2 = 8 + run_not(1, 8, 131, track)
# hatch: rust (181,71,42) at .85 over teal
hatch = tuple(round(.85*c + .15*k) for c, k in zip((181,71,42), teal))
def count_col(si, x0, x1, y0, y1, col, tol=40):
    cnt = 0; tot = 0
    X0, Y0 = P(si, x0, y0); X1, Y1 = P(si, x1, y1)
    for y in range(Y0, Y1+1):
        for x in range(X0, X1+1):
            tot += 1
            if dist(px[x, y], col) <= tol: cnt += 1
    return cnt, tot
hs, hst = count_col(1, 328, 402, 130, 156, hatch)
# faint hatch: rust at .4 over teal
faint = tuple(round(.4*c + .6*k) for c, k in zip((181,71,42), teal))
# 淡斜线段落在灰色轨道上（teal 条止于 405.9）：数"更接近淡斜线色（rust .4 叠轨道）而非轨道"的像素
faint_t = tuple(round(.4*c + .6*k) for c, k in zip((181,71,42), track))
X0, Y0 = P(1, 410, 130); X1, Y1 = P(1, 484, 156); fs_ = 0; fst = 0
for y in range(Y0, Y1+1):
    for x in range(X0, X1+1):
        fst += 1
        if dist(px[x, y], faint_t) < dist(px[x, y], track): fs_ += 1
# arrows in svg 0: slate (77,90,107)
slate = (77, 90, 107)
def near(x, y, col, tol=60):
    X, Y = P(0, x, y)
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            if dist(px[X+dx, Y+dy], col) <= tol: return True
    return False
arrows = {'a1_mid': near(318, 52, slate), 'a1_tip': near(339, 52, slate), 'a2_mid': near(690, 52, slate), 'a2_tip': near(711, 52, slate)}
print(json.dumps({'bar_intact_px': b1, 'bar_blank_px': b2, 'ratio': round(b2/max(1,b1), 4), 'expected_45.1_over_64.4': round(45.1/64.4, 4),
  'hatch_solid_px': hs, 'hatch_solid_total': hst, 'hatch_faint_px': fs_, 'hatch_faint_total': fst, 'arrows': arrows}, ensure_ascii=False))

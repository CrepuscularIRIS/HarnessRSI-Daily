#!/usr/bin/env python3
"""selection-033 追加审计（像素几何）：2612.08318 ②a 留出通过数竖条与无技能地板线、②b 错误规则移除分段条与分钟横条。
(a) poster.html 里每个 SVG 实心矩形（≥8×8）：映射到 2× PNG 后沿中心竖线 / 横线找同色连续段，四沿与矩形边相差 ≤3 设备px；
(b) 比例：②a 条高 = 10 px × 通过数、②b 分段宽 = 482 px × 次数 / 合计、分钟条长 = 10 px × 分钟（误差 ≤0.5 viewBox px）；
(c) 地板虚线所在设备行有青色像素（≥30% 的列）、上下 4 设备行无；每根竖条最高同色像素行低于地板线 ≥6 设备px；
(d) 条内数值标签的墨迹盒落在条内且四边余量 ≥4 px；地板标签墨迹盒不与任何条、地板线相交。
Usage: python3 qa_bars.py   （在 reel/<pid>/ 下）
"""
import sys, re, json, pathlib
from PIL import Image
reel = pathlib.Path('.').resolve()
html = (reel/'poster.html').read_text(encoding='utf-8')
svgs = re.findall(r'<svg.*?</svg>', html, flags=re.S)
d = json.load(open(reel/'assets'/'render-check.json'))
im = Image.open(reel/'poster.png').convert('RGB'); s = im.width / d['width']; px = im.load(); w, h = im.size
geom = {g['svg']: g for g in d['qa_extra_svgGeom']}
def hexrgb(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def dst(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1]) + abs(a[2]-b[2])
def dev(si, x, y):
    g = geom[si]; sc = g['scale']*s
    return (g['left']+g.get('ox',0))*s + x*sc, (g['top']+g.get('oy',0))*s + y*sc
def rects(si):
    out = []
    for m in re.finditer(r'<rect ([^>]+?)/>', svgs[si]):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        if a.get('fill', 'none') in ('none',) or a['fill'].startswith('rgba'): continue
        r = {k: float(a[k]) for k in ('x', 'y', 'width', 'height')}; r['fill'] = hexrgb(a['fill']); out.append(r)
    return out
rep = {'edge_bad': [], 'proportion_bad': [], 'floor': {}, 'label_margin_bad': [], 'rects': 0}
def edge_check(si, r):
    # 竖条：中心竖线会穿过条内白色数值标签，改用距左边 6 设备px 的列量上 / 下沿；横条：中心横线会穿过条内标签，改用距上边 4 设备px 的行量左 / 右沿
    L, T = dev(si, r['x'], r['y']); R, B = dev(si, r['x']+r['width'], r['y']+r['height'])
    col = r['fill']
    if r['height'] >= r['width']:
        cx, cy = int(L + 6), int((T + B) / 2)
    else:
        cx, cy = int((L + R) / 2), int(T + 4)
    def run(dx, dy):
        x, y = cx, cy; n = 0
        while 0 <= x < w and 0 <= y < h and dst(px[x, y], col) <= 48: x += dx; y += dy; n += 1
        return n
    up, dn, lf, rt = run(0, -1)-1, run(0, 1)-1, run(-1, 0)-1, run(1, 0)-1
    got = (cy-up, cy+dn, cx-lf, cx+rt); exp = (T, B, L, R)
    diffs = [abs(round(g-e, 1)) for g, e in zip(got, exp)]
    if max(diffs) > 3: rep['edge_bad'].append({'svg': si, 'rect': [r['x'], r['y'], r['width'], r['height']], 'edge_diff_device_px': diffs})
R1, R2 = rects(1), rects(2); rep['rects'] = len(R1) + len(R2)
for r in R1 + R2:
    if r['width'] >= 8 and r['height'] >= 8: edge_check(1 if r in R1 else 2, r)
vbars = sorted([r for r in R1 if abs(r['width'] - 88) < 0.01], key=lambda r: r['x'])
for r, v in zip(vbars, [28, 25, 16, 16, 16]):
    if abs(r['height'] - 10*v) > 0.5 or abs(r['y'] + r['height'] - 372) > 0.5: rep['proportion_bad'].append({'bar': r, 'v': v})
segs = sorted([r for r in R2 if abs(r['height'] - 26) < 0.01], key=lambda r: (r['y'], r['x']))
for y, parts in ((36, [19, 1]), (84, [10, 10]), (132, [2, 4, 4])):
    row = [r for r in segs if abs(r['y'] - y) < 0.01]; total = sum(parts); x = 178.0
    for r, n in zip(row, parts):
        if abs(r['width'] - 482*n/total) > 0.5 or abs(r['x'] - x) > 0.5: rep['proportion_bad'].append({'seg': r, 'n': n, 'total': total})
        x += r['width']
    if abs(sum(r['width'] for r in row) - 482) > 0.5 or len(row) != len(parts): rep['proportion_bad'].append({'row_y': y, 'widths': [r['width'] for r in row]})
mins = sorted([r for r in R2 if abs(r['height'] - 12) < 0.01], key=lambda r: r['y'])
for r, v in zip(mins, [28.1, 24.5, 11.1, 5.7, 1.9]):
    if abs(r['width'] - 10*v) > 0.5: rep['proportion_bad'].append({'min_bar': r, 'v': v})
if len(mins) != 5 or len(vbars) != 5: rep['proportion_bad'].append({'count': [len(vbars), len(mins)]})
# (c) floor line
TEAL = hexrgb('#0B6E62'); fl = re.search(r'<line x1="56" y1="([\d.]+)" x2="665" y2="([\d.]+)" stroke="#0B6E62"[^>]*stroke-dasharray', svgs[1])
fy = float(fl.group(1)); _, FY = dev(1, 0, fy); FY = int(round(FY)); XL, _ = dev(1, 56, 0); XR, _ = dev(1, 665, 0)
on = sum(1 for x in range(int(XL), int(XR)) if any(dst(px[x, y], TEAL) <= 48 for y in (FY-1, FY, FY+1))) / (int(XR) - int(XL))
near = sum(1 for x in range(int(XL), int(XR), 2) for y in (FY-5, FY-4, FY-3, FY+3, FY+4, FY+5) if dst(px[x, y], TEAL) <= 48)
tops = []
SVG_T = dev(1, 0, 0)[1]
for r in vbars:
    L, _ = dev(1, r['x'], 0); R, _ = dev(1, r['x'] + r['width'], 0); cx = int((L + R) / 2)
    above = sum(1 for y in range(int(SVG_T), FY-3) for x in range(int(L), int(R), 2) if dst(px[x, y], r['fill']) <= 48)
    y = FY + 3
    while y < h and dst(px[cx, y], r['fill']) > 48: y += 1
    tops.append(y - FY)
    if above: rep['proportion_bad'].append({'bar_color_px_above_floor': above, 'bar': [r['x'], r['y']]})
rep['floor'] = {'dashed_share': round(on, 2), 'teal_px_within_3_to_5_rows': near, 'bar_tops_below_floor_device_px': tops}
if on < 0.3 or near or min(tops) < 6: rep['proportion_bad'].append({'floor': rep['floor']})
# (d) labels inside bars / floor label clear
for b in d['qa_extra_svgInkBoxes']:
    if b['svg'] != 1: continue
    hit = [r for r in vbars if b['l'] > r['x'] and b['r'] < r['x'] + r['width'] and b['t'] > r['y'] and b['b'] < r['y'] + r['height']]
    if hit:
        r = hit[0]; m = min(b['l'] - r['x'], b['t'] - r['y'], r['x'] + r['width'] - b['r'], r['y'] + r['height'] - b['b'])
        if m < 4: rep['label_margin_bad'].append({'txt': b['txt'], 'margin': round(m, 1)})
    elif b['r'] - b['l'] > 150 and b['b'] < fy:
        m = min(fy - b['b'], min(r['y'] for r in vbars) - b['b'])
        rep['floor']['label_gap_px'] = round(m, 1)
        if m < 4: rep['label_margin_bad'].append({'txt': b['txt'], 'floor_label_gap': round(m, 1)})
rep['proportion_bad'] = [{'k': str(k)[:120]} for k in rep['proportion_bad']]
print(json.dumps(rep, ensure_ascii=False))
#!/usr/bin/env python3
"""selection-035 · SVG 生成与静态几何自检（三张海报共用）。与 assets/render_poster.js 的审计同口径，取保守盒：
em 盒高按 1.25·字号上伸 + 0.4·字号下伸（实测 getBBox 为 1.13–1.20 / 0.26–0.32），宽度用 Noto Sans CJK SC 的推进宽度（粗体 ×1.06）。
lint 项：文本出 viewBox · 文本 em 盒互叠 · 文本压圆点 · 线 / 折线穿文本 em 盒 · 箭头多边形压文本墨迹盒 · 文本在方框内的四边余量 · 着色矩形压文本。
由各 reel/<pid>/assets/build.py 导入：from svgkit import Svg
"""
import sys
from PIL import ImageFont
_F = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', 200, index=2)
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def tw(s, fs, bold): return _F.getlength(s) / 200.0 * fs * (1.06 if bold else 1.025) + 1.2

class Svg:
    def __init__(self, w, h, ff='font-family="PosterCN, Noto Sans CJK SC, sans-serif"'):
        self.w, self.h, self.ff, self.o = w, h, ff, []
        self.T, self.C, self.S, self.P, self.R = [], [], [], [], []
    def text(self, x, y, s, fs, fill, anchor='start', bold=False):
        w = tw(s, fs, bold)
        if anchor == 'start': l = x - 0.6; r = l + w
        elif anchor == 'end': r = x + 0.6; l = r - w
        else: l = x - w / 2; r = x + w / 2
        self.T.append(dict(s=s, l=l, r=r, t=y - 1.25 * fs, b=y + 0.4 * fs, fs=fs, x=x, y=y, anchor=anchor))
        wt = ' font-weight="bold"' if bold else ''
        an = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
        self.o.append('<text x="%s" y="%s" font-size="%s"%s fill="%s"%s>%s</text>' % (x, y, fs, wt, fill, an, esc(s)))
    def rect(self, x, y, w, h, fill, stroke='none', sw=1, rx=0, extra=''):
        self.R.append(dict(x=x, y=y, w=w, h=h, bg=str(fill).lower() in ('none', '#ffffff', '#fff')))
        self.o.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, rx, fill, stroke, sw, extra))
    def line(self, x1, y1, x2, y2, stroke, sw=1, extra=''):
        self.S.append([(x1, y1), (x2, y2)])
        self.o.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, sw, extra))
    def polyline(self, pts, stroke, sw=1, extra=''):
        self.S += [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        self.o.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (' '.join('%s,%s' % p for p in pts), stroke, sw, extra))
    def circle(self, cx, cy, r, fill, stroke='none', sw=1):
        self.C.append((cx, cy, r))
        self.o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (cx, cy, r, fill, stroke, sw))
    def polygon(self, pts, fill):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.P.append((min(xs), min(ys), max(xs), max(ys)))
        self.o.append('<polygon points="%s" fill="%s"/>' % (' '.join('%s,%s' % p for p in pts), fill))
    def lint(self):
        bad = []
        for t in self.T:
            if t['l'] < 0 or t['t'] < 0 or t['r'] > self.w or t['b'] > self.h: bad.append(('text-out-of-viewBox', t['s']))
        for i, a in enumerate(self.T):
            for b in self.T[i + 1:]:
                ix = min(a['r'], b['r']) - max(a['l'], b['l']); iy = min(a['b'], b['b']) - max(a['t'], b['t'])
                if ix > -1 and iy > -1: bad.append(('text-text', a['s'], b['s'], round(ix, 1), round(iy, 1)))
            for cx, cy, r in self.C:
                nx = max(a['l'], min(cx, a['r'])); ny = max(a['t'], min(cy, a['b']))
                if (nx - cx) ** 2 + (ny - cy) ** 2 < (r + 1) ** 2: bad.append(('text-circle', a['s']))
            for (x1, y1), (x2, y2) in self.S:
                n = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 * 2))
                for k in range(n + 1):
                    x = x1 + (x2 - x1) * k / n; y = y1 + (y2 - y1) * k / n
                    if x > a['l'] - 0.5 and x < a['r'] + 0.5 and y > a['t'] - 0.5 and y < a['b'] + 0.5:
                        bad.append(('line-through-text', a['s'], (x1, y1, x2, y2))); break
            il, ir = a['l'] + 0.1 * a['fs'], a['r'] - 0.1 * a['fs']; it, ib = a['y'] - 1.05 * a['fs'], a['y'] + 0.25 * a['fs']
            for x0, y0, x1, y1 in self.P:
                if min(x1, ir) - max(x0, il) > -0.5 and min(y1, ib) - max(y0, it) > -0.5: bad.append(('polygon-text', a['s']))
            for rc in self.R:
                cx, cy = (a['l'] + a['r']) / 2, a['y'] - 0.42 * a['fs']
                x1, y1 = rc['x'] + rc['w'], rc['y'] + rc['h']
                if rc['x'] < cx < x1 and rc['y'] < cy < y1:
                    m = min(a['l'] - rc['x'], x1 - a['r'], a['t'] - rc['y'], y1 - a['b'])
                    if m < 5: bad.append(('text-in-rect-margin', a['s'], round(m, 1)))
                elif (not rc['bg']) and min(x1, a['r']) - max(rc['x'], a['l']) > 0 and min(y1, a['b']) - max(rc['y'], a['t']) > 0:
                    bad.append(('rect-over-text', a['s']))
        return bad
    def html(self):
        return '<svg class="chart" viewBox="0 0 %s %s" xmlns="http://www.w3.org/2000/svg" %s>%s</svg>' % (self.w, self.h, self.ff, ''.join(self.o))

def lint_all(svgs):
    bad = {k: v.lint() for k, v in svgs.items()}
    bad = {k: v for k, v in bad.items() if v}
    if bad:
        print({'lint': 'FAIL', 'issues': bad}); sys.exit(1)
    return {'lint': 'ok', 'svg_texts': {k: len(v.T) for k, v in svgs.items()}}

// selection-028 渲染脚本（通用版，沿用 026 工具链）：从 poster.html 的 @page 读画布尺寸，渲染 PNG/PDF 并写程序化审计
// qa-geo 溢出/越界 · qa-extra 叶文本裁切 / 逐片段重叠 / overflow:hidden 祖先压缩 / SVG 内部几何（字体度量盒 + 墨迹盒）/ 字体
// 用法: node assets/render_poster.js （在 reel/<pid>/ 下）
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForTimeout(600);
  await page.waitForFunction("document.fonts.status === 'loaded'");
  await page.waitForTimeout(600);
  const audit = await page.evaluate((dim) => {
    const W = dim.W, H = dim.H;
    const overflow = [], clipped = [], texts = [];
    const rotOf = t => { const tr = t.getAttribute('transform') || ''; const m = tr.match(/rotate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+))?/); return m ? { a: +m[1], cx: m[2] !== undefined ? +m[2] : 0, cy: m[3] !== undefined ? +m[3] : 0 } : null; };
    const rotBox = (b, r) => { if (!r) return b; const th = r.a * Math.PI / 180, c = Math.cos(th), s = Math.sin(th); const pts = [[b.l, b.t], [b.r, b.t], [b.l, b.b], [b.r, b.b]].map(([x, y]) => { const dx = x - r.cx, dy = y - r.cy; return [r.cx + dx * c - dy * s, r.cy + dx * s + dy * c]; }); const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); return { l: Math.min(...xs), r: Math.max(...xs), t: Math.min(...ys), b: Math.max(...ys) }; };
    const leafText = el => el.children.length === 0 && el.textContent.trim().length > 0;
    document.querySelectorAll('main *').forEach(el => {
      if (!el.getClientRects().length) return;
      if (el.tagName.toLowerCase() === 'svg' || el.closest('svg')) return;
      const r = el.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) return;
      const name = el.tagName + '.' + String(el.className || '');
      if (r.bottom > H + 0.5 || r.right > W + 0.5 || r.left < -0.5 || r.top < -0.5) overflow.push({ el: name, l: +r.left.toFixed(1), t: +r.top.toFixed(1), r: +r.right.toFixed(1), b: +r.bottom.toFixed(1) });
      if (leafText(el)) {
        const cs = getComputedStyle(el);
        if ((el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) && cs.overflow !== 'visible') clipped.push({ el: name, text: el.textContent.trim().slice(0, 30), sw: el.scrollWidth, cw: el.clientWidth, sh: el.scrollHeight, ch: el.clientHeight, overflow: cs.overflow });
        const frags = [...el.getClientRects()].filter(fr => fr.width > 0 && fr.height > 0).map(fr => ({ l: fr.left, t: fr.top, r: fr.right, b: fr.bottom }));
        texts.push({ el: name, text: el.textContent.trim().slice(0, 30), frags });
      }
    });
    const overlaps = [];
    for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
      const a = texts[i], b = texts[j];
      if (a.el === b.el) continue;
      let best = null;
      for (const fa of a.frags) for (const fb of b.frags) {
        const ix = Math.min(fa.r, fb.r) - Math.max(fa.l, fb.l), iy = Math.min(fa.b, fb.b) - Math.max(fa.t, fb.t);
        if (ix > 2 && iy > 2 && (!best || ix * iy > best.ix * best.iy)) best = { ix: +ix.toFixed(1), iy: +iy.toFixed(1) };
      }
      if (best) overlaps.push({ a: a.text, b: b.text, ...best });
    }
    const panelClipped = [];
    document.querySelectorAll('main *').forEach(el => {
      const cs = getComputedStyle(el);
      if (cs.overflow === 'hidden' || cs.overflowY === 'hidden') {
        if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) {
          panelClipped.push({ el: el.tagName + '.' + String(el.className || ''), sh: el.scrollHeight, ch: el.clientHeight, sw: el.scrollWidth, cw: el.clientWidth });
        }
      }
    });
    // 面板底部余量：每个 .panel / .kn / .gc / .kv 内最后一个子元素底边到容器底边的距离（负值 = 贴底或溢出）
    const bottomSlack = [];
    document.querySelectorAll('main .panel, main .kn, main .gc, main .kv, main .rg').forEach(el => {
      const pr = el.getBoundingClientRect(); let maxB = -1e9, last = null;
      [...el.children].forEach(c => { const r = c.getBoundingClientRect(); if (r.height > 0 && r.bottom > maxB) { maxB = r.bottom; last = c; } });
      if (last) bottomSlack.push({ el: el.tagName + '.' + String(el.className || ''), slack: +(pr.bottom - maxB).toFixed(1), last: last.tagName + '.' + String(last.className || '') });
    });
    const svgIssues = []; const svgGeom = [];
    document.querySelectorAll('main svg').forEach((svg, si) => {
      { const rr = svg.getBoundingClientRect(); const vb0 = svg.viewBox.baseVal; { const sc = Math.min(rr.width / vb0.width, rr.height / vb0.height); svgGeom.push({ svg: si, left: rr.left, top: rr.top, width: rr.width, height: rr.height, vbW: vb0.width, vbH: vb0.height, scale: sc, ox: (rr.width - vb0.width * sc) / 2, oy: (rr.height - vb0.height * sc) / 2 }); } }
      const vb = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal : { width: 0, height: 0 };
      const texts = [...svg.querySelectorAll('text')].map(t => { const b = t.getBBox(); const rb = rotBox({ l: b.x, r: b.x + b.width, t: b.y, b: b.y + b.height }, rotOf(t)); return { txt: t.textContent, x: rb.l, y: rb.t, w: rb.r - rb.l, h: rb.b - rb.t }; });
      const circles = [...svg.querySelectorAll('circle')].map(c => ({ cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy'), r: +c.getAttribute('r') }));
      texts.forEach(t => { if (t.x < 0 || t.y < 0 || t.x + t.w > vb.width || t.y + t.h > vb.height) svgIssues.push({ svg: si, type: 'text-out-of-viewBox', txt: t.txt, right: +(t.x + t.w).toFixed(1), bottom: +(t.y + t.h).toFixed(1), vb: [vb.width, vb.height] }); });
      for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
        const a = texts[i], b = texts[j];
        const ix = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), iy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
        if (ix > 1 && iy > 1) svgIssues.push({ svg: si, type: 'text-text-overlap', a: a.txt, b: b.txt, ix: +ix.toFixed(1), iy: +iy.toFixed(1) });
      }
      texts.forEach(t => circles.forEach(c => { const nx = Math.max(t.x, Math.min(c.cx, t.x + t.w)), ny = Math.max(t.y, Math.min(c.cy, t.y + t.h)); if ((nx - c.cx) ** 2 + (ny - c.cy) ** 2 < c.r * c.r) svgIssues.push({ svg: si, type: 'text-circle-overlap', txt: t.txt }); }));
      svg.querySelectorAll('path, polyline, line').forEach(p => {
        const len = p.getTotalLength(); const hit = new Set();
        for (let s = 0; s <= len; s += 2) { const pt = p.getPointAtLength(s); texts.forEach(t => { if (pt.x > t.x && pt.x < t.x + t.w && pt.y > t.y && pt.y < t.y + t.h) hit.add(t.txt); }); }
        hit.forEach(txt => svgIssues.push({ svg: si, type: 'path-through-text-bbox', txt, note: '字体度量盒；需按墨迹盒/像素判断是否触及字形' }));
      });
    });
    // qa-extra (svg ink): canvas measureText 实际墨迹盒
    const svgInkOverlaps = []; const svgInkOut = []; const svgShapeInk = [];
    const cv = document.createElement('canvas'); const cx = cv.getContext('2d');
    document.querySelectorAll('main svg').forEach((svg, si) => {
      const els = [...svg.querySelectorAll('text')].map(t => {
        const cs = getComputedStyle(t); const fs = parseFloat(cs.fontSize);
        cx.font = (cs.fontWeight === 'bold' || parseInt(cs.fontWeight) >= 600 ? 'bold ' : '') + fs + 'px PosterCN, "Noto Sans CJK SC", sans-serif';
        const m = cx.measureText(t.textContent);
        const x = +t.getAttribute('x'), y = +t.getAttribute('y'); const anch = t.getAttribute('text-anchor') || 'start';
        let l = x - m.actualBoundingBoxLeft, r = x + m.actualBoundingBoxRight;
        if (anch === 'end') { const w = r - l; l = x - w; r = x; } else if (anch === 'middle') { const w = r - l; l = x - w / 2; r = x + w / 2; }
        const tp = y - m.actualBoundingBoxAscent, bt = y + m.actualBoundingBoxDescent;
        const ob = rotBox({ l, r, t: tp, b: bt }, rotOf(t));
        return { txt: t.textContent, l: ob.l, r: ob.r, t: ob.t, b: ob.b };
      });
      els.forEach(e => svgInkOut.push({ svg: si, txt: e.txt, l: +e.l.toFixed(1), t: +e.t.toFixed(1), r: +e.r.toFixed(1), b: +e.b.toFixed(1) }));
      for (let i = 0; i < els.length; i++) for (let j = i + 1; j < els.length; j++) {
        const a = els[i], b = els[j];
        const ix = Math.min(a.r, b.r) - Math.max(a.l, b.l), iy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
        if (ix > 0.5 && iy > 0.5) svgInkOverlaps.push({ svg: si, a: a.txt, b: b.txt, ix: +ix.toFixed(1), iy: +iy.toFixed(1) });
      }
      // 墨迹盒 vs 线段/折线（折线按线段采样）
      svg.querySelectorAll('line, polyline').forEach(p => {
        let pts = [];
        if (p.tagName.toLowerCase() === 'line') pts = [[+p.getAttribute('x1'), +p.getAttribute('y1')], [+p.getAttribute('x2'), +p.getAttribute('y2')]];
        else pts = (p.getAttribute('points') || '').trim().split(/\s+/).map(s => s.split(',').map(Number));
        const stroke = p.getAttribute('stroke') || 'none';
        for (let k = 0; k + 1 < pts.length; k++) {
          const [x1, y1] = pts[k], [x2, y2] = pts[k + 1]; const L = Math.hypot(x2 - x1, y2 - y1); const n = Math.max(2, Math.ceil(L / 2));
          const hit = new Set();
          for (let s = 0; s <= n; s++) { const x = x1 + (x2 - x1) * s / n, y = y1 + (y2 - y1) * s / n; els.forEach(e => { if (x > e.l && x < e.r && y > e.t && y < e.b) hit.add(e.txt); }); }
          hit.forEach(txt => svgShapeInk.push({ svg: si, type: 'line-through-text-ink', txt, stroke, seg: [x1, y1, x2, y2] }));
        }
      });
      svg.querySelectorAll('circle').forEach(c => { const cxp = +c.getAttribute('cx'), cyp = +c.getAttribute('cy'), rr = +c.getAttribute('r'); els.forEach(e => { const nx = Math.max(e.l, Math.min(cxp, e.r)), ny = Math.max(e.t, Math.min(cyp, e.b)); if ((nx - cxp) ** 2 + (ny - cyp) ** 2 < rr * rr) svgShapeInk.push({ svg: si, type: 'circle-through-text-ink', txt: e.txt }); }); });
    });
    const fontLoaded = document.fonts.check("16px PosterCN") && document.fonts.status === 'loaded';
    const mainEl = document.querySelector('main');
    return { overflow, clipped, overlaps, panelClipped, bottomSlack, svgIssues, svgGeom, svgInkOverlaps, svgInkOut, svgShapeInk, fontLoaded, mainScrollH: mainEl.scrollHeight, mainClientH: mainEl.clientHeight, mainScrollW: mainEl.scrollWidth };
  }, { W, H });
  await page.pdf({ path: __dirname + '/../poster.pdf', width: W + 'px', height: H + 'px', printBackground: true, pageRanges: '1' });
  await page.screenshot({ path: __dirname + '/../poster.png', clip: { x: 0, y: 0, width: W, height: H } });
  const out = { width: W, height: H, qa_geo_overflow: audit.overflow, qa_extra_clipped: audit.clipped, qa_extra_overlaps: audit.overlaps, qa_extra_panelClipped: audit.panelClipped, qa_extra_bottomSlack: audit.bottomSlack, qa_extra_svg: audit.svgIssues, qa_extra_svgInkOverlaps: audit.svgInkOverlaps, qa_extra_svgShapeInk: audit.svgShapeInk, qa_extra_svgInkBoxes: audit.svgInkOut, qa_extra_svgGeom: audit.svgGeom, qa_extra_fontLoaded: audit.fontLoaded, mainScrollHeight: audit.mainScrollH, mainClientHeight: audit.mainClientH, mainScrollWidth: audit.mainScrollW, tool: 'playwright-chromium_headless_shell-1248' };
  fs.writeFileSync(__dirname + '/render-check.json', JSON.stringify(out, null, 2));
  const summary = { W, H, overflow: out.qa_geo_overflow.length, clipped: out.qa_extra_clipped.length, overlaps: out.qa_extra_overlaps.length, panelClipped: out.qa_extra_panelClipped.length, svgIssues: out.qa_extra_svg.length, svgInkOverlaps: out.qa_extra_svgInkOverlaps.length, svgShapeInk: out.qa_extra_svgShapeInk.length, fontLoaded: out.qa_extra_fontLoaded, mainScrollH: out.mainScrollHeight, mainClientH: out.mainClientHeight, minSlack: Math.min(...out.qa_extra_bottomSlack.map(s => s.slack)) };
  console.log(JSON.stringify(summary));
  if (out.qa_extra_panelClipped.length) console.log('PANELCLIPPED', JSON.stringify(out.qa_extra_panelClipped));
  if (out.qa_extra_svgShapeInk.length) console.log('SVGSHAPEINK', JSON.stringify(out.qa_extra_svgShapeInk));
  if (out.qa_extra_svgIssues) {}
  if (out.qa_extra_svg.length) console.log('SVGISSUES', JSON.stringify(out.qa_extra_svg));
  if (out.qa_extra_svgInkOverlaps.length) console.log('SVGINK', JSON.stringify(out.qa_extra_svgInkOverlaps));
  const lowSlack = out.qa_extra_bottomSlack.filter(s => s.slack < 6);
  if (lowSlack.length) console.log('LOWSLACK', JSON.stringify(lowSlack));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });

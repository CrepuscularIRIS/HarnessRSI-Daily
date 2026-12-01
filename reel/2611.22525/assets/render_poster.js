// selection-025 渲染脚本：渲染 2611.22525 海报并写审计（qa-geo 溢出/越界 · qa-extra 裁切/重叠/面板压缩/SVG 内部几何/字体 · 墨带）
// 用法: node assets/render_poster.js （在 reel/2611.22525/ 下）
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
(async () => {
  const W = 1600, H = 1800;
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForTimeout(600);
  await page.waitForFunction("document.fonts.status === 'loaded'");
  await page.waitForTimeout(600);
  const audit = await page.evaluate((dim) => {
    const W = dim.W, H = dim.H;
    const overflow = [], clipped = [], texts = [];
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
    const svgIssues = [];
    document.querySelectorAll('main svg').forEach((svg, si) => {
      const vb = svg.viewBox && svg.viewBox.baseVal ? svg.viewBox.baseVal : { width: 0, height: 0 };
      const texts = [...svg.querySelectorAll('text')].map(t => { const b = t.getBBox(); return { txt: t.textContent, x: b.x, y: b.y, w: b.width, h: b.height }; });
      const circles = [...svg.querySelectorAll('circle')].map(c => ({ cx: +c.getAttribute('cx'), cy: +c.getAttribute('cy'), r: +c.getAttribute('r') }));
      texts.forEach(t => { if (t.x < 0 || t.y < 0 || t.x + t.w > vb.width || t.y + t.h > vb.height) svgIssues.push({ svg: si, type: 'text-out-of-viewBox', txt: t.txt, right: +(t.x + t.w).toFixed(1), bottom: +(t.y + t.h).toFixed(1), vb: [vb.width, vb.height] }); });
      for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
        const a = texts[i], b = texts[j];
        const ix = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), iy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
        if (ix > 1 && iy > 1) svgIssues.push({ svg: si, type: 'text-text-overlap', a: a.txt, b: b.txt, ix: +ix.toFixed(1), iy: +iy.toFixed(1) });
      }
      texts.forEach(t => circles.forEach(c => { const nx = Math.max(t.x, Math.min(c.cx, t.x + t.w)), ny = Math.max(t.y, Math.min(c.cy, t.y + t.h)); if ((nx - c.cx) ** 2 + (ny - c.cy) ** 2 < c.r * c.r) svgIssues.push({ svg: si, type: 'text-circle-overlap', txt: t.txt }); }));
      svg.querySelectorAll('path, polyline').forEach(p => {
        const len = p.getTotalLength(); const hit = new Set();
        for (let s = 0; s <= len; s += 2) { const pt = p.getPointAtLength(s); texts.forEach(t => { if (pt.x > t.x && pt.x < t.x + t.w && pt.y > t.y && pt.y < t.y + t.h) hit.add(t.txt); }); }
        hit.forEach(txt => svgIssues.push({ svg: si, type: 'path-through-text-bbox', txt, note: '字体度量盒；需按基线判断是否触及字形墨迹' }));
      });
    });
    // qa-extra (svg ink): 用 canvas measureText 的实际墨迹盒（actualBoundingBox）复核 SVG 文本两两是否真有墨迹相交
    const svgInkOverlaps = []; const svgInkOut = [];
    const cv = document.createElement('canvas'); const cx = cv.getContext('2d');
    document.querySelectorAll('main svg').forEach((svg, si) => {
      const els = [...svg.querySelectorAll('text')].map(t => {
        const cs = getComputedStyle(t); const fs = parseFloat(cs.fontSize);
        cx.font = (cs.fontWeight === 'bold' || parseInt(cs.fontWeight) >= 600 ? 'bold ' : '') + fs + 'px PosterCN, "Noto Sans CJK SC", sans-serif';
        const m = cx.measureText(t.textContent);
        const x = +t.getAttribute('x'), y = +t.getAttribute('y');
        const l = x - m.actualBoundingBoxLeft, r = x + m.actualBoundingBoxRight, tp = y - m.actualBoundingBoxAscent, bt = y + m.actualBoundingBoxDescent;
        return { txt: t.textContent, l, r, t: tp, b: bt, gapBelow: null };
      });
      els.forEach(e => svgInkOut.push({ svg: si, txt: e.txt, l: +e.l.toFixed(1), t: +e.t.toFixed(1), r: +e.r.toFixed(1), b: +e.b.toFixed(1) }));
      for (let i = 0; i < els.length; i++) for (let j = i + 1; j < els.length; j++) {
        const a = els[i], b = els[j];
        const ix = Math.min(a.r, b.r) - Math.max(a.l, b.l), iy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
        if (ix > 0.5 && iy > 0.5) svgInkOverlaps.push({ svg: si, a: a.txt, b: b.txt, ix: +ix.toFixed(1), iy: +iy.toFixed(1) });
      }
    });
    const fontLoaded = document.fonts.check("16px PosterCN") && document.fonts.status === 'loaded';
    const docH = document.querySelector('main').scrollHeight;
    return { overflow, clipped, overlaps, panelClipped, svgIssues, svgInkOverlaps, svgInkOut, fontLoaded, mainScrollH: docH };
  }, { W, H });
  await page.pdf({ path: __dirname + '/../poster.pdf', width: W + 'px', height: H + 'px', printBackground: true, pageRanges: '1' });
  await page.screenshot({ path: __dirname + '/../poster.png', clip: { x: 0, y: 0, width: W, height: H } });
  const out = { width: W, height: H, qa_geo_overflow: audit.overflow, qa_extra_clipped: audit.clipped, qa_extra_overlaps: audit.overlaps, qa_extra_panelClipped: audit.panelClipped, qa_extra_svg: audit.svgIssues, qa_extra_svgInkOverlaps: audit.svgInkOverlaps, qa_extra_svgInkBoxes: audit.svgInkOut, qa_extra_fontLoaded: audit.fontLoaded, mainScrollHeight: audit.mainScrollH, tool: 'playwright-chromium_headless_shell-1248' };
  require('fs').writeFileSync(__dirname + '/render-check.json', JSON.stringify(out, null, 2));
  console.log(JSON.stringify(out));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });

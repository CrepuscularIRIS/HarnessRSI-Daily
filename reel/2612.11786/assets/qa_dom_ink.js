// selection-030 追加审计：DOM 叶文本（非 SVG）逐条核对
// (a) 文字色 vs 有效背景色（祖先 rgba 逐层合成）对比度；(b) 在 2× PNG 里，该文本矩形内是否确有"更接近文字色而非背景色"的像素（渲染存在性）
// (c) SVG 文本墨迹盒是否留在所属方框内（四周 ≥4 viewBox 单位）
// 用法: node assets/qa_dom_ink.js   （在 reel/<pid>/ 下；读取 poster.html 与 poster.png / assets/render-check.json）
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForTimeout(500);
  await page.waitForFunction("document.fonts.status === 'loaded'");
  await page.waitForTimeout(300);
  const out = await page.evaluate(() => {
    const parse = c => { const mm = c.match(/rgba?\(([^)]+)\)/); if (!mm) return null; const p = mm[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
    const over = (top, base) => ({ r: top.a * top.r + (1 - top.a) * base.r, g: top.a * top.g + (1 - top.a) * base.g, b: top.a * top.b + (1 - top.a) * base.b });
    const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
    const effBg = el => { const stack = []; for (let e = el; e; e = e.parentElement) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c.a > 0) stack.push(c); }
      let base = { r: 255, g: 255, b: 255 }; for (const c of stack.reverse()) base = over(c, base); return base; };
    const items = [];
    document.querySelectorAll('main *').forEach(el => {
      if (el.closest('svg')) return;
      const leaf = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
      if (!leaf) return;
      const r = el.getClientRects(); if (!r.length) return;
      const rect = el.getBoundingClientRect(); if (rect.width === 0 || rect.height === 0) return;
      const cs = getComputedStyle(el); const col = parse(cs.color); const bg = effBg(el);
      const L1 = lum(col), L2 = lum(bg); const contrast = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      items.push({ el: el.tagName + '.' + String(el.className || ''), text: el.textContent.trim().slice(0, 24), l: rect.left, t: rect.top, r: rect.right, b: rect.bottom, color: col, bg, contrast: +contrast.toFixed(2), fs: parseFloat(cs.fontSize) });
    });
    // SVG 文本 vs 方框包含关系（viewBox 坐标；只对 rect 内含文本中心的做检查）
    const contain = [];
    document.querySelectorAll('main svg').forEach((svg, si) => {
      const rects = [...svg.querySelectorAll('rect')].map(rc => ({ x: +rc.getAttribute('x'), y: +rc.getAttribute('y'), w: +rc.getAttribute('width'), h: +rc.getAttribute('height'), fill: rc.getAttribute('fill') }));
      [...svg.querySelectorAll('text')].forEach(t => { const bb = t.getBBox(); const cx = bb.x + bb.width / 2, cy = bb.y + bb.height / 2;
        const rc = rects.find(q => cx > q.x && cx < q.x + q.w && cy > q.y && cy < q.y + q.h); if (!rc) return;
        const mL = bb.x - rc.x, mR = rc.x + rc.w - (bb.x + bb.width), mT = bb.y - rc.y, mB = rc.y + rc.h - (bb.y + bb.height);
        contain.push({ svg: si, txt: t.textContent, margins: [mL, mR, mT, mB].map(v => +v.toFixed(1)) }); });
    });
    return { items, contain };
  });
  await browser.close();
  const { execFileSync } = require('child_process');
  const res = JSON.parse(execFileSync('python3', [__dirname + '/qa_dom_ink_px.py', String(W)], { input: JSON.stringify(out) }).toString());
  const low = out.items.filter(i => i.contrast < 4.5).map(i => ({ el: i.el, text: i.text, contrast: i.contrast }));
  const tight = out.contain.filter(c => Math.min(...c.margins) < 4);
  console.log(JSON.stringify({ dom_texts: out.items.length, min_contrast: Math.min(...out.items.map(i => i.contrast)), low_contrast: low, texts_without_own_ink: res.no_ink, min_svg_text_margin_in_rect: Math.min(...out.contain.flatMap(c => c.margins)), tight_svg_labels: tight, svg_labels_in_rects: out.contain.length }));
})().catch(e => { console.error(e); process.exit(1); });

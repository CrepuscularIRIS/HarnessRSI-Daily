// 诊断（不出图）：列出 main 内叶文本的实际行数（按 client rects 的不同顶边计），核对换行是否符合预算。用法: node assets/diag_lines.js
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: +m[1], height: +m[2] }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'");
  const out = await page.evaluate(() => {
    const res = [];
    document.querySelectorAll('main *').forEach(el => {
      if (el.closest('svg')) return;
      if (el.querySelector('div') || el.querySelector('p') || el.querySelector('svg')) return;
      if (!el.textContent.trim()) return;
      const rng = document.createRange(); rng.selectNodeContents(el); const tops = [...new Set([...rng.getClientRects()].filter(r => r.width > 0 && r.height > 0).map(r => Math.round(r.top)))];
      const r = el.getBoundingClientRect();
      res.push({ el: el.tagName + '.' + String(el.className || ''), lines: tops.length, h: +r.height.toFixed(1), w: +r.width.toFixed(1), text: el.textContent.trim().slice(0, 40) });
    });
    return res;
  });
  await browser.close();
  const multi = out.filter(o => o.lines !== 1);
  console.log(JSON.stringify({ leaf_texts: out.length, multi_line: multi.length }));
  multi.forEach(o => console.log(JSON.stringify(o)));
})().catch(e => { console.error(e); process.exit(1); });

// 版式诊断（不出图）：打印 .side / .paper 的自然高度（最后一个子元素底边 + 下内边距）与各面板的底部余量，用于回填画布高度 H。
// 用法: node assets/diag_nat.js   （在 reel/<pid>/ 下；只读 poster.html，不写任何成品）
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'");
  const out = await page.evaluate(() => {
    const res = { canvasH: document.querySelector('main').clientHeight, scrollH: document.querySelector('main').scrollHeight, cols: [], panels: [] };
    document.querySelectorAll('main > *').forEach(el => {
      const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
      const lc = el.lastElementChild.getBoundingClientRect();
      res.cols.push({ col: el.className, top: +(r.top).toFixed(1), h: +r.height.toFixed(1), natural: +(lc.bottom - r.top + parseFloat(cs.paddingBottom)).toFixed(1), scrollH: el.scrollHeight, clientH: el.clientHeight });
    });
    document.querySelectorAll('main .panel, main .side, main .paper').forEach(el => {
      const pr = el.getBoundingClientRect(); let maxB = -1e9, last = null;
      [...el.children].forEach(c => { const r = c.getBoundingClientRect(); if (r.height > 0 && r.bottom > maxB) { maxB = r.bottom; last = c; } });
      res.panels.push({ el: el.className, h: +pr.height.toFixed(1), bottomSlack: last ? +(pr.bottom - maxB).toFixed(1) : null, last: last ? last.className : null });
    });
    res.h1 = [...document.querySelectorAll('h1')].map(e => ({ h: +e.getBoundingClientRect().height.toFixed(1), lines: Math.round(e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).lineHeight)) }));
    return res;
  });
  await browser.close();
  out.cols.forEach(c => console.log(JSON.stringify(c)));
  out.panels.forEach(p => console.log(JSON.stringify(p)));
  console.log(JSON.stringify({ canvasH: out.canvasH, scrollH: out.scrollH, h1: out.h1 }));
})().catch(e => { console.error(e); process.exit(1); });

// 版式诊断（不出图）：量 main 各子块、主行左右两列、右栏各段、底部两列的自然高度与位置，用于回填画布高 H 与树的纵向拉伸 K。
// 用法: node assets/diag_cols.js   （在 reel/<pid>/ 下；只读 poster.html，不写任何成品）
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
(async () => {
  const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
  const m = html.match(/@page\{size:(\d+)px (\d+)px/); const W = +m[1], H = +m[2];
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'"); await page.waitForTimeout(300);
  const r = await page.evaluate(() => {
    const R = el => { const b = el.getBoundingClientRect(); return { top: +b.top.toFixed(1), h: +b.height.toFixed(1), bottom: +b.bottom.toFixed(1), w: +b.width.toFixed(1) }; };
    const q = s => [...document.querySelectorAll(s)];
    const svgs = q('svg.chart').map(e => { const b = e.getBoundingClientRect(); return { cls: e.parentElement.className, w: +b.width.toFixed(1), h: +b.height.toFixed(1), vb: e.getAttribute('viewBox') }; });
    return { main: R(q('main')[0]), mainScrollH: document.querySelector('main').scrollHeight, children: q('main > *').map(e => Object.assign({ cls: e.className }, R(e))),
      rowCols: q('.row > *').map(e => Object.assign({ cls: e.className }, R(e))), rb: q('.rb').map(e => Object.assign({ t: e.querySelector('h3').textContent.slice(0, 6) }, R(e))),
      bottomCols: q('.bottom > *').map(e => R(e)), svgs };
  });
  console.log(JSON.stringify(r));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });

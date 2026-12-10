// 版式诊断（不出图）：打印主要区块高度与多栏容器内各栏高度，用于核对余量与左右栏失衡。用法: node assets/diag_layout.js [选择器,逗号分隔]
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
const sels = (process.argv[2] || '.band,.cards,.strip,.light,.panel,.foot,.cols3,.cols5,.cols2').split(',');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'");
  const out = await page.evaluate((sels) => {
    const res = [];
    const main = document.querySelector('main').getBoundingClientRect();
    sels.forEach(sel => document.querySelectorAll('main ' + sel).forEach((el, i) => {
      const r = el.getBoundingClientRect();
      const row = { sel, i, top: +(r.top - main.top).toFixed(1), h: +r.height.toFixed(1), w: +r.width.toFixed(1) };
      if (el.children.length && getComputedStyle(el).display.indexOf('grid') >= 0) row.kids = [...el.children].map(c => +c.getBoundingClientRect().height.toFixed(1));
      if (el.classList.contains('side')) { const lc = el.lastElementChild.getBoundingClientRect(); const cs = getComputedStyle(el); row.natural = +(lc.bottom - r.top + parseFloat(cs.paddingBottom) + 1).toFixed(1); }
      res.push(row);
    }));
    return { mainH: main.height, scrollH: document.querySelector('main').scrollHeight, res };
  }, sels);
  await browser.close();
  for (const r of out.res) console.log(JSON.stringify(r));
  console.log(JSON.stringify({ mainH: out.mainH, scrollH: out.scrollH }));
})().catch(e => { console.error(e); process.exit(1); });

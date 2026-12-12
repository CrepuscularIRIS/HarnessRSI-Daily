// selection-035 追加审计：分区墨迹密度（防"空面板 / 满面板"）。按选择器取 main 内各区块的矩形，交给 python 在 2× poster.png 里
// 数"偏离该区块众数颜色的像素"占比；同时输出区块众数颜色。用法: node assets/qa_density.js [选择器,逗号分隔；默认 .side,.panel]
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
const sels = (process.argv[2] || '.side,.panel').split(',');
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'");
  const rects = await page.evaluate((sels) => {
    const out = [];
    sels.forEach(sel => document.querySelectorAll('main ' + sel).forEach((el, i) => {
      const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
      out.push({ sel, i, x: r.left, y: r.top, w: r.width, h: r.height, bg: cs.backgroundColor });
    }));
    return out;
  }, sels);
  await browser.close();
  const { execFileSync } = require('child_process');
  const res = JSON.parse(execFileSync('python3', [__dirname + '/qa_density_px.py', String(W)], { input: JSON.stringify(rects) }).toString());
  res.forEach(r => console.log(JSON.stringify(r)));
})().catch(e => { console.error(e); process.exit(1); });

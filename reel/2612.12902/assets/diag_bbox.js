// 诊断（不出图）：打印 SVG 文本的 getBBox（em 盒）与 em 盒高 / 字号比，用于定位度量盒告警。用法: node assets/diag_bbox.js [svgIndex]
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2];
const want = process.argv[2] === undefined ? null : +process.argv[2];
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForFunction("document.fonts.status === 'loaded'");
  const out = await page.evaluate(() => {
    const res = [];
    document.querySelectorAll('main svg').forEach((svg, si) => [...svg.querySelectorAll('text')].forEach(t => {
      const b = t.getBBox(); const fs = parseFloat(getComputedStyle(t).fontSize);
      res.push({ svg: si, txt: t.textContent, x: +b.x.toFixed(1), y: +b.y.toFixed(1), w: +b.width.toFixed(1), h: +b.height.toFixed(1), fs, base: +t.getAttribute('y'), hRatio: +(b.height / fs).toFixed(3), upRatio: +((+t.getAttribute('y') - b.y) / fs).toFixed(3) });
    }));
    return res;
  });
  await browser.close();
  for (const o of out) if (want === null || o.svg === want) console.log(JSON.stringify(o));
})().catch(e => { console.error(e); process.exit(1); });

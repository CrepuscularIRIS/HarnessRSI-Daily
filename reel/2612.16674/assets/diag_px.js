// 预检（出图到临时目录，不产出成品）：把 poster.html 截到 /tmp/reel-035-preflight/<pid>.png（2×），交给 diag_px.py 量墨迹边距与空带。
// 只在构建期用来确认版式余量；正式成品仍由 render_poster.js 出图并留 render-check.json。用法: node assets/diag_px.js <bg_hex>
const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
const fs = require('fs'); const path = require('path');
const pid = path.basename(path.resolve(__dirname, '..'));
const html = fs.readFileSync(__dirname + '/../poster.html', 'utf8');
const m = html.match(/@page\{size:(\d+)px (\d+)px/);
const W = +m[1], H = +m[2]; const bg = process.argv[2];
(async () => {
  const browser = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
  await page.goto('file://' + __dirname + '/../poster.html');
  await page.waitForTimeout(600); await page.waitForFunction("document.fonts.status === 'loaded'"); await page.waitForTimeout(300);
  fs.mkdirSync('/tmp/reel-035-preflight', { recursive: true });
  const out = '/tmp/reel-035-preflight/' + pid + '.png';
  await page.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H } });
  await browser.close();
  const { execFileSync } = require('child_process');
  console.log(execFileSync('python3', [__dirname + '/diag_px.py', out, String(W), String(H), bg]).toString().trim());
})().catch(e => { console.error(e); process.exit(1); });

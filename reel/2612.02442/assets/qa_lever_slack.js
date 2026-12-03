const { chromium } = require('/home/lingxufeng/.npm-global/lib/node_modules/@playwright/cli/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/home/lingxufeng/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell' });
  const p = await b.newPage({ viewport: { width: 1600, height: 1800 } });
  await p.goto('file://' + process.cwd() + '/poster.html');
  await p.waitForTimeout(800);
  const r = await p.evaluate(() => [...document.querySelectorAll('.lever')].map(e => {
    const pr = e.getBoundingClientRect(); let mb = -1e9, last = null;
    [...e.children].forEach(c => { const r = c.getBoundingClientRect(); if (r.bottom > mb) { mb = r.bottom; last = c.tagName; } });
    return { slack: +(pr.bottom - mb).toFixed(1), last, sh: e.scrollHeight, ch: e.clientHeight };
  }));
  console.log(JSON.stringify(r));
  await b.close();
})();
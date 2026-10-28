// E1 (rebuild 2026-10-28): phone screenshots of the birth-first screens at 375x667.
// Usage: node os/altego/rebuild-2026-10-28/e1-shots.mjs [base=http://localhost:3077] [chromium|webkit]
// Local server only. Writes os/altego/rebuild-2026-10-28/shots/e1-*.png and prints a layout check
// (horizontal overflow, smallest font, tap targets under 44px) per screen.
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');

const base = (process.argv[2] || 'http://localhost:3077').replace(/\/+$/, '');
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }
const engine = process.argv[3] || 'chromium';
const OUT = new URL('./shots/', import.meta.url).pathname.replace(/^\/([A-Z]:)/, '$1');
mkdirSync(OUT, { recursive: true });

const browser = await pw[engine].launch();
const ctx = await browser.newContext({ viewport: { width: 375, height: 667 }, deviceScaleFactor: 2, isMobile: engine === 'chromium', hasTouch: true });
const p = await ctx.newPage();
const errors = [];
p.on('pageerror', e => errors.push(String(e)));

const layout = () => p.evaluate(() => {
  const scr = document.querySelector('.screen.active');
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const els = scr ? [...scr.querySelectorAll('*')].filter(vis) : [];
  let minFont = 99, small = [];
  for (const e of els) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const f = parseFloat(getComputedStyle(e).fontSize); if (f < minFont) minFont = f;
  }
  for (const e of scr ? scr.querySelectorAll('button, input, select, label.intake-check') : []) {
    if (!vis(e)) continue; const r = e.getBoundingClientRect();
    if (r.height < 44 && e.type !== 'checkbox') small.push((e.id || e.name || e.tagName) + ':' + Math.round(r.height));
  }
  return { screen: scr && scr.id, hscroll: document.documentElement.scrollWidth > window.innerWidth, minFont, smallTargets: small.slice(0, 8) };
});

await p.goto(base + '/app?start=1', { waitUntil: 'networkidle' });
await p.waitForSelector('#intake.active', { timeout: 15000 });
await p.waitForTimeout(600);
console.log('birth', JSON.stringify(await layout()));
await p.screenshot({ path: OUT + 'e1-' + engine + '-birth.png', fullPage: false });
await p.screenshot({ path: OUT + 'e1-' + engine + '-birth-full.png', fullPage: true });

await p.check('#timeUnknown'); await p.check('#placeUnknown');
await p.waitForTimeout(300);
console.log('birth-unknown', JSON.stringify(await layout()));
await p.screenshot({ path: OUT + 'e1-' + engine + '-birth-unknown-full.png', fullPage: true });

// empty submit shows the errors
await p.uncheck('#timeUnknown'); await p.uncheck('#placeUnknown');
await p.click('#intake-form button[type=submit]'); await p.waitForTimeout(500);
console.log('birth-errors', JSON.stringify(await p.evaluate(() => document.getElementById('intake-errors').innerText)));
await p.screenshot({ path: OUT + 'e1-' + engine + '-birth-errors-full.png', fullPage: true });

await p.fill('input[name=rawDate]', '2004-03-09');
await p.check('#timeUnknown'); await p.check('#placeUnknown');
await p.click('#intake-form button[type=submit]');
await p.waitForSelector('#p1r-continue', { state: 'visible', timeout: 30000 });
await p.waitForTimeout(800);
console.log('report', JSON.stringify(await layout()));
console.log('report-meta', JSON.stringify(await p.evaluate(() => ({
  conf: document.getElementById('p1r-confidence').innerText,
  pattern: (document.getElementById('p1r-archetype') || {}).innerText,
  note: document.getElementById('p1r-continue-note').innerText,
}))));
await p.screenshot({ path: OUT + 'e1-' + engine + '-report.png', fullPage: false });
await p.click('#p1r-continue');
await p.waitForSelector('#reconfirm.active', { timeout: 5000 });
await p.waitForTimeout(500);
console.log('check', JSON.stringify(await layout()), JSON.stringify(await p.evaluate(() => document.getElementById('rc-counter').innerText + ' | ' + document.getElementById('rc-prompt').innerText)));
await p.screenshot({ path: OUT + 'e1-' + engine + '-check.png', fullPage: false });

console.log('pageerrors', errors.length, errors.slice(0, 3).join(' | '));
await browser.close();

// E1 (rebuild 2026-10-28): phone screenshots of the birth-first screens at 375x667.
// Usage: node os/altego/rebuild-2026-10-28/e1-shots.mjs [base=http://localhost:3077] [chromium|webkit]
// Local server only. Writes os/altego/rebuild-2026-10-28/shots/e1-<engine>-*.png and prints a layout
// check per screen (horizontal scroll, smallest text, tap targets under 44px, content below the fold).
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
await p.route('**/api/events**', r => r.fulfill({ status: 204, body: '' }));   // keep local event noise out
const errors = [];
p.on('pageerror', e => errors.push(String(e)));

const layout = () => p.evaluate(() => {
  const scr = document.querySelector('.screen.active');
  const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden]'); };
  const els = scr ? [...scr.querySelectorAll('*')].filter(vis) : [];
  let minFont = 99;
  for (const e of els) { if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) minFont = Math.min(minFont, parseFloat(getComputedStyle(e).fontSize)); }
  const small = [], below = [];
  for (const e of els.filter(e => e.matches('button, input, select'))) {
    const r = e.getBoundingClientRect();
    if (r.height < 44) small.push((e.id || e.className || e.tagName).toString().slice(0, 24) + ':' + Math.round(r.height));
    if (r.bottom > window.innerHeight) below.push((e.id || (e.innerText || '').trim() || e.tagName).toString().slice(0, 24) + '@' + Math.round(r.top));
  }
  const top = scr ? scr.getBoundingClientRect().top : 0;
  const firstText = els.find(e => e.matches('h1,h2,.q-counter'));
  return { screen: scr && scr.id, hscroll: document.documentElement.scrollWidth > window.innerWidth, minFont,
    smallTargets: small.slice(0, 6), belowFold: below.slice(0, 6), headingTop: firstText ? Math.round(firstText.getBoundingClientRect().top) : null, top };
});
const shot = async (name, full) => { await p.waitForTimeout(450); console.log(name, JSON.stringify(await layout())); await p.screenshot({ path: OUT + 'e1-' + engine + '-' + name + '.png', fullPage: !!full }); };
const pane = n => p.waitForSelector(`.birth-pane[data-pane="${n}"]:not([hidden])`, { timeout: 5000 });
const cont = n => p.click(`.birth-pane[data-pane="${n}"] button[type=submit]`);

await p.goto(base + '/app?start=1', { waitUntil: 'load', timeout: 60000 });
await p.waitForSelector('#intake.active', { timeout: 45000 });
await shot('1-date');
await cont(1); await shot('1-date-error');
console.log('  error:', JSON.stringify(await p.evaluate(() => document.getElementById('intake-errors').innerText)));
await p.fill('#dobMonth', 'Feb'); await p.fill('#dobDay', '30'); await p.fill('#dobYear', '2004'); await cont(1);
console.log('  feb30:', JSON.stringify(await p.evaluate(() => document.getElementById('intake-errors').innerText)));
await p.fill('#dobMonth', 'march'); await p.fill('#dobDay', '9'); await cont(1);
await pane(2); await shot('2-time');
await p.click('#birth-time-unknown');
await pane(3); await shot('3-place');
await p.click('.birth-pane[data-pane="3"] .birth-back'); await pane(2);
await p.click('#birth-time-unknown'); await pane(3);
await p.click('#birth-place-unknown');
await p.waitForSelector('#phase1.active', { timeout: 8000 }); await shot('4-reading');
await p.waitForSelector('#p1r-continue', { state: 'visible', timeout: 30000 });
await shot('5-report');
console.log('  report:', JSON.stringify(await p.evaluate(() => ({
  conf: document.getElementById('p1r-confidence').innerText,
  pattern: (document.getElementById('p1r-archetype') || {}).innerText,
  note: document.getElementById('p1r-continue-note').innerText,
  rawDate: (ENGINE.store.get(ENGINE.KEYS.rawInput) || {}).rawDate,
}))));
await shot('5-report-full', true);
await p.click('#p1r-continue');
await p.waitForSelector('#reconfirm.active', { timeout: 5000 }); await shot('6-check');
await p.click('[data-rc="yes"]');
await p.waitForSelector('#phase2.active', { timeout: 5000 }); await shot('7-aligning');
console.log('  strip:', JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('#phase2 .pi-step')].filter(e => !e.hidden).map(e => e.innerText + (e.classList.contains('done') ? '(done)' : e.classList.contains('active') ? '(active)' : '')))));
await p.waitForSelector('#q-textarea', { state: 'visible', timeout: 15000 }).catch(() => {});
await shot('8-prompt1');

console.log('pageerrors', errors.length, errors.slice(0, 3).join(' | '));
await browser.close();

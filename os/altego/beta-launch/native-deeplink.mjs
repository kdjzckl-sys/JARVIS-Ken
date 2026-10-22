// Native deep-link regression (ultron, open since 2026-10-02; fixed 2026-10-22).
// Fakes the Capacitor bridge before load, captures the appUrlOpen listener, fires links.
// Usage: node os/altego/beta-launch/native-deeplink.mjs [base=http://localhost:3077]   (local only)
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');
const base = process.argv[2] || 'http://localhost:3077';
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }

const results = [];
const ok = (n, p, d) => { results.push(p); console.log(`${p ? 'PASS' : 'FAIL'}  ${n}${d ? '  ' + d : ''}`); };
const browser = await chromium.launch();
try {
  const ctx = await browser.newContext();
  await ctx.addInitScript(() => {
    window.__deeplink = [];
    window.Capacitor = {
      isNativePlatform: () => true,
      getPlatform: () => 'ios',
      Plugins: { App: { addListener: (ev, fn) => { if (ev === 'appUrlOpen') window.__deeplink.push(fn); return { remove() {} }; } } }
    };
  });
  const page = await ctx.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  let verifyCalls = 0;
  await page.route('**/api/auth/magic/verify', route => { verifyCalls++; route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, access_token: 'legit-session-token', user: { id: 'u-me' } }) }); });
  await page.goto(base + '/app', { waitUntil: 'networkidle' });
  await page.waitForTimeout(2000);
  const fire = url => page.evaluate(async u => { for (const fn of window.__deeplink) await fn({ url: u }); }, url);
  const session = () => page.evaluate(() => localStorage.getItem('altego.auth.session'));

  ok('listener registered on native', await page.evaluate(() => window.__deeplink.length) > 0);
  ok('native: no guest run (gate shown, no guest button)', await page.evaluate(() => {
    const g = document.getElementById('auth-gate'); const b = document.getElementById('auth-guest-btn');
    return g.classList.contains('shown') && !!b && b.hidden && !sessionStorage.getItem('altego_guest');
  }));

  await fire('altego://auth/callback#access_token=ATTACKER');
  ok('planted #access_token is ignored', !(await session()), String(await session()));

  await fire('altego://auth/callback?token=attacker-magic');
  ok('magic link this device never requested is ignored', !(await session()) && verifyCalls === 0, `verify calls ${verifyCalls}`);

  await page.evaluate(() => localStorage.setItem('ae_magic_pending', String(Date.now() - 21 * 60 * 1000)));
  await fire('altego://auth/callback?token=stale');
  ok('expired request marker is ignored', !(await session()) && verifyCalls === 0);

  await page.evaluate(() => localStorage.setItem('ae_magic_pending', String(Date.now())));
  await fire('altego://auth/callback?token=mine');
  await page.waitForTimeout(500);
  const s = await session();
  ok('requested magic link signs in', verifyCalls === 1 && !!s && s.includes('legit-session-token'), `verify calls ${verifyCalls}`);
  ok('marker consumed', !(await page.evaluate(() => localStorage.getItem('ae_magic_pending'))));
  ok('marker never synced (not an altego.* key)', await page.evaluate(() => !Object.keys(localStorage).some(k => k === 'altego.ae_magic_pending')));
  ok('no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
} finally { await browser.close(); }
const failed = results.filter(x => !x).length;
console.log(`\n${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);

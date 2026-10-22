// Native deep-link regression (ultron, open since 2026-10-02; fixed 2026-10-22, V-1/V-2 same day).
// Fakes the Capacitor bridge before load, captures the appUrlOpen listener, fires links.
// Usage: node os/altego/beta-launch/native-deeplink.mjs [base=http://localhost:3077]   (local only)
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { chromium } = require('playwright');
const base = process.argv[2] || 'http://localhost:3077';
if (/alt-ego\.org|onrender\.com/.test(base)) { console.error('refusing to run against prod'); process.exit(2); }

// Same shape as server mintMagicToken: v1.<b64url {t:'ml',email,jti,exp}>.<sig>. The client
// never checks the signature (the server does); the mock verify below trusts the payload.
const tok = email => 'v1.' + Buffer.from(JSON.stringify({ t: 'ml', email, jti: 'j-' + email, exp: Date.now() + 600000 })).toString('base64url') + '.fakesig';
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
  let verifyCalls = 0, lieAbout = null;
  await page.route('**/api/auth/magic/verify', route => {
    verifyCalls++;
    const t = JSON.parse(route.request().postData() || '{}').token || '';
    // The real server checks the HMAC; a forged payload with a bad signature gets 401.
    if (t.endsWith('.badsig')) return route.fulfill({ status: 401, contentType: 'application/json', body: JSON.stringify({ ok: false, error: 'invalid_link' }) });
    let email = 'unknown';
    try { email = JSON.parse(Buffer.from(t.split('.')[1], 'base64url').toString()).email; } catch (_e) {}
    route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, access_token: 'session-for-' + (lieAbout || email), user: { id: 'u', email: lieAbout || email } }) });
  });
  await page.goto(base + '/app', { waitUntil: 'networkidle' });
  await page.waitForTimeout(2000);
  const fire = url => page.evaluate(async u => { for (const fn of window.__deeplink) await fn({ url: u }); }, url);
  const session = () => page.evaluate(() => localStorage.getItem('altego.auth.session'));
  const marker = () => page.evaluate(() => localStorage.getItem('ae_magic_pending'));
  const setMarker = (email, ageMs = 0) => page.evaluate(([e, a]) => localStorage.setItem('ae_magic_pending', JSON.stringify({ t: Date.now() - a, email: e })), [email, ageMs]);
  const CB = 'altego://auth/callback?token=';

  ok('listener registered on native', await page.evaluate(() => window.__deeplink.length) > 0);
  ok('native: no guest run (gate shown, no guest button)', await page.evaluate(() => {
    const g = document.getElementById('auth-gate'); const b = document.getElementById('auth-guest-btn');
    return g.classList.contains('shown') && !!b && b.hidden && !sessionStorage.getItem('altego_guest');
  }));

  await fire('altego://auth/callback#access_token=ATTACKER');
  ok('planted #access_token is ignored', !(await session()));

  await fire(CB + encodeURIComponent(tok('attacker@x.com')));
  ok('no request marker: ignored, 0 verify calls', !(await session()) && verifyCalls === 0, `verify ${verifyCalls}`);

  await setMarker('me@x.com', 21 * 60 * 1000);
  await fire(CB + encodeURIComponent(tok('me@x.com')));
  ok('expired marker: ignored', !(await session()) && verifyCalls === 0);

  // ultron V-1: marker open for a@x, link for b@x -> 0 verify calls, marker kept.
  await setMarker('me@x.com');
  await fire(CB + encodeURIComponent(tok('attacker@x.com')));
  ok('marker for me@, link for attacker@: refused, 0 verify calls', !(await session()) && verifyCalls === 0, `verify ${verifyCalls}`);
  ok('...and my marker survives (no DoS)', !!(await marker()));

  await fire(CB + 'garbage-not-a-token');
  ok('garbage token: refused, marker survives', !(await session()) && verifyCalls === 0 && !!(await marker()));

  // ultron V-2: only our callback URLs.
  await fire('https://evil.example/auth/callback?token=' + encodeURIComponent(tok('me@x.com')));
  await fire('altego://other/callback?token=' + encodeURIComponent(tok('me@x.com')));
  ok('foreign host / path: refused', !(await session()) && verifyCalls === 0);

  await fire('https://www.alt-ego.org.evil/auth/callback?token=' + encodeURIComponent(tok('me@x.com')));
  await fire('https://www.alt-ego.org/auth/callback/?token=' + encodeURIComponent(tok('me@x.com')));
  ok('look-alike host (.evil) and trailing-slash path: refused', !(await session()) && verifyCalls === 0);

  // Forged payload for MY address with a bad signature: the server refuses it; nothing stored, marker kept.
  const forged = tok('me@x.com').replace(/\.fakesig$/, '.badsig');
  await fire(CB + encodeURIComponent(forged));
  ok('forged payload (bad signature): server 401, no session, marker kept', !(await session()) && verifyCalls === 1 && !!(await marker()), `verify ${verifyCalls}`);
  verifyCalls = 0;

  // Server answers with a different address than requested: never stored.
  lieAbout = 'someone-else@x.com';
  await fire(CB + encodeURIComponent(tok('me@x.com')));
  ok('server session for another address: not stored, marker kept', !(await session()) && verifyCalls === 1 && !!(await marker()), `verify ${verifyCalls}`);
  lieAbout = null;

  await fire('https://www.alt-ego.org/auth/callback?token=' + encodeURIComponent(tok('Me@X.com'.toLowerCase())));
  const s = await session();
  ok('my link for my address signs in (https callback)', verifyCalls === 2 && !!s && s.includes('session-for-me@x.com'), `verify ${verifyCalls}`);
  ok('marker consumed on success', !(await marker()));

  // ultron F-1: a non-ASCII address decodes as UTF-8 and completes.
  await page.evaluate(() => localStorage.removeItem('altego.auth.session'));
  await setMarker('jürgen@x.com');
  await fire(CB + encodeURIComponent(tok('jürgen@x.com')));
  const s2 = await session();
  ok('non-ASCII address (jürgen@) signs in', verifyCalls === 3 && !!s2 && s2.includes('session-for-j'), `verify ${verifyCalls}`);
  ok('marker never synced (not an altego.* key)', await page.evaluate(() => !Object.keys(localStorage).some(k => k.startsWith('altego.') && k.includes('magic'))));
  ok('no page errors', errors.length === 0, errors.slice(0, 2).join(' | '));
} finally { await browser.close(); }
const failed = results.filter(x => !x).length;
console.log(`\n${results.length - failed}/${results.length} passed`);
process.exit(failed ? 1 : 0);

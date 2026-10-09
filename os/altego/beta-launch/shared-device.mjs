// Regression for ultron P2-1 (2026-10-08): on a shared browser, user B must never inherit
// user A's birth data / chart, and nothing of A's may reach B's profile blob.
//   node os/altego/beta-launch/shared-device.mjs [base=http://localhost:3080]
// Drives the app's real functions with /api/** aborted (no DB, no prod).
import { createRequire } from 'node:module';
const pw = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json')('playwright');
const base = (process.argv[2] || 'http://localhost:3080').replace(/\/+$/, '');
const b = await pw.chromium.launch(); const ctx = await b.newContext(); const p = await ctx.newPage();
p.setDefaultTimeout(60000);
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.route('**/api/**', r => r.abort());
const open = async () => { await p.goto(base + '/alt-ego-app.html?nologin=1', { waitUntil: 'load' });
  await p.waitForFunction(() => typeof ENGINE === 'object' && typeof applyProfileToState === 'function' && typeof Astronomy === 'object');
  await p.evaluate(() => sessionStorage.removeItem('altego_handoff')); };   // each case = a fresh tab
// User A completes birth + chart on this browser.
const seedA = () => p.evaluate(() => {
  ENGINE.reset(); ENGINE.newSession('Alice Example', '');
  const bd = { rawName: 'Alice Example', rawDate: '2005-02-11', rawTime: '07:10', birthTimeConfidence: 'exact', rawPlaceText: 'Newark, NJ',
               resolved: { canonical: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' } };
  ENGINE.intakeBirth(bd, bd.resolved); ENGINE.computeChart(); ENGINE.buildTraitGraph();
  localStorage.setItem('altego.owner', 'user-A');
  return hasChart();
});
const probe = () => p.evaluate(() => {
  const blob = _collectEngineState();
  return { hasChart: hasChart(), owner: localStorage.getItem('altego.owner'),
           alice: JSON.stringify(blob).indexOf('Alice') !== -1 || JSON.stringify(blob).indexOf('2005-02-11') !== -1,
           rawKey: Object.prototype.hasOwnProperty.call(blob, ENGINE.KEYS.rawInput), keys: Object.keys(blob).length };
});
const applyAndSettle = async (profile) => {
  const nav = p.waitForEvent('framenavigated', { timeout: 4000 }).catch(() => null);
  await p.evaluate(pr => applyProfileToState(pr), profile);
  const reloaded = !!(await nav);
  if (reloaded) await p.waitForFunction(() => typeof ENGINE === 'object' && typeof hasChart === 'function');
  return reloaded;
};
const res = {}; let ok = true;
const check = (name, cond, data) => { res[name] = { pass: !!cond, ...data }; if (!cond) ok = false; };

// 1. B (has an engine blob without birth keys) signs in after A.
await open(); await seedA();
let r = await applyAndSettle({ userId: 'user-B', data: { engine: { 'altego.session': '{"sessionId":"sB"}' }, state: { archetype: null } } });
let s = await probe(); check('1 switch to B with profile', !s.hasChart && !s.alice && s.owner === 'user-B', { reloaded: r, ...s });

// 2. Brand-new B (server seeded an empty profile: no engine blob) after A's session expired.
await open(); await seedA();
r = await applyAndSettle({ userId: 'user-B', data: {} });
s = await probe(); check('2 switch to brand-new B', !s.hasChart && !s.alice && s.owner === 'user-B', { reloaded: r, ...s });

// 3. Same user A restores a server blob that lacks the chart keys: server is authoritative.
await open(); await seedA();
r = await applyAndSettle({ userId: 'user-A', data: { engine: { 'altego.session': '{"sessionId":"sA"}' } } });
s = await probe(); check('3 same-user restore drops keys the server lacks', !s.hasChart && !s.rawKey && s.owner === 'user-A' && !r, { reloaded: r, ...s });

// 4. Same user A, server blob HAS the keys: nothing lost, no reload.
await open(); await seedA();
const full = await p.evaluate(() => _collectEngineState());
r = await applyAndSettle({ userId: 'user-A', data: { engine: full } });
s = await probe(); check('4 same-user full restore keeps chart', s.hasChart && s.rawKey && !r, { reloaded: r, ...s });

// 5. Explicit sign-out wipes A's user-scoped keys.
await open(); await seedA();
const nav = p.waitForEvent('framenavigated', { timeout: 4000 }).catch(() => null);
await p.evaluate(() => gateSignOut()); await nav;
await p.waitForFunction(() => typeof ENGINE === 'object' && typeof hasChart === 'function');
s = await probe(); check('5 sign-out wipes', !s.hasChart && !s.alice && s.keys <= 1, s);

// ---- Push path (ultron P2-R1): a stubbed signed-in seam, /api/profile served by the test ----
// GET is switchable (503 / a profile); every PUT body is recorded.
let getMode = { status: 503 }; const puts = [];
await p.unroute('**/api/**');
await p.route('**/api/**', async route => {
  const req = route.request();
  if (/\/api\/profile/.test(req.url())) {
    if (req.method() === 'PUT') { puts.push(req.postData() || ''); return route.fulfill({ status: 200, contentType: 'application/json', body: '{"ok":true}' }); }
    if (getMode.status !== 200) return route.fulfill({ status: getMode.status, body: '' });
    return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, profile: getMode.profile }) });
  }
  return route.abort();
});
const stubAuth = () => p.evaluate(() => {
  window.__altEgoAuth = { getAccessToken: async () => 'stub-token', refresh: async () => null, signOut: async () => {}, onChange: () => {} };
});
const leaked = () => puts.some(b => b.indexOf('Alice') !== -1 || b.indexOf('2005-02-11') !== -1);

// R1. A's session lapsed (owner A). B signs in; B's GET 503s for a while; saves happen meanwhile.
await open(); await seedA(); await stubAuth();
getMode = { status: 503 }; puts.length = 0;
p.evaluate(() => { onAltEgoSignedIn({ access_token: 'stub-token' }); });   // retries in the background
await p.waitForTimeout(500);
await p.evaluate(() => { saveState(); scheduleProfileSync(); });
await p.waitForTimeout(3500);                                             // > the 1.5 s debounce
const putsWhile503 = puts.length;
getMode = { status: 200, profile: { userId: 'user-B', data: {} } };       // GET recovers: brand-new B
const nav1 = p.waitForEvent('framenavigated', { timeout: 15000 }).catch(() => null);
const reloaded1 = !!(await nav1);
if (reloaded1) await p.waitForFunction(() => typeof ENGINE === 'object' && typeof hasChart === 'function');
s = await probe();
check('R1 503 then B: no PUT before owner check, A wiped', putsWhile503 === 0 && !leaked() && reloaded1 && !s.alice && s.owner === 'user-B',
  { putsWhile503, putsTotal: puts.length, leaked: leaked(), reloaded: reloaded1, ...s });

// R2. Browser from before altego.owner (no owner) holds A's state; B's server profile carries none.
await open(); await seedA(); await p.evaluate(() => localStorage.removeItem('altego.owner')); await stubAuth();
puts.length = 0; getMode = { status: 200, profile: { userId: 'user-B', data: {} } };
const nav2 = p.waitForEvent('framenavigated', { timeout: 8000 }).catch(() => null);
await p.evaluate(() => onAltEgoSignedIn({ access_token: 'stub-token' }));
const reloaded2 = !!(await nav2);
if (reloaded2) await p.waitForFunction(() => typeof ENGINE === 'object' && typeof hasChart === 'function');
s = await probe();
check('R2 no owner + local state + empty server profile = handoff', reloaded2 && !s.alice && s.owner === 'user-B' && !leaked(),
  { reloaded: reloaded2, putsTotal: puts.length, ...s });

// R2 control. Same situation but the server profile DOES carry this user's state: adopt it, arm sync,
// and the push path really writes (proves R1's zero is not a dead push path).
await open(); await seedA(); await p.evaluate(() => localStorage.removeItem('altego.owner'));
const fullA = await p.evaluate(() => _collectEngineState());
await stubAuth(); puts.length = 0;
getMode = { status: 200, profile: { userId: 'user-A', data: { engine: fullA, state: { archetype: null } } } };
await p.evaluate(() => onAltEgoSignedIn({ access_token: 'stub-token' }));
await p.evaluate(() => { saveState(); });
await p.waitForTimeout(2500);
s = await probe();
check('R2 control: own legacy state adopted, push armed', s.hasChart && s.owner === 'user-A' && puts.length >= 1 && leaked(),
  { putsTotal: puts.length, ...s });

// ---- In-page session switch (Capacitor; ultron P2-R4). The page never reloads between accounts. ----
// /api/profile answers per bearer token, with a per-token GET delay; every PUT records its token.
const prof = {}; const delay = {}; const puts2 = [];
await p.unroute('**/api/**');
await p.route('**/api/**', async route => {
  const req = route.request();
  if (!/\/api\/profile/.test(req.url())) return route.abort();
  const tok = ((await req.allHeaders()).authorization || '').replace(/^Bearer\s+/i, '');
  if (req.method() === 'PUT') {
    const body = req.postData() || '';
    puts2.push({ tok, body });
    let owner = null; try { owner = JSON.parse(body).ownerId; } catch (_e) {}
    const sub = tok === 'tok-A' ? 'user-A' : tok === 'tok-B' ? 'user-B' : null;   // what the real server's req.auth.sub would be
    if (owner && owner !== sub) return route.fulfill({ status: 409, contentType: 'application/json', body: '{"ok":false,"error":"owner_mismatch"}' });
    return route.fulfill({ status: 200, contentType: 'application/json', body: '{"ok":true}' });
  }
  if (delay[tok]) await new Promise(r => setTimeout(r, delay[tok]));
  if (!prof[tok]) return route.fulfill({ status: 503, body: '' });
  return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, profile: prof[tok] }) });
});
const swAuth = () => p.evaluate(() => {
  window.__tok = 'tok-A';
  window.__altEgoAuth = { getAccessToken: async () => window.__tok, refresh: async () => null, signOut: async () => {}, onChange: () => {} };
});
const signIn = tok => p.evaluate(t => { window.__tok = t; return onAltEgoSignedIn({ access_token: t }); }, tok);
const alicePutsUnderB = () => puts2.filter(x => x.tok === 'tok-B' && (x.body.indexOf('Alice') !== -1 || x.body.indexOf('2005-02-11') !== -1)).length;
// A is signed in and synced in this page (owner-checked against A's own full profile).
const readyA = async () => {
  await open(); await seedA(); await swAuth();
  const fullA = await p.evaluate(() => _collectEngineState());
  prof['tok-A'] = { userId: 'user-A', data: { engine: fullA, state: { archetype: null } } };
  prof['tok-B'] = { userId: 'user-B', data: {} };
  delay['tok-A'] = 0; delay['tok-B'] = 0; puts2.length = 0;
  await signIn('tok-A');
  return p.evaluate(() => _profileReady);
};
const settle = async ms => {
  const nav = p.waitForEvent('framenavigated', { timeout: ms }).catch(() => null);
  const r = !!(await nav);
  if (r) await p.waitForFunction(() => typeof ENGINE === 'object' && typeof hasChart === 'function');
  return r;
};

// R4a. A's debounced save is pending when the session switches to B in-page (B's GET slow).
let ready = await readyA();
await p.evaluate(() => saveState());                         // A's push now scheduled (1.5 s)
delay['tok-B'] = 4000;
p.evaluate(() => { window.__tok = 'tok-B'; onAltEgoSignedIn({ access_token: 'tok-B' }); });
await settle(7000);
check('R4a A pending push never sent under B', ready && alicePutsUnderB() === 0, { readyA: ready, puts: puts2.map(x => x.tok), alicePutsUnderB: alicePutsUnderB() });

// R4b. B saves while B's pull is still in flight.
ready = await readyA();
delay['tok-B'] = 4000;
p.evaluate(() => { window.__tok = 'tok-B'; onAltEgoSignedIn({ access_token: 'tok-B' }); });
await p.waitForTimeout(300);
await p.evaluate(() => { saveState(); scheduleProfileSync(); });
await p.waitForTimeout(2500);
const bPutsDuringPull = puts2.filter(x => x.tok === 'tok-B').length;
await settle(5000);
check('R4b no save while B pull in flight', ready && bPutsDuringPull === 0 && alicePutsUnderB() === 0, { bPutsDuringPull, alicePutsUnderB: alicePutsUnderB() });

// R4c. A's GET is in flight when B signs in: A's profile must not be applied under B's session.
await open(); await seedA(); await swAuth();
const fullA2 = await p.evaluate(() => _collectEngineState());
prof['tok-A'] = { userId: 'user-A', data: { engine: fullA2, state: { archetype: null } } };
prof['tok-B'] = { userId: 'user-B', data: {} };
delay['tok-A'] = 2500; delay['tok-B'] = 0; puts2.length = 0;
p.evaluate(() => { window.__tok = 'tok-A'; onAltEgoSignedIn({ access_token: 'tok-A' }); });
await p.waitForTimeout(300);
p.evaluate(() => { window.__tok = 'tok-B'; onAltEgoSignedIn({ access_token: 'tok-B' }); });
await settle(6000);
await p.waitForTimeout(3000);                                  // let A's late response land
s = await probe();
check('R4c stale A pull not applied under B', alicePutsUnderB() === 0 && !s.alice && s.owner === 'user-B', { alicePutsUnderB: alicePutsUnderB(), ...s });

// R4d. Backstop: a push carrying ownerId A under B's token gets 409 (stub mirrors the server rule),
// and it disarms sync.
ready = await readyA();
const r4d = await p.evaluate(async () => { window.__tok = 'tok-B'; const ok = await pushProfile(); return { ok, ready: _profileReady }; });
check('R4d owner mismatch -> 409 -> disarmed', ready && r4d.ok === false && r4d.ready === false, r4d);

console.log(JSON.stringify(res, null, 1));
console.log('page errors', JSON.stringify(errs.slice(0, 5)));
console.log(ok && !errs.length ? 'SHARED-DEVICE PASS' : 'SHARED-DEVICE FAIL');
await b.close(); process.exit(ok && !errs.length ? 0 : 1);

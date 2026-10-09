// Checks for the 2026-10-08 ultron P3 batch (P3-1, P3-2, P3-4, S2, R7, L1) on the real app code.
//   node os/altego/beta-launch/p3-checks.mjs [base=http://localhost:3080]
// Local, /api/** aborted, no DB. Exit 0 only if every check passes.
import { createRequire } from 'node:module';
const pw = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json')('playwright');
const base = (process.argv[2] || 'http://localhost:3080').replace(/\/+$/, '');
const b = await pw.chromium.launch(); const p = await b.newPage();
p.setDefaultTimeout(60000);
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.route('**/api/**', r => r.abort());
const open = async () => {
  await p.goto(base + '/alt-ego-app.html?nologin=1', { waitUntil: 'load' });
  await p.waitForFunction(() => typeof ENGINE === 'object' && typeof Astronomy === 'object' && typeof applyProfileToState === 'function');
};
const res = {}; let ok = true;
const check = (name, cond, data) => { res[name] = { pass: !!cond, ...data }; if (!cond) ok = false; };
const birth = (date, time, city) => ({ rawName: 'P3', rawDate: date, rawTime: time, birthTimeConfidence: 'exact', rawPlaceText: city.n,
  resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } });
const NYC = { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' };

// P3-1: a real user born on a golden date gets a computed chart, not the fixture.
await open();
let r = await p.evaluate(bd => { ENGINE.reset(); ENGINE.newSession('P3', ''); ENGINE.intakeBirth(bd, bd.resolved); const c = ENGINE.computeChart(); return { source: c.source, isMock: !!c.isMock }; },
  birth('2007-09-18', '10:00', NYC));
check('P3-1 golden date, real user -> real chart', !/golden/i.test(r.source || ''), r);

// P3-4: with astronomy-engine absent, the Meeus fallback must agree with astronomy-engine on the
// ascendant sign (the fast-moving point that local-as-UTC shifted). 23:30 NYC = 03:30 UTC next day.
r = await p.evaluate(bd => {
  ENGINE.reset(); ENGINE.newSession('P3', ''); ENGINE.intakeBirth(bd, bd.resolved);
  const ae = ENGINE.computeChart();
  const keep = window.Astronomy; window.Astronomy = undefined;
  let me = null, err = null;
  try { ENGINE.store.del(ENGINE.KEYS.chart); me = ENGINE.computeChart(); } catch (e) { err = e.message; }
  window.Astronomy = keep;
  const pick = (c, k) => c && ((c.placements.find(x => x.planet === k) || {}).signKey);
  return { aeSource: ae.source, meSource: me && me.source, err, aeAsc: pick(ae, 'ascendant'), meAsc: pick(me, 'ascendant'), aeMoon: pick(ae, 'moon'), meMoon: pick(me, 'moon') };
}, birth('2001-03-10', '23:30', NYC));
check('P3-4 Meeus fallback uses UTC (asc + moon match astronomy-engine)', r.meSource && r.aeAsc === r.meAsc && r.aeMoon === r.meMoon, r);

// P3-2: a failed / abandoned unlock leaves no birth input; one with a chart keeps it.
r = await p.evaluate(bd => {
  ENGINE.reset(); ENGINE.newSession('P3', '');
  ENGINE.intakeBirth(bd, bd.resolved);                      // typed + submitted, chart never computed
  const before = !!ENGINE.store.get(ENGINE.KEYS.rawInput);
  originUnlockReturn();                                      // "Not now"
  const afterNotNow = !!ENGINE.store.get(ENGINE.KEYS.rawInput) || !!ENGINE.store.get(ENGINE.KEYS.normInput);
  ENGINE.intakeBirth(bd, bd.resolved); ENGINE.computeChart();
  originUnlockReturn();                                      // returning after a real unlock
  const keptWithChart = !!ENGINE.store.get(ENGINE.KEYS.rawInput);
  return { before, afterNotNow, keptWithChart };
}, birth('1999-05-05', '08:00', NYC));
check('P3-2 Not now drops birth input, a real unlock keeps it', r.before && !r.afterNotNow && r.keptWithChart, r);

// S2: confirm() that returns false instantly (in-app browser, no dialog) must not block sign-out;
// a human "Cancel" (slow) must.
const s2 = async (confirmMs) => {
  await open();
  return p.evaluate(async (ms) => {
    window.__altEgoAuth = { getAccessToken: async () => 'tok', refresh: async () => null, signOut: async () => { window.__signedOut = true; }, onChange: () => {} };
    window.fetch = () => Promise.resolve(new Response('', { status: 503 }));   // push fails -> unsynced
    _profileReady = true; _profileOwner = 'user-A'; _profileDirty = true;
    localStorage.setItem('altego.session', '{"displayName":"x"}');
    window.confirm = () => { const t = Date.now(); while (Date.now() - t < ms) {} return false; };
    const reload = location.reload; let reloads = 0;
    try { Object.defineProperty(location, 'reload', { value: () => { reloads++; } }); } catch (_e) {}
    await gateSignOut();
    return { signedOut: !!window.__signedOut, wiped: localStorage.getItem('altego.session') === null };
  }, confirmMs);
};
const fast = await s2(0).catch(e => ({ err: e.message }));
check('S2 instant false confirm (no dialog) still signs out', fast.signedOut && fast.wiped, fast);
const slow = await s2(150).catch(e => ({ err: e.message }));
check('S2 human Cancel keeps the session', !slow.signedOut && !slow.wiped, slow);

// R7: pre-sign-in caches are not user state; any other user-scoped key is.
await open();
r = await p.evaluate(() => {
  Object.keys(localStorage).forEach(k => { if (k.startsWith('altego.')) localStorage.removeItem(k); });
  localStorage.setItem('altego.anonId', 'a'); localStorage.setItem('altego.higher.trainingBlock', '{}');
  const cachesOnly = _hasUserLocalState();
  localStorage.setItem('altego.someFutureUserKey', '{"x":1}');
  const newKey = _hasUserLocalState();
  return { cachesOnly, newKey };
});
check('R7 caches only = no state; unknown key = state', !r.cachesOnly && r.newKey, r);

// L1: a 409 answered for an earlier sign-in must not disarm the current one.
await open();
r = await p.evaluate(async () => {
  window.__altEgoAuth = { getAccessToken: async () => 'tok', refresh: async () => null, signOut: async () => {}, onChange: () => {} };
  let release; const gate = new Promise(ok => { release = ok; });
  window.fetch = async () => { await gate; return new Response('{"ok":false}', { status: 409 }); };
  _profileReady = true; _profileOwner = 'user-A';
  const push = pushProfile();                 // generation N, in flight
  _authGen++; _profileReady = true; _profileOwner = 'user-B';   // a newer sign-in finished its owner check
  release(); await push;
  return { readyAfter: _profileReady, owner: _profileOwner };
});
check('L1 late 409 from an old generation does not disarm', r.readyAfter === true && r.owner === 'user-B', r);

console.log(JSON.stringify(res, null, 1));
console.log('page errors', JSON.stringify(errs.slice(0, 5)));
console.log(ok && !errs.length ? 'P3-CHECKS PASS' : 'P3-CHECKS FAIL');
await b.close(); process.exit(ok && !errs.length ? 0 : 1);

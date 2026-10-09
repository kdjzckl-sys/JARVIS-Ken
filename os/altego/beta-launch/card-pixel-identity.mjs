// Ultron origin-card P1-1 re-gate check: same archetype, different (or no) birth chart -> identical PNG bytes.
import { createRequire } from 'node:module';
import crypto from 'node:crypto';
const pw = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json')('playwright');
const base = process.argv[2];
const b = await pw.chromium.launch(); const p = await b.newPage();
p.setDefaultTimeout(60000); p.on('pageerror', e => console.log('PAGEERR', e.message));
await p.route('**/api/**', r => r.abort());
console.log('goto'); await p.goto(base + '/alt-ego-app.html?nologin=1', { waitUntil: 'load' });
await p.waitForFunction(() => typeof ENGINE === 'object' && typeof originRender === 'function' && typeof Astronomy === 'object', null, { timeout: 60000 });
console.log('ready');
const births = [null,
  { rawName: 'A', rawDate: '2006-06-15', rawTime: '14:30', birthTimeConfidence: 'exact', rawPlaceText: 'New York, NY', resolved: { canonical: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' } },
  { rawName: 'B', rawDate: '1971-01-03', rawTime: '03:05', birthTimeConfidence: 'exact', rawPlaceText: 'Sydney, Australia', resolved: { canonical: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' } }];
const out = {};
for (const [i, bd] of births.entries()) {
  console.log('case', i);
  const r = await p.evaluate(async (bd) => {
    ENGINE.reset(); ENGINE.newSession('T', '');
    let sun = null;
    if (bd) { ENGINE.intakeBirth(bd, bd.resolved); const c = ENGINE.computeChart(); sun = (c.placements.find(x => x.planet === 'sun') || {}).signKey; }
    const key = 'sage', arch = ARCHETYPES[key];
    state.archetype = { primaryKey: key, secondaryKey: 'creator', primary: 'The ' + arch.name, secondary: 'The Creator', shadow: SHADOWS[Object.keys(SHADOWS)[0]], pathway: arch.pathway };
    if (typeof markRevealChart === 'function') markRevealChart();
    const marks = (document.getElementById('reveal-plate-marks') || { children: [] }).children.length;
    const res = {};
    for (const t of ['paper', 'ink', 'glow']) {
      const r = await originRender(t); if (!r) { res[t] = null; continue; }
      res[t] = Array.from(new Uint8Array(await r.blob.arrayBuffer()));
    }
    return { sun, marks, res };
  }, bd);
  out[i] = { sun: r.sun, marks: r.marks, h: Object.fromEntries(Object.entries(r.res).map(([t, a]) => [t, a ? crypto.createHash('sha256').update(Buffer.from(a)).digest('hex').slice(0, 16) : null])) };
}
console.log(JSON.stringify(out, null, 1));
const same = ['paper', 'ink', 'glow'].every(t => out[0].h[t] && out[0].h[t] === out[1].h[t] && out[1].h[t] === out[2].h[t]);
console.log(same ? 'PIXEL-IDENTITY PASS (no chart = chart A = chart B, all 3 themes)' : 'PIXEL-IDENTITY FAIL');
await b.close(); process.exit(same ? 0 : 1);

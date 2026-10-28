// E1 (rebuild 2026-10-28): does the APP's prior-mode scorer do R3's arithmetic exactly?
// Usage: BANK=1|2 node os/altego/rebuild-2026-10-28/e1-prior-verify.mjs [perCell=1] [ALTEGO_ROOT]
// For R3-style synthetic users (same cell grid + generator as benchmark/r3sim.mjs / r3prior.mjs) at
// K = 0/4/8/12/16/20 quick picks, compares the app engine's runScoringPipeline() pick and margin
// against an independent re-implementation of R3-TEST-DESIGN.md "Chart as prior":
//   score_k = P*start_k + (hits_k - KW0_k) + D*(K/20)*(phil_k - PH0[K]_k)/C0
// with P = 1, D = 4 and the constants in prior-constants.json. Inputs for the reference come from
// separate engine calls (chart prior via its own intake, phil via scorePhilosophy), never from the
// scorer's output. Also checks chartStartingRead() == the reference's chart top type.
// Node vm only (~150 MB), no browser.
import fs from 'node:fs';
import vm from 'node:vm';
import * as BANK1 from '../benchmark/bank.mjs';
import * as BANK2 from '../benchmark/bank2.mjs';

const HELD = process.env.BANK === '2';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const perCell = +(process.argv[2] || 1);
const ROOT = (process.argv[3] || process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/birth').replace(/\\/g, '/').replace(/\/$/, '');
const C = JSON.parse(fs.readFileSync(new URL('./prior-constants.json', import.meta.url), 'utf8'));
const P = 1, D = 4, HIT = 0.8;

function load() {
  const html = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
  const a = html.indexOf('const ENGINE = (function () {'), b = html.indexOf('\n})();', a);
  const c = html.indexOf('const ARCHETYPES = {', b), d = html.indexOf('const SHADOWS = {', c), e = html.indexOf('\n', d);
  const src = html.slice(a, b + 6) + '\n' + html.slice(c, e) + '\n;globalThis.ENGINE = ENGINE; globalThis.__ARCH = Object.keys(ARCHETYPES);';
  const mem = new Map();
  const localStorage = { getItem: k => (mem.has(k) ? mem.get(k) : null), setItem: (k, v) => mem.set(k, String(v)), removeItem: k => mem.delete(k), clear: () => mem.clear(), key: i => [...mem.keys()][i] ?? null, get length() { return mem.size; } };
  const fetch = async (url) => {
    const p = ROOT + decodeURIComponent(String(url).split('?')[0]);
    if (!p.startsWith(ROOT + '/assets/') || !fs.existsSync(p)) return { ok: false, status: 404, json: async () => null };
    const t = fs.readFileSync(p, 'utf8');
    return { ok: true, status: 200, json: async () => JSON.parse(t), text: async () => t };
  };
  const ctx = { console: { log() {}, warn() {}, info() {}, error: console.error, debug() {} }, localStorage, fetch, setTimeout, clearTimeout, Date, Math, JSON, Intl,
    location: { search: '', hostname: 'localhost', origin: 'http://localhost', href: 'http://localhost/app' },
    navigator: { userAgent: 'node-vm' }, document: { addEventListener() {}, querySelector: () => null, getElementById: () => null, documentElement: { classList: { add() {}, contains: () => false } } },
    addEventListener() {}, crypto: globalThis.crypto, TextEncoder, TextDecoder, URL, URLSearchParams };
  ctx.window = ctx; ctx.self = ctx; ctx.globalThis = ctx;
  vm.createContext(ctx);
  for (const v of ['/assets/vendor/luxon-3.4.4.min.js', '/assets/vendor/astronomy-engine-2.1.19.min.js']) vm.runInContext(fs.readFileSync(ROOT + v, 'utf8'), ctx, { filename: v });
  vm.runInContext(src, ctx, { filename: 'alt-ego-app.html#ENGINE' });
  return { E: ctx.ENGINE, A: ctx.__ARCH };
}
const { E, A } = load();
await E.loadPhilosophy();

// ---- users: same grid + generator as r3sim.mjs ----
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const CITIES = [
  { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' }, { n: 'Los Angeles, CA', lat: 34.05, lon: -118.24, tz: 'America/Los_Angeles' },
  { n: 'Chicago, IL', lat: 41.88, lon: -87.63, tz: 'America/Chicago' }, { n: 'London, UK', lat: 51.51, lon: -0.13, tz: 'Europe/London' },
  { n: 'Lagos, Nigeria', lat: 6.52, lon: 3.38, tz: 'Africa/Lagos' }, { n: 'Mumbai, India', lat: 19.08, lon: 72.88, tz: 'Asia/Kolkata' },
  { n: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' }, { n: 'Seoul, South Korea', lat: 37.57, lon: 126.98, tz: 'Asia/Seoul' }];
const PHIL = { items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity };
const ORDER = PHIL.items.map(it => it.id);
const pad = n => String(n).padStart(2, '0');
function makeUser(r, T, on, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
  const dd = 1 + Math.floor(r() * dim), city = pick(CITIES);
  const birth = { rawName: '', rawDate: `${y}-${pad(m)}-${pad(dd)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
    birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  const idx = [0, 1, 2, 3, 4, 5, 6, 7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, on));
  const answers = [0, 1, 2, 3, 4, 5, 6, 7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => {
    if (r() < c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; }
    else phil[it.id] = pick(it.options).id;
  });
  return { birth, answers, phil };
}
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const users = [];
ARCHS.forEach((T, ti) => [0,1,2,3,4,5,6,7,8].forEach(on => [0, 0.25, 0.5, 0.75, 1].forEach((c, ci) => ['known', 'unknown'].forEach((time, mi) => {
  const r = rng(424243 * (ti + 1) + 1009 * on + 37 * ci + 5 * mi + (HELD ? 13 : 0));
  for (let k = 0; k < perCell; k++) users.push(makeUser(r, T, on, c, time));
}))));

// ---- reference (R3's formula, JSON constants) ----
const vec = o => A.map(k => (o && o[k]) || 0);
const chartVec = b => { E.reset(); E.newSession('', ''); E.intakeBirth(b, b.resolved); E.computeChart(); E.buildTraitGraph(); return vec(E.store.get(E.KEYS.traitGraph).archetypePrior); };
const startOf = v => { const z = v.map((x, j) => (x - C.MU[A[j]]) / C.SD[A[j]]), lo = Math.min(...z), hi = Math.max(...z); return z.map(x => (hi > lo ? (x - lo) / (hi - lo) : 0)); };
const rank = s => s.map((x, i) => [i, x]).sort((a, b) => b[1] - a[1]);
function ref(st, upd, ph, K) {
  const s = A.map((k, i) => P * st[i] + upd[i] / HIT - C.KW0[k] + (ph && K ? D * (K / 20) * ((ph[i] - C.PH0[K][k]) / C.C0) : 0));
  const r = rank(s); return { p: A[r[0][0]], m: r[0][1] - r[1][1] };
}

const KS = [0, 4, 8, 12, 16, 20];
let checks = 0, pickMis = 0, marginMis = 0, startMis = 0, maxDm = 0; const ex = [];
const t0 = Date.now();
users.forEach((u, n) => {
  const cv = chartVec(u.birth), st = startOf(cv);
  for (const K of KS) {
    // app path: birth -> chart -> 8 answers -> K quick picks -> scorer
    E.reset(); E.newSession('', ''); E.intakeBirth(u.birth, u.birth.resolved); E.computeChart(); E.buildTraitGraph();
    const p1 = E.composePhase1Reveal();
    if (K === 0 && p1.startingRead.key !== A[st.indexOf(Math.max(...st))]) startMis++;
    E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, u.answers[i]));
    const sub = {}; ORDER.slice(0, K).forEach(id => { sub[id] = u.phil[id]; });
    E.commitPhilosophy(sub);
    const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error);
    const sc = o.scoreCard;
    // reference inputs from separate calls, not the scorer's output
    const upd = vec(E.store.get(E.KEYS.phase2Extraction).archetypeUpdates);
    const prof = K ? E.scorePhilosophy(sub) : null;
    const rf = ref(st, upd, prof ? vec(prof.archetypePrior) : null, K);
    checks++;
    const dm = Math.abs(rf.m - sc.marginHits);
    maxDm = Math.max(maxDm, dm);
    if (rf.p !== sc.selectedPrimary) { pickMis++; if (ex.length < 5) ex.push({ n, K, app: sc.selectedPrimary, ref: rf.p, m: rf.m }); }
    if (dm > 1e-5) marginMis++;
    if (sc.scoreMode !== 'prior') throw new Error('scorer not in prior mode: ' + sc.scoreMode);
  }
  if ((n + 1) % 200 === 0) process.stdout.write(`\r${n + 1}/${users.length} users  ${((Date.now() - t0) / 1000).toFixed(0)}s `);
});
console.log(`\nBANK ${HELD ? 2 : 1}: ${users.length} users x ${KS.length} K = ${checks} checks | pick mismatches ${pickMis} | margin mismatches (>1e-5) ${marginMis} (max |dm| ${maxDm.toExponential(2)}) | starting-read mismatches ${startMis}/${users.length}`);
if (ex.length) console.log('examples', JSON.stringify(ex));
process.exit(pickMis || marginMis || startMis ? 1 : 0);

// R3 2026-10-28: constant tables for the chart-as-prior reranker (R3-TEST-DESIGN.md, "Chart as prior").
//   node os/altego/benchmark/r3prior-constants.mjs [timeKnownShare=0.5]
//   -> os/altego/rebuild-2026-10-28/prior-constants.json   (deterministic seeds; rerun = identical file)
// MU/SD  per-archetype mean + SD of tg.archetypePrior over 5,000 births (timeKnownShare of them with a time)
// PH0[K] mean philProfile.archetypePrior after K RANDOM quick picks, K = 1..20 (items.json order), 2,000 runs each
// KW0    mean keyword hits per archetype for neutral-only written answers (bank 1 neutral sentences: a
//        placeholder; refit on real answers that carry no on-type signal once there are some)
// C0     mean top centred deviation of a perfectly consistent 20-pick user (600 users)
import fs from 'node:fs';
import * as BANK1 from './bank.mjs';
import { loadEngine } from './r3vm.mjs';
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/cappin').replace(/\\/g, '/');
const KNOWN = +(process.argv[2] || 0.5);
const OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/rebuild-2026-10-28/prior-constants.json';
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const CITIES = [
  { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' }, { n: 'Los Angeles, CA', lat: 34.05, lon: -118.24, tz: 'America/Los_Angeles' },
  { n: 'Chicago, IL', lat: 41.88, lon: -87.63, tz: 'America/Chicago' }, { n: 'Houston, TX', lat: 29.76, lon: -95.37, tz: 'America/Chicago' },
  { n: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' }, { n: 'London, UK', lat: 51.51, lon: -0.13, tz: 'Europe/London' },
  { n: 'Lagos, Nigeria', lat: 6.52, lon: 3.38, tz: 'Africa/Lagos' }, { n: 'Mumbai, India', lat: 19.08, lon: 72.88, tz: 'Asia/Kolkata' },
  { n: 'Toronto, Canada', lat: 43.65, lon: -79.38, tz: 'America/Toronto' }, { n: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' },
  { n: 'Sao Paulo, Brazil', lat: -23.55, lon: -46.63, tz: 'America/Sao_Paulo' }, { n: 'Seoul, South Korea', lat: 37.57, lon: 126.98, tz: 'Asia/Seoul' }
];
const pad = n => String(n).padStart(2, '0');
const { ENGINE: E, ctx } = loadEngine(ROOT);
await E.loadPhilosophy();
const A = ctx.__ARCH, vec = o => A.map(k => (o && o[k]) || 0);
const PHIL = { items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items, affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity };
const ORDER = PHIL.items.map(it => it.id);
const r = rng(20261028);
// MU / SD
const V = [];
for (let i = 0; i < 5000; i++) {
  const known = r() < KNOWN, y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31,28,31,30,31,30,31,31,30,31,30,31][m - 1], d = 1 + Math.floor(r() * dim), city = CITIES[Math.floor(r() * CITIES.length)];
  const b = { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: known ? `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}` : '', birthTimeConfidence: known ? 'exact' : 'unknown', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  E.reset(); E.newSession('Bench', ''); E.intakeBirth(b, b.resolved); E.computeChart(); E.buildTraitGraph(); V.push(vec(E.store.get(E.KEYS.traitGraph).archetypePrior));
}
const MU = A.map((_, j) => V.reduce((s, v) => s + v[j], 0) / V.length);
const SD = A.map((_, j) => Math.sqrt(V.reduce((s, v) => s + (v[j] - MU[j]) ** 2, 0) / V.length));
const argmax = v => v.reduce((bi, x, i) => (x > v[bi] ? i : bi), 0);
const cov = A.map(() => 0); V.forEach(v => cov[argmax(v.map((x, j) => (x - MU[j]) / SD[j]))]++);
// PH0[K], K = 1..20
const PH0 = {};
for (let K = 1; K <= 20; K++) { const acc = A.map(() => 0); for (let i = 0; i < 2000; i++) { const sub = {}; ORDER.slice(0, K).forEach(id => { const it = PHIL.items.find(x => x.id === id); sub[id] = it.options[Math.floor(r() * it.options.length)].id; }); vec(E.scorePhilosophy(sub).archetypePrior).forEach((x, j) => { acc[j] += x / 2000; }); } PH0[K] = acc.map(x => +x.toFixed(5)); }
// KW0
const KW0 = (() => { const acc = A.map(() => 0), N1 = BANK1.NEUTRAL, n = 1500; for (let i = 0; i < n; i++) { E.reset(); E.newSession('Bench', ''); E.buildTraitGraph(); E.PHASE2_PROMPTS.forEach(pr => E.captureAnswer(pr.id, N1[Math.floor(r() * N1.length)] + (r() < 0.4 ? ' ' + N1[Math.floor(r() * N1.length)] : ''))); E.commitPhilosophy({}); const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error); vec(E.store.get(E.KEYS.phase2Extraction).archetypeUpdates).forEach((x, j) => { acc[j] += x / 0.8 / n; }); } return acc; })();
// C0
let s = 0; const n = 600;
for (let i = 0; i < n; i++) { const T = A[i % 12]; const sub = {}; PHIL.items.forEach(it => { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((a, [f, w]) => a + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); const opts = it.options.filter((o, k) => sc[k] === best); sub[it.id] = opts[Math.floor(r() * opts.length)].id; }); const p = vec(E.scorePhilosophy(sub).archetypePrior); s += Math.max(...p.map((x, j) => x - PH0[20][j])); }
const C0 = s / n;
const out = {
  about: 'Chart-as-prior reranker constants (R3 2026-10-28). score_k = P*start_k + (hits_k - KW0_k) + D*(K/20)*(phil_k - PH0[K]_k)/C0, all in keyword-hit units; start_k = per-person min-max of (chartPrior_k - MU_k)/SD_k. hits_k = archetypeUpdates_k / 0.8. See os/altego/rebuild-2026-10-28/R3-TEST-DESIGN.md.',
  generatedBy: 'os/altego/benchmark/r3prior-constants.mjs', appRoot: ROOT, timeKnownShare: KNOWN, archetypeOrder: A,
  P: 1, D: 4, earlyStop: { checkpoints: [8, 12, 16], theta: 1.0 },   // P = 1 = Kenneth's call 10-28 (R3-TEST-DESIGN.md "P = 1 final")
  MU: Object.fromEntries(A.map((k, j) => [k, +MU[j].toFixed(4)])), SD: Object.fromEntries(A.map((k, j) => [k, +SD[j].toFixed(4)])),
  startingReadShare: Object.fromEntries(A.map((k, j) => [k, +(100 * cov[j] / V.length).toFixed(1)])),
  KW0: Object.fromEntries(A.map((k, j) => [k, +KW0[j].toFixed(4)])), C0: +C0.toFixed(5),
  PH0: Object.fromEntries(Object.entries(PH0).map(([K, v]) => [K, Object.fromEntries(A.map((k, j) => [k, v[j]]))]))
};
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('wrote', OUT); console.log('starting read share:', JSON.stringify(out.startingReadShare)); console.log('C0', out.C0);

// R3 2026-10-28, Kenneth's model: the CHART is the starting read (prior), the answers reweight it.
//
//   BANK=1|2 node os/altego/benchmark/r3prior.mjs [perCell=2]     -> runs-r3/<stamp>-bankN-prior.json + stdout
//
// The engine (vm, r3vm.mjs) is run once per user to extract the deterministic score components:
//   chart vector  tg.archetypePrior for the user's birth (and a second birth, for flip)
//   keyword hits  phase2Extraction.archetypeUpdates / 0.8 (8 written answers)
//   dilemma prof  philProfile.archetypePrior after the first K quick picks, K = 0/4/8/12/16/20
// Every scoring mode below is arithmetic on those components. A replication of the LIVE reranker
// (chart off) is checked against the engine's own pick on every user at K=8 and K=20 before anything
// is reported: if they differ, the run aborts.
//
// Prior mode (all in KEYWORD-HIT units, 1 hit = what one matched keyword adds today):
//   score_k = P * start_k  +  hits_k  +  D * (K/20) * dev_k
//   start_k = chart starting read in [0,1]: per-archetype z-score of the chart prior (MEAN/SD fit on 5,000
//             births, a different seed from the test users), min-max scaled per person, so the chart's top
//             type gets P hits and its bottom type 0.  P = "the chart is worth P keyword hits".
//   dev_k   = (phil_k - mean_j phil_j) / C0, C0 = mean top deviation of a perfectly consistent 20-pick user,
//             so 20 perfectly consistent quick picks are worth ~D hits for their type; partial runs count K/20.
// Synthetic births are drawn INDEPENDENTLY of the true archetype: the sim can measure cost, override and
// coverage, never whether the chart is right about anyone.
import fs from 'node:fs';
import { execSync } from 'node:child_process';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';
import { loadEngine } from './r3vm.mjs';

const HELD = process.env.BANK === '2';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/cappin').replace(/\\/g, '/');
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const perCell = +(process.argv[2] || 2);
const MODE = ['U', 'S'].includes(process.env.MODE) ? process.env.MODE : 'C';
const ONS = [0,1,2,3,4,5,6,7,8], CONS = [0,0.25,0.5,0.75,1], TIMES = ['known','unknown'], KS = [0,4,8,12,16,20];

function wilson(k, n) { if (!n) return { pct: null, lo: null, hi: null, n }; const z = 1.96, p = k / n, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d, r = x => +(100 * x).toFixed(2); return { pct: r(p), lo: r(c - h), hi: r(c + h), n }; }
function paired(a, b) { const n = a.length; if (!n) return null; const d = a.map((x, i) => b[i] - x), m = d.reduce((s, x) => s + x, 0) / n; const sd = Math.sqrt(d.reduce((s, x) => s + (x - m) ** 2, 0) / Math.max(1, n - 1)); const r = x => +(100 * x).toFixed(2); return { diff: r(m), lo: r(m - 1.96 * sd / Math.sqrt(n)), hi: r(m + 1.96 * sd / Math.sqrt(n)), n }; }
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const CITIES = [
  { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' }, { n: 'Los Angeles, CA', lat: 34.05, lon: -118.24, tz: 'America/Los_Angeles' },
  { n: 'Chicago, IL', lat: 41.88, lon: -87.63, tz: 'America/Chicago' }, { n: 'Houston, TX', lat: 29.76, lon: -95.37, tz: 'America/Chicago' },
  { n: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' }, { n: 'London, UK', lat: 51.51, lon: -0.13, tz: 'Europe/London' },
  { n: 'Lagos, Nigeria', lat: 6.52, lon: 3.38, tz: 'Africa/Lagos' }, { n: 'Mumbai, India', lat: 19.08, lon: 72.88, tz: 'Asia/Kolkata' },
  { n: 'Toronto, Canada', lat: 43.65, lon: -79.38, tz: 'America/Toronto' }, { n: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' },
  { n: 'Sao Paulo, Brazil', lat: -23.55, lon: -46.63, tz: 'America/Sao_Paulo' }, { n: 'Seoul, South Korea', lat: 37.57, lon: 126.98, tz: 'Asia/Seoul' }
];
const PHIL = { items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items, affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity };
const ORDER = PHIL.items.map(it => it.id);
const pad = n => String(n).padStart(2, '0');
const mkBirth = (r, time) => { const pick = a => a[Math.floor(r() * a.length)];
  const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31,28,31,30,31,30,31,31,30,31,30,31][m - 1], d = 1 + Math.floor(r() * dim), city = pick(CITIES);
  return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
           birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } }; };
function makeUser(r, T, on, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const birth = mkBirth(r, time), flipBirth = mkBirth(r, time);
  const idx = [0,1,2,3,4,5,6,7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, on));
  const answers = [0,1,2,3,4,5,6,7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => { if (r() < c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; } else phil[it.id] = pick(it.options).id; });
  return { birth, flipBirth, answers, phil };
}

const { ENGINE: E, ctx } = loadEngine(ROOT);
await E.loadPhilosophy();
const A = ctx.__ARCH;                     // engine key order (tie-break order of the live sort)
const ai = Object.fromEntries(A.map((k, i) => [k, i]));
const vec = o => A.map(k => (o && o[k]) || 0);
const chartVec = b => { E.reset(); E.newSession('Bench', ''); const v = E.intakeBirth(b, b.resolved); if (v && v.ok === false) throw new Error('intake'); E.computeChart(); E.buildTraitGraph(); return vec(E.store.get(E.KEYS.traitGraph).archetypePrior); };
E.reset(); E.newSession('Bench', ''); E.buildTraitGraph(); const MEAN0 = vec(E.store.get(E.KEYS.traitGraph).archetypePrior);  // = CHART_PRIOR_MEAN

// ---------- 1. coverage: the starting read over births ----------
const births = (seed, n) => { const r = rng(seed); return Array.from({ length: n }, (_, i) => mkBirth(r, i % 2 ? 'unknown' : 'known')); };
const fitV = births(424242, 3000).map(chartVec), testV = births(777001, 5000).map(chartVec);
const MU = A.map((_, j) => fitV.reduce((s, v) => s + v[j], 0) / fitV.length);
const SD = A.map((_, j) => Math.sqrt(fitV.reduce((s, v) => s + (v[j] - MU[j]) ** 2, 0) / fitV.length) || 1);
const argmax = v => v.reduce((bi, x, i) => (x > v[bi] ? i : bi), 0);
const NORMS = {
  raw: v => v,
  centered: v => v.map((x, j) => x - MEAN0[j]),                 // what the engine does today (CHART_PRIOR_MEAN)
  zscore: v => v.map((x, j) => (x - MU[j]) / SD[j])            // proposed: per-archetype mean AND spread
};
const coverage = {};
for (const [nm, f] of Object.entries(NORMS)) { const cnt = A.map(() => 0); testV.forEach(v => cnt[argmax(f(v))]++); coverage[nm] = Object.fromEntries(A.map((k, j) => [k, +(100 * cnt[j] / testV.length).toFixed(1)])); }
const startOf = v => { const z = NORMS.zscore(v), lo = Math.min(...z), hi = Math.max(...z); return z.map(x => (hi > lo ? (x - lo) / (hi - lo) : 0)); };

// ---------- 2. users -> components ----------
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => TIMES.forEach((time, mi) => cells.push({ T, on, c, time, seed: 9100003 * (ti + 1) + 10007 * on + 101 * ci + 7 * mi + (HELD ? 29 : 0) })))));
const users = [];
cells.forEach(cell => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ T: cell.T, on: cell.on, c: cell.c, time: cell.time, ...makeUser(r, cell.T, cell.on, cell.c, cell.time) }); });
// a dedicated zero-signal batch (0 on-type answers, random quick picks), to size "today's default"
const zr = rng(HELD ? 515151 : 616161);
for (let i = 0; i < 600; i++) users.push({ T: ARCHS[i % 12], on: 0, c: 0, time: i % 2 ? 'unknown' : 'known', zeroBatch: true, ...makeUser(zr, ARCHS[i % 12], 0, 0, i % 2 ? 'unknown' : 'known') });

const t0 = Date.now();
let enginePickChecks = 0;
const comps = users.map((u, n) => {
  const on = chartVec(u.birth), fl = chartVec(u.flipBirth);
  E.reset(); E.newSession('Bench', ''); E.buildTraitGraph();
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, u.answers[i]));
  const ph = {}, enginePick = {};
  for (const K of KS) {
    const sub = {}; ORDER.slice(0, K).forEach(id => { sub[id] = u.phil[id]; });
    const prof = E.commitPhilosophy(sub);
    ph[K] = prof ? vec(prof.archetypePrior) : null;
    if (K === 8 || K === 20) { const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error); enginePick[K] = o.scoreCard.selectedPrimary; }
  }
  const ex = E.store.get(E.KEYS.phase2Extraction);
  if ((n + 1) % 500 === 0) process.stdout.write(`\r${n + 1}/${users.length}  ${((Date.now() - t0) / 1000).toFixed(0)}s   `);
  return { on, fl, upd: vec(ex.archetypeUpdates), ph, enginePick };
});
console.log(`\ncomponents for ${users.length} users in ${((Date.now() - t0) / 1000).toFixed(0)}s`);

// ---------- live replication (chart off, today's reranker) ----------
const rank = s => s.map((x, i) => [i, x]).sort((a, b) => b[1] - a[1]);   // stable: engine key order breaks ties
function live(cp, K) {
  const base = cp.upd.map(x => x * 1.4), scale = Math.max(...base, 1e-9);
  const ph = cp.ph[K], phMax = ph ? Math.max(...ph, 1e-9) : 1;
  const r = rank(base.map((b, i) => b + (ph ? (ph[i] / phMax) * 0.8 * scale : 0)));
  return { p: A[r[0][0]], m: r[0][1] - r[1][1] };
}
let mism = 0;
users.forEach((u, i) => [8, 20].forEach(K => { enginePickChecks++; if (live(comps[i], K).p !== comps[i].enginePick[K]) mism++; }));
console.log(`live replication vs engine: ${mism} mismatches in ${enginePickChecks}`);
if (mism) { console.error('ABORT: arithmetic does not reproduce the engine'); process.exit(3); }
const liveStop = cp => { for (const K of [8, 12, 16]) { const o = live(cp, K); if (o.m >= 0.4) return { ...o, K }; } return { ...live(cp, 20), K: 20 }; };

// ---------- prior mode ----------
// Null references, fit OUTSIDE the test users:
//   PH0[K]  mean dilemma profile per archetype for RANDOM answers after K picks (2,000 random runs)
//   KW0     mean keyword hits per archetype for NEUTRAL-only written answers, from BANK 1's neutral
//           sentences always (so on bank 2 it is out of sample)
//   C0      mean top centred deviation of a perfectly consistent 20-pick user (600 separate users)
// MODE=U: raw evidence (dilemma dev centred on the person's own mean). MODE=C: evidence centred on the nulls.
const HIT = 0.8;   // archetypeUpdates per keyword hit
const nr = rng(99173);
const PH0 = {};
const RAND = {};   // random-answer profiles per K, kept for the chance threshold (MODE=S)
KS.forEach(K => { if (!K) { PH0[K] = null; return; } const acc = A.map(() => 0); RAND[K] = []; for (let i = 0; i < 2000; i++) { const sub = {}; ORDER.slice(0, K).forEach(id => { const it = PHIL.items.find(x => x.id === id); sub[id] = it.options[Math.floor(nr() * it.options.length)].id; }); const p = vec(E.scorePhilosophy(sub).archetypePrior); RAND[K].push(p); p.forEach((x, j) => { acc[j] += x / 2000; }); } PH0[K] = acc; });
const KW0 = (() => { const acc = A.map(() => 0), N1 = BANK1.NEUTRAL, n = 1500; for (let i = 0; i < n; i++) { E.reset(); E.newSession('Bench', ''); E.buildTraitGraph(); E.PHASE2_PROMPTS.forEach(pr => E.captureAnswer(pr.id, N1[Math.floor(nr() * N1.length)] + (nr() < 0.4 ? ' ' + N1[Math.floor(nr() * N1.length)] : ''))); E.commitPhilosophy({}); const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error); vec(E.store.get(E.KEYS.phase2Extraction).archetypeUpdates).forEach((x, j) => { acc[j] += x / HIT / n; }); } return acc; })();
const devOfU = ph => { const m = ph.reduce((s, x) => s + x, 0) / ph.length; return ph.map(x => x - m); };
const devOfC = (ph, K) => ph.map((x, j) => x - PH0[K][j]);
const C0 = (() => { let s = 0; const n = 600; for (let i = 0; i < n; i++) { const T = ARCHS[i % 12]; const sub = {}; PHIL.items.forEach(it => { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((a, [f, w]) => a + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); const opts = it.options.filter((o, k) => sc[k] === best); sub[it.id] = opts[Math.floor(nr() * opts.length)].id; }); const p = vec(E.scorePhilosophy(sub).archetypePrior); s += Math.max(...(MODE === 'U' ? devOfU(p) : devOfC(p, 20))); } return s / n; })();
comps.forEach(cp => { cp.st = startOf(cp.on); cp.stF = startOf(cp.fl); });
// MODE=S: only dilemma evidence that beats chance counts. TK[K] = 90th percentile, over random answer
// sets, of the largest centred deviation (in C0 units) after K picks; evidence = max(0, d - TK[K]).
const TK = {};
KS.forEach(K => { if (!K) return; const mx = RAND[K].map(p => Math.max(...devOfC(p, K)) / C0).sort((a, b) => a - b); TK[K] = mx[Math.floor(0.9 * mx.length)]; });
function prior(cp, K, P, D, which = 'on') {
  const st = P ? (which === 'on' ? cp.st : cp.stF) : null;
  let dev = cp.ph[K] ? (MODE === 'U' ? devOfU(cp.ph[K]) : devOfC(cp.ph[K], K)).map(x => x / C0) : null;
  if (dev && MODE === 'S') dev = dev.map(x => Math.max(0, x - TK[K]));
  const s = A.map((_, i) => (st ? P * st[i] : 0) + cp.upd[i] / HIT - (MODE === 'U' ? 0 : KW0[i]) + (dev ? D * (K / 20) * dev[i] : 0));
  const r = rank(s); return { p: A[r[0][0]], m: r[0][1] - r[1][1] };
}
const stopRule = (cp, P, D, cps, th, which) => { for (const K of cps) { const o = prior(cp, K, P, D, which); if (o.m >= th) return { ...o, K }; } return { ...prior(cp, 20, P, D, which), K: 20 }; };

const all = users.map((u, i) => ({ u, cp: comps[i] }));
const grid = all.filter(x => !x.u.zeroBatch);
const sig = grid.filter(x => x.u.on >= 1 || x.u.c > 0);
const zero = all.filter(x => x.u.on === 0 && x.u.c === 0);
const hitv = (grp, f) => grp.map(x => f(x).p === x.u.T ? 1 : 0);
const sum = a => a.reduce((s, x) => s + x, 0);
const liveHits = hitv(sig, x => liveStop(x.cp));
const out = { meta: { ran: new Date().toISOString(), bank: HELD ? 2 : 1, users: users.length, signal: sig.length, zeroSignal: zero.length, C0: +C0.toFixed(4), replicationMismatches: mism, appCommit: execSync(`git -C "${ROOT}" rev-parse --short HEAD`).toString().trim() },
  coverage, live: { top1: wilson(sum(liveHits), sig.length), avgK: +(sig.reduce((s, x) => s + liveStop(x.cp).K, 0) / sig.length).toFixed(2) } };

// zero-signal: what today hands them
const zLive = {}; zero.forEach(x => { const p = liveStop(x.cp).p; zLive[p] = (zLive[p] || 0) + 1; });
out.zeroSignalToday = Object.fromEntries(Object.entries(zLive).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(100 * v / zero.length).toFixed(1)]));

// A. D (dilemma worth) at P=0, all 20 picks, vs live
out.D = [1, 2, 3, 4, 6].map(D => { const h = hitv(sig, x => prior(x.cp, 20, 0, D)); return { D, top1: wilson(sum(h), h.length), vsLive: paired(liveHits, h) }; });
const D = +(process.env.R3_D || out.D.slice().sort((a, b) => b.top1.pct - a.top1.pct)[0].D);   // best on this bank unless pinned
out.Dused = D;

// B. P sweep at K=20
const PS = [0, 0.25, 0.5, 0.75, 1, 1.5, 2, 3];
const ansOnly = hitv(sig, x => prior(x.cp, 20, 0, D));
const conflict = grid.filter(x => A[argmax(startOf(x.cp.on))] !== x.u.T);   // chart's starting read != true type
out.P = PS.map(P => {
  const h = hitv(sig, x => prior(x.cp, 20, P, D));
  const flip = sig.filter(x => prior(x.cp, 20, P, D).p !== prior(x.cp, 20, P, D, 'flip').p).length;
  const zChart = zero.filter(x => prior(x.cp, 20, P, D).p === A[argmax(startOf(x.cp.on))]).length;
  const zDist = {}; zero.forEach(x => { const p = prior(x.cp, 20, P, D).p; zDist[p] = (zDist[p] || 0) + 1; });
  const zMax = Math.max(...Object.values(zDist)), zMin = Math.min(...A.map(k => zDist[k] || 0));
  // override curve: users whose chart says B != true A, % ending at A, by on-type written answers (all dilemma levels pooled) and by dilemma consistency (0 written)
  const curveOn = ONS.map(o => { const g = conflict.filter(x => x.u.on === o); return { on: o, P: wilson(sum(hitv(g, x => prior(x.cp, 20, P, D))), g.length).pct, answersOnly: wilson(sum(hitv(g, x => prior(x.cp, 20, 0, D))), g.length).pct, n: g.length }; });
  const curveC = CONS.map(c => { const g = conflict.filter(x => x.u.on === 0 && x.u.c === c); return { c, P: wilson(sum(hitv(g, x => prior(x.cp, 20, P, D))), g.length).pct, answersOnly: wilson(sum(hitv(g, x => prior(x.cp, 20, 0, D))), g.length).pct, n: g.length }; });
  const mod = conflict.filter(x => x.u.on >= 3 || x.u.c >= 0.5), weak = conflict.filter(x => (x.u.on >= 1 || x.u.c > 0) && !(x.u.on >= 3 || x.u.c >= 0.5));
  const overrideModerate = paired(hitv(mod, x => prior(x.cp, 20, 0, D)), hitv(mod, x => prior(x.cp, 20, P, D)));
  const overrideWeak = paired(hitv(weak, x => prior(x.cp, 20, 0, D)), hitv(weak, x => prior(x.cp, 20, P, D)));
  return { P, overrideModerate, overrideWeak, top1: wilson(sum(h), h.length), vsLive: paired(liveHits, h), vsAnswersOnly: paired(ansOnly, h), flip: wilson(flip, sig.length),
           zeroGetsChartType: wilson(zChart, zero.length), zeroModalShare: +(100 * zMax / zero.length).toFixed(1), zeroMinShare: +(100 * zMin / zero.length).toFixed(1), curveOn, curveC };
});

// C. early stop with the prior in the margin (P from env or each P in a short list)
out.stop = [];
for (const P of (process.env.R3_PSTOP ? process.env.R3_PSTOP.split(',').map(Number) : [1, 1.5, 2])) {
  for (const cps of [[8, 12, 16], [4, 8, 12, 16], [0, 4, 8, 12, 16]]) for (const th of [0.5, 0.75, 1, 1.25, 1.5, 2, 3]) {
    const res = sig.map(x => ({ x, s: stopRule(x.cp, P, D, cps, th, 'on'), f: prior(x.cp, 20, P, D) }));
    const h = res.map(r => (r.s.p === r.x.u.T ? 1 : 0));
    const fullH = res.map(r => (r.f.p === r.x.u.T ? 1 : 0));
    out.stop.push({ P, cps: cps.join('/'), th, top1: wilson(sum(h), h.length), vsLive: paired(liveHits, h), vsOwnFull: paired(fullH, h),
      sameAsOwnFull: +(100 * res.filter(r => r.s.p === r.f.p).length / res.length).toFixed(2), avgK: +(sum(res.map(r => r.s.K)) / res.length).toFixed(2),
      zeroAvgK: +(sum(zero.map(x => stopRule(x.cp, P, D, cps, th, 'on').K)) / zero.length).toFixed(2) });
  }
}

fs.mkdirSync(DIR + 'runs-r3/', { recursive: true });
{ const g8 = grid.filter(x => x.u.on === 8), g0 = grid.filter(x => x.u.on === 0); const mT = g => g.reduce((a, x) => a + x.cp.upd[ai[x.u.T]] / HIT, 0) / g.length; out.meta.trueTypeHitsPerOnAnswer = +((mT(g8) - mT(g0)) / 8).toFixed(3); }
out.meta.mode = MODE; out.meta.TK = TK; out.meta.KW0 = Object.fromEntries(A.map((k, j) => [k, +KW0[j].toFixed(3)])); out.meta.MU = MU; out.meta.SD = SD; out.meta.archOrder = A;
const file = DIR + 'runs-r3/' + out.meta.ran.replace(/[:.]/g, '-') + '-' + out.meta.appCommit + '-bank' + (HELD ? 2 : 1) + '-prior-' + MODE + (process.env.R3_D ? '-D' + process.env.R3_D : '') + '.json';
fs.writeFileSync(file, JSON.stringify(out, null, 1));
console.log('wrote', file);
console.log('C0', out.meta.C0, '| live top1', out.live.top1.pct, 'avgK', out.live.avgK, '| zero-signal today:', JSON.stringify(out.zeroSignalToday));
console.log('coverage (starting read over 5,000 births):'); for (const [k, v] of Object.entries(coverage)) console.log('  ' + k.padEnd(9), A.map(a => a.slice(0, 4) + ' ' + v[a]).join(' | '));
console.log('D sweep (P=0, K=20):', out.D.map(d => `D${d.D} ${d.top1.pct} (${d.vsLive.diff})`).join('  '), '-> D', D);
console.log('mode', MODE, 'KW0 (stray hits per neutral answer set):', A.map((k, j) => k.slice(0, 4) + ' ' + KW0[j].toFixed(2)).join(' '));
out.P.forEach(r => console.log(`P=${String(r.P).padEnd(3)} overrideMod ${r.overrideModerate.diff} [${r.overrideModerate.lo},${r.overrideModerate.hi}] overrideWeak ${r.overrideWeak.diff} top1 ${r.top1.pct} vsLive ${r.vsLive.diff} [${r.vsLive.lo},${r.vsLive.hi}] vsAns ${r.vsAnswersOnly.diff} [${r.vsAnswersOnly.lo},${r.vsAnswersOnly.hi}] flip ${r.flip.pct} zero->chart ${r.zeroGetsChartType.pct} zeroModal ${r.zeroModalShare} zeroMin ${r.zeroMinShare}`));

// Alt. Ego archetype benchmark: full factorial grid, ~100k synthetic users, real ENGINE.
//
//   node os/altego/benchmark/benchmark.mjs run  [perCell=93] [workers=6]   -> writes runs/<stamp>.json
//   node os/altego/benchmark/benchmark.mjs freeze <runs/file.json>           -> makes it BASELINE.json
//   node os/altego/benchmark/benchmark.mjs compare [runs/file.json]           -> latest (or given) vs BASELINE
//
// Grid (every combination is covered, perCell users each):
//   true archetype (12) x on-type written answers 0..8 (9) x dilemma consistency 0/.25/.5/.75/1 (5)
//   x birth time known/unknown (2)  = 1,080 cells.  93/cell = 100,440 users.
// Birth date/time/city are random inside a cell and INDEPENDENT of the true archetype (null assumption).
// Per user: full run, one birth-date flip (same answers, new birth), one retest (same birth, fresh answers).
// Seeded per cell, so a cell's users are identical across runs and code versions: a diff is the code.
//
// What this can and cannot claim: it measures how well the engine recovers a type from text and
// dilemmas built from bank.mjs (12 sentences per type). N tightens the error bars; it adds no new
// language. Real-user accuracy needs real answers (friends-beta validation set).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';
// BANK=2 runs on the HELD-OUT bank (bank2.mjs, written blind to the keyword lists and bank.mjs).
// Vocabulary work is judged on bank 2; bank 1 gains alone may be fitting the test to the test.
const HELD = process.env.BANK === '2';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const SFX = HELD ? '-bank2' : '';

// ALTEGO_ROOT points the bench at a worktree (e.g. C:/Users/lionelke/Downloads/altego-wt/dilemma).
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-').replace(/\\/g, '/').replace(/\/$/, '');
// FORGE COPY (ANVIL 2026-10-08): outputs stay inside os/forge/altego-bench/. Source of truth: os/altego/benchmark/benchmark.mjs.
// Extra env: CHART_SCALE (0 = chart prior zeroed, as run.mjs nochart), TAG (run-file suffix), BASE (baseline file for compare),
// PW_ROOT (repo whose server/node_modules has playwright; worktrees have none).
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/forge/altego-bench/';
const CHART_SCALE = process.env.CHART_SCALE === undefined ? null : +process.env.CHART_SCALE;
const TAG = process.env.TAG ? '-' + process.env.TAG.replace(/[^a-z0-9_-]/gi, '') : '';
const RUNS = DIR + (process.env.BANK === '2' ? 'runs-bank2/' : 'runs/');
const cmd = process.argv[2] || 'run';
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0, 1, 2, 3, 4, 5, 6, 7, 8];
const CONS = [0, 0.25, 0.5, 0.75, 1];
const TIMES = ['known', 'unknown'];
const SIGNS = ['aries','taurus','gemini','cancer','leo','virgo','libra','scorpio','sagittarius','capricorn','aquarius','pisces'];

// Wilson 95% interval, in percent
function wilson(k, n) {
  if (!n) return { pct: null, lo: null, hi: null, n };
  const z = 1.96, p = k / n, d = 1 + z * z / n;
  const c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  const r = x => +(100 * x).toFixed(2);
  return { pct: r(p), lo: r(c - h), hi: r(c + h), n };
}

if (cmd === 'freeze') {
  const f = process.argv[3]; if (!f) throw new Error('freeze <runs/file.json>');
  fs.copyFileSync(path.resolve(f), DIR + 'BASELINE' + SFX + '.json');
  console.log('BASELINE.json <- ' + f);
  process.exit(0);
}
if (cmd === 'compare') {
  const latest = process.argv[3] || RUNS + fs.readdirSync(RUNS).filter(x => x.endsWith('.json')).sort().pop();
  const A = JSON.parse(fs.readFileSync(process.env.BASE || (DIR + 'BASELINE' + SFX + '.json'), 'utf8')), B = JSON.parse(fs.readFileSync(latest, 'utf8'));
  console.log(`baseline ${A.meta.appCommit} (${A.meta.ran})  vs  ${B.meta.appCommit}${B.meta.appDirty ? '+dirty' : ''} (${B.meta.ran})`);
  const line = (label, a, b, lowerIsBetter = false) => {
    const sig = a && b && (b.lo > a.hi || b.hi < a.lo);
    const up = b.pct > a.pct;
    console.log(label.padEnd(34), String(a.pct).padStart(6), '->', String(b.pct).padStart(6), sig ? (up !== lowerIsBetter ? '  BETTER' : '  WORSE') : '  same within CI');
  };
  line('HEADLINE top-1 (any signal)', A.headline.top1, B.headline.top1);
  line('top-2 (any signal)', A.headline.top2, B.headline.top2);
  line('birth-date flip (lower=better)', A.headline.flip, B.headline.flip, true);
  ONS.forEach(o => line('top-1 @ ' + o + '/8 on-type', A.byOn[o].top1, B.byOn[o].top1));
  ARCHS.forEach(t => line('recall ' + t, A.recall[t], B.recall[t]));
  const worse = Object.keys(A.cells).filter(k => B.cells[k] && B.cells[k].top1.hi < A.cells[k].top1.lo);
  console.log(`cells significantly worse: ${worse.length}/${Object.keys(A.cells).length}` + (worse.length ? '  e.g. ' + worse.slice(0, 5).join(', ') : ''));
  process.exit(worse.length ? 2 : 0);
}

// ---------------- run ----------------
const perCell = +(process.argv[3] || 93);
const WORKERS = +(process.argv[4] || 6);
const require = createRequire((process.env.PW_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-').split('\\').join('/') + '/server/package.json');
const pw = require('playwright');

// mulberry32, seeded per cell
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const CITIES = [
  { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' }, { n: 'Los Angeles, CA', lat: 34.05, lon: -118.24, tz: 'America/Los_Angeles' },
  { n: 'Chicago, IL', lat: 41.88, lon: -87.63, tz: 'America/Chicago' }, { n: 'Houston, TX', lat: 29.76, lon: -95.37, tz: 'America/Chicago' },
  { n: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' }, { n: 'London, UK', lat: 51.51, lon: -0.13, tz: 'Europe/London' },
  { n: 'Lagos, Nigeria', lat: 6.52, lon: 3.38, tz: 'Africa/Lagos' }, { n: 'Mumbai, India', lat: 19.08, lon: 72.88, tz: 'Asia/Kolkata' },
  { n: 'Toronto, Canada', lat: 43.65, lon: -79.38, tz: 'America/Toronto' }, { n: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' },
  { n: 'Sao Paulo, Brazil', lat: -23.55, lon: -46.63, tz: 'America/Sao_Paulo' }, { n: 'Seoul, South Korea', lat: 37.57, lon: 126.98, tz: 'Asia/Seoul' }
];
const PHIL = {
  items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity
};
const pad = n => String(n).padStart(2, '0');
function makeUser(r, T, on, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const birth = () => {
    const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
    const d = 1 + Math.floor(r() * dim), city = pick(CITIES);
    return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
             birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  };
  const answers = () => {
    const idx = [0, 1, 2, 3, 4, 5, 6, 7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
    const onSet = new Set(idx.slice(0, on));
    return [0, 1, 2, 3, 4, 5, 6, 7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  };
  const dilemmas = () => {
    const out = {};
    PHIL.items.forEach(it => {
      if (r() < c) {
        const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0));
        const best = Math.max(...sc); out[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id;
      } else out[it.id] = pick(it.options).id;
    });
    return out;
  };
  const b0 = birth(), a0 = answers(), d0 = dilemmas();
  return { birth: b0, answers: a0, phil: d0, flipBirth: birth(), retestAnswers: answers(), retestPhil: dilemmas() };
}

// cells + users (deterministic)
const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => TIMES.forEach((time, mi) => {
  cells.push({ key: `${T}|${on}|${c}|${time}`, T, on, c, time, seed: 1000003 * (ti + 1) + 10007 * on + 101 * ci + mi });
}))));
const users = [];
cells.forEach((cell, cIdx) => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ cIdx, ...makeUser(r, cell.T, cell.on, cell.c, cell.time) }); });
console.log(`${cells.length} cells x ${perCell} = ${users.length} users, ${users.length * 3} pipeline runs, ${WORKERS} workers`);

// static server + browser workers (separate contexts = separate localStorage)
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]); const f = path.join(ROOT, u === '/' ? '/alt-ego-app.html' : u);
  if (!f.startsWith(path.normalize(ROOT)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s);
});
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const base = 'http://127.0.0.1:' + srv.address().port;
const browser = await pw.chromium.launch();
const pages = [];
for (let w = 0; w < WORKERS; w++) {
  const pg = await (await browser.newContext()).newPage();
  await pg.route('**/api/**', r => r.abort());
  await pg.goto(base + '/alt-ego-app.html', { waitUntil: 'load' });
  await pg.waitForFunction(() => typeof ENGINE === 'object' && typeof Astronomy === 'object', null, { timeout: 60000 });
  await pg.evaluate(() => ENGINE.loadPhilosophy());
  pages.push(pg);
}
const one = jobs => jobs.map(j => {
  const E = ENGINE; E.reset(); E.newSession('Bench', '');
  const v = E.intakeBirth(j.birth, j.birth.resolved); if (v && v.ok === false) return { err: 'intake' };
  const chart = E.computeChart(); const tg = E.buildTraitGraph();
  if (j.chartScale !== null && j.chartScale !== undefined) { const g = tg || E.store.get(E.KEYS.traitGraph); Object.keys(g.archetypePrior).forEach(k => { const m = (j.mean && j.mean[k]) || 0; g.archetypePrior[k] = m + (g.archetypePrior[k] - m) * j.chartScale; }); E.store.put(E.KEYS.traitGraph, g); }
  E.composePhase1Reveal();
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
  E.commitPhilosophy(j.phil);
  const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
  const sc = o.scoreCard, sun = (chart.placements.find(x => x.planet === 'sun') || {}).signKey;
  return { p: sc.selectedPrimary, s: sc.selectedSecondary, m: +(sc.ranked[0][1] - sc.ranked[1][1]).toFixed(3), conf: sc.confidence,
           sun, asc: ((chart.placements.find(x => x.planet === 'ascendant') || {}).signKey) || null, el: chart.dominantElement, mo: chart.dominantModality };
});
// The scorer centers the chart prior on CHART_PRIOR_MEAN (3c38c4a), so 'chart off' = prior set to the mean,
// NOT zeroed (zeroing applies a -mean*0.25 bias). CHART_SCALE s => prior = mean + (prior - mean) * s.
const PRIOR_MEAN = (() => { const h = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8'); const m = h.match(/const CHART_PRIOR_MEAN = (\{[^}]*\})/);
  if (!m) { if (CHART_SCALE !== null) throw new Error('CHART_PRIOR_MEAN not found'); return null; }
  return Function('return ' + m[1])(); })();
const jobsFor = u => [
  { birth: u.birth, answers: u.answers, phil: u.phil, chartScale: CHART_SCALE, mean: PRIOR_MEAN },
  { birth: u.flipBirth, answers: u.answers, phil: u.phil, chartScale: CHART_SCALE, mean: PRIOR_MEAN },
  { birth: u.birth, answers: u.retestAnswers, phil: u.retestPhil, chartScale: CHART_SCALE, mean: PRIOR_MEAN }
];
const out = new Array(users.length);
const CHUNK = 100;
let next = 0, done = 0;
const t0 = Date.now();
await Promise.all(pages.map(async pg => {
  while (next < users.length) {
    const s = next; next += CHUNK;
    const slice = users.slice(s, s + CHUNK);
    const res = await pg.evaluate(`(${one.toString()})(${JSON.stringify(slice.flatMap(jobsFor))})`);
    slice.forEach((u, k) => { out[s + k] = res.slice(k * 3, k * 3 + 3); });
    done += slice.length;
    if (done % 5000 < CHUNK) { const el = (Date.now() - t0) / 1000; process.stdout.write(`\r${done}/${users.length} users  ${el.toFixed(0)}s  eta ${(el / done * (users.length - done)).toFixed(0)}s   `); }
  }
}));
await browser.close(); srv.close();
const secs = (Date.now() - t0) / 1000;
console.log(`\ndone in ${secs.toFixed(0)}s`);

// ---------------- aggregate ----------------
const cnt = () => ({ n: 0, top1: 0, top2: 0, flipN: 0, flip: 0, retest: 0 });
const add = (a, ok1, ok2, flip, same) => { a.n++; a.top1 += ok1; a.top2 += ok2; a.flipN++; a.flip += flip; a.retest += same; };
const fin = a => ({ top1: wilson(a.top1, a.n), top2: wilson(a.top2, a.n), flip: wilson(a.flip, a.flipN), retest: wilson(a.retest, a.n) });
const G = { cells: {}, on: {}, c: {}, time: {}, T: {}, el: {}, sig: cnt(), all: cnt() };
const confusion = {}; ARCHS.forEach(a => { confusion[a] = {}; ARCHS.forEach(b => confusion[a][b] = 0); });
const predicted = {}, noSignal = {}, sunAsc = {}, sunCount = {};
const margins = [];
const confCal = {};
let errors = 0;
users.forEach((u, i) => {
  const cell = cells[u.cIdx], [f, fl, rt] = out[i];
  if (!f || f.err || !fl || fl.err || !rt || rt.err) { errors++; return; }
  const ok1 = f.p === cell.T ? 1 : 0, ok2 = (f.p === cell.T || f.s === cell.T) ? 1 : 0, flip = fl.p !== f.p ? 1 : 0, same = rt.p === f.p ? 1 : 0;
  const bump = (m, k) => add(m[k] = m[k] || cnt(), ok1, ok2, flip, same);
  bump(G.cells, cell.key); bump(G.on, cell.on); bump(G.c, cell.c); bump(G.time, cell.time); bump(G.el, f.el + '/' + f.mo);
  add(G.all, ok1, ok2, flip, same);
  const signal = cell.on > 0 || cell.c > 0;
  if (signal) {
    add(G.sig, ok1, ok2, flip, same); bump(G.T, cell.T);
    confusion[cell.T][f.p]++; predicted[f.p] = (predicted[f.p] || 0) + 1;
    margins.push([f.m, ok1]);
    const cc = confCal[f.conf] = confCal[f.conf] || { n: 0, right: 0 }; cc.n++; cc.right += ok1;
  } else noSignal[f.p] = (noSignal[f.p] || 0) + 1;
  if (f.sun) { sunCount[f.sun] = (sunCount[f.sun] || 0) + 1; if (f.asc) sunAsc[f.sun + '/' + f.asc] = (sunAsc[f.sun + '/' + f.asc] || 0) + 1; }
});
margins.sort((a, b) => a[0] - b[0]);
const deciles = Array.from({ length: 10 }, (_, q) => {
  const sl = margins.slice(Math.floor(q * margins.length / 10), Math.floor((q + 1) * margins.length / 10));
  return { decile: q + 1, marginFrom: sl[0][0], marginTo: sl[sl.length - 1][0], top1: wilson(sl.reduce((s, x) => s + x[1], 0), sl.length) };
});
const mapFin = m => Object.fromEntries(Object.entries(m).map(([k, v]) => [k, fin(v)]));
const sigN = G.sig.n;
let appCommit = '?', appDirty = false;
try { appCommit = execSync('git -C "' + ROOT + '" rev-parse --short HEAD').toString().trim(); appDirty = execSync('git -C "' + ROOT + '" status --porcelain alt-ego-app.html').toString().trim() !== ''; } catch (e) {}
const report = {
  meta: { ran: new Date().toISOString(), appCommit, appDirty, chartScale: CHART_SCALE, tag: TAG, users: users.length, perCell, cells: cells.length, runs: users.length * 3, errors, seconds: Math.round(secs),
          grid: { archetypes: 12, onTypeAnswers: ONS, dilemmaConsistency: CONS, birthTime: TIMES },
          definition: 'HEADLINE = top-1 over every user with ANY signal (on-type answers >= 1 or dilemma consistency > 0); chance = 8.33%. No-signal cells are reported separately.' },
  headline: fin(G.sig),
  allUsers: fin(G.all),
  byOn: mapFin(G.on), byConsistency: mapFin(G.c), byBirthTime: mapFin(G.time), byChartElementModality: mapFin(G.el),
  recall: Object.fromEntries(ARCHS.map(t => [t, fin(G.T[t]).top1])),
  predictedShare: Object.fromEntries(ARCHS.map(a => [a, wilson(predicted[a] || 0, sigN)])),
  noSignalDistribution: noSignal,
  marginDeciles: deciles, confidenceLabel: confCal,
  chartCoverage: { sunSigns: Object.keys(sunCount).length + '/12', sunAscCombos: Object.keys(sunAsc).length + '/144', minSunAscCount: Math.min(...Object.values(sunAsc)), sunCount },
  confusion,
  cells: mapFin(G.cells)
};
fs.mkdirSync(RUNS, { recursive: true });
const file = RUNS + report.meta.ran.replace(/[:.]/g, '-') + '-' + appCommit + TAG + '.json';
fs.writeFileSync(file, JSON.stringify(report));
const h = report.headline;
console.log(`HEADLINE top-1 ${h.top1.pct}% [${h.top1.lo}-${h.top1.hi}]  top-2 ${h.top2.pct}%  flip ${h.flip.pct}%  retest ${h.retest.pct}%  (n=${sigN}, errors ${errors})`);
console.log('by on-type answers:', ONS.map(o => o + ':' + report.byOn[o].top1.pct).join('  '));
console.log('by dilemma consistency:', CONS.map(c => c + ':' + report.byConsistency[c].top1.pct).join('  '));
console.log('by birth time:', TIMES.map(t => t + ':' + report.byBirthTime[t].top1.pct).join('  '));
console.log('recall:', ARCHS.map(t => t + ' ' + report.recall[t].pct).join(' | '));
console.log('predicted share:', ARCHS.map(a => a + ' ' + report.predictedShare[a].pct).join(' | '));
console.log('margin deciles top-1:', deciles.map(d => d.top1.pct).join(' '));
console.log('chart coverage:', JSON.stringify(report.chartCoverage).slice(0, 120));
console.log('wrote ' + file);

// Archetype-test benchmark: N synthetic users through the REAL Alt. Ego scoring engine.
//   node os/altego/benchmark/run.mjs [N=2000] [seed=20261004]
// Serves the Alt.-Ego- repo statically on a free local port, opens alt-ego-app.html in headless
// Chromium, and calls ENGINE directly (intakeBirth -> computeChart -> buildTraitGraph ->
// captureAnswer x8 -> commitPhilosophy -> runScoringPipeline). No network, no prod, no DB.
//
// Ground truth: each synthetic user is assigned a true archetype T. Their written answers and
// dilemma picks are generated to express T at one of four signal levels. Their birth data is
// random and INDEPENDENT of T (the null assumption: nothing is known to link birth date to
// personality). Per user we run:
//   full      the real pipeline
//   flip      same answers, 3 other random birth dates  -> how often the result changes
//   retest    same T + birth, freshly sampled answers   -> test-retest agreement
//   nochart   same answers, chart prior zeroed           -> what the chart adds or costs
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { ON, NEUTRAL } from './bank.mjs';

const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
const ROOT = 'C:/Users/lionelke/Downloads/Alt.-Ego-';
const OUT = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const N = +(process.argv[2] || 2000);
let seed = +(process.argv[3] || 20261004);
const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
const pick = a => a[Math.floor(rnd() * a.length)];

const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const LEVELS = [ // on-type answers out of 8, dilemma consistency
  { name: 'strong',   on: 8, c: 0.85 },
  { name: 'moderate', on: 5, c: 0.70 },
  { name: 'weak',     on: 2, c: 0.50 },
  { name: 'none',     on: 0, c: 0.00 }
];
const CITIES = [
  { n: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' },
  { n: 'Los Angeles, CA', lat: 34.05, lon: -118.24, tz: 'America/Los_Angeles' },
  { n: 'Chicago, IL', lat: 41.88, lon: -87.63, tz: 'America/Chicago' },
  { n: 'Houston, TX', lat: 29.76, lon: -95.37, tz: 'America/Chicago' },
  { n: 'Newark, NJ', lat: 40.74, lon: -74.17, tz: 'America/New_York' },
  { n: 'London, UK', lat: 51.51, lon: -0.13, tz: 'Europe/London' },
  { n: 'Lagos, Nigeria', lat: 6.52, lon: 3.38, tz: 'Africa/Lagos' },
  { n: 'Mumbai, India', lat: 19.08, lon: 72.88, tz: 'Asia/Kolkata' },
  { n: 'Toronto, Canada', lat: 43.65, lon: -79.38, tz: 'America/Toronto' },
  { n: 'Sydney, Australia', lat: -33.87, lon: 151.21, tz: 'Australia/Sydney' }
];
const pad = n => String(n).padStart(2, '0');
function birth() {
  const y = 1965 + Math.floor(rnd() * 45), m = 1 + Math.floor(rnd() * 12), d = 1 + Math.floor(rnd() * 28);
  const unknown = rnd() < 0.2;
  const c = pick(CITIES);
  return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: unknown ? '' : `${pad(Math.floor(rnd() * 24))}:${pad(Math.floor(rnd() * 60))}`,
           birthTimeConfidence: unknown ? 'unknown' : 'exact', rawPlaceText: c.n, resolved: { canonical: c.n, lat: c.lat, lon: c.lon, tz: c.tz } };
}
function answers(T, on) {
  const slots = [0,1,2,3,4,5,6,7].sort(() => rnd() - 0.5).slice(0, on);
  return [0,1,2,3,4,5,6,7].map(i => slots.includes(i)
    ? pick(ON[T]) + (rnd() < 0.5 ? ' ' + pick(NEUTRAL) : '')
    : pick(NEUTRAL) + (rnd() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
}
let PHIL; // { items, affinity }
function dilemmas(T, c) {
  const out = {};
  PHIL.items.forEach(it => {
    if (rnd() < c) {
      const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0));
      const best = Math.max(...sc);
      out[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id;
    } else out[it.id] = pick(it.options).id;
  });
  return out;
}

// ---- static server ----
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  const f = path.join(ROOT, u === '/' ? '/alt-ego-app.html' : u);
  if (!f.startsWith(path.normalize(ROOT)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const base = 'http://127.0.0.1:' + srv.address().port;

PHIL = {
  items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity
};

const b = await pw.chromium.launch();
const p = await b.newPage();
await p.route('**/api/**', r => r.abort());
await p.goto(base + '/alt-ego-app.html', { waitUntil: 'load' });
await p.waitForFunction(() => typeof ENGINE === 'object' && typeof Astronomy === 'object', null, { timeout: 30000 });
await p.evaluate(() => ENGINE.loadPhilosophy());

// one pipeline run inside the page
const runBatch = jobs => p.evaluate(jobs => jobs.map(j => {
  const E = ENGINE;
  E.reset();
  E.newSession('Bench', '');
  const v = E.intakeBirth(j.birth, j.birth.resolved);
  if (v && v.ok === false) return { err: 'intake: ' + (v.errors || []).join(';') };
  const chart = E.computeChart();
  const tg = E.buildTraitGraph();
  const chartTop = Object.entries(tg.archetypePrior).sort((a, b) => b[1] - a[1])[0][0];
  if (j.chartScale !== undefined) { Object.keys(tg.archetypePrior).forEach(k => tg.archetypePrior[k] *= j.chartScale); E.store.put(E.KEYS.traitGraph, tg); }
  E.composePhase1Reveal();
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
  E.commitPhilosophy(j.phil);
  const res = E.runScoringPipeline();
  if (!res.ok) return { err: res.error };
  const sc = res.scoreCard;
  return { primary: sc.selectedPrimary, secondary: sc.selectedSecondary, conf: sc.confidence, chartTop, chartSrc: chart.source,
           margin: sc.ranked[0][1] - sc.ranked[1][1] };
}), jobs);

// ---- build the population ----
const users = [];
for (let i = 0; i < N; i++) {
  const T = ARCHS[i % 12], L = LEVELS[Math.floor(i / 12) % 4];
  const u = { i, T, level: L.name, birth: birth(), answers: answers(T, L.on), phil: dilemmas(T, L.c) };
  u.flipBirths = [birth(), birth(), birth()];
  u.retest = { answers: answers(T, L.on), phil: dilemmas(T, L.c) };
  users.push(u);
}
const jobs = [];
users.forEach(u => {
  jobs.push({ u: u.i, kind: 'full', birth: u.birth, answers: u.answers, phil: u.phil });
  u.flipBirths.forEach((bb, k) => jobs.push({ u: u.i, kind: 'flip' + k, birth: bb, answers: u.answers, phil: u.phil }));
  jobs.push({ u: u.i, kind: 'retest', birth: u.birth, answers: u.retest.answers, phil: u.retest.phil });
  jobs.push({ u: u.i, kind: 'nochart', birth: u.birth, answers: u.answers, phil: u.phil, chartScale: 0 });
  // what-if: chart turned down, not off
  jobs.push({ u: u.i, kind: 'c25', birth: u.birth, answers: u.answers, phil: u.phil, chartScale: 0.25 });
  jobs.push({ u: u.i, kind: 'c50', birth: u.birth, answers: u.answers, phil: u.phil, chartScale: 0.5 });
});
const t0 = Date.now();
const results = [];
for (let s = 0; s < jobs.length; s += 150) {
  const chunk = jobs.slice(s, s + 150);
  const r = await runBatch(chunk.map(j => ({ birth: j.birth, answers: j.answers, phil: j.phil, chartScale: j.chartScale })));
  r.forEach((x, k) => results.push(Object.assign({ u: chunk[k].u, kind: chunk[k].kind }, x)));
  process.stdout.write(`\r${results.length}/${jobs.length} runs`);
}
console.log(`  (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
await b.close(); srv.close();

// ---- score ----
const errs = results.filter(r => r.err);
const by = {}; results.forEach(r => { (by[r.u] = by[r.u] || {})[r.kind] = r; });
const pct = (a, n) => n ? +(100 * a / n).toFixed(1) : null;
const lv = {};
const confusion = {}; ARCHS.forEach(a => { confusion[a] = {}; ARCHS.forEach(b2 => confusion[a][b2] = 0); });
const dist = { all: {}, none: {} };
const chartTopDist = {};
const calib = {};
users.forEach(u => {
  const R = by[u.i]; if (!R || !R.full || R.full.err) return;
  const L = lv[u.level] = lv[u.level] || { n: 0, top1: 0, top2: 0, flipAny: 0, flipRuns: 0, flipChanged: 0, retestSame: 0, nochartTop1: 0, primaryIsChartTop: 0, conf: {} };
  L.n++;
  const f = R.full;
  ['c25', 'c50'].forEach(k => { if (R[k] && R[k].primary === u.T) L[k] = (L[k] || 0) + 1; });
  if (R.c25 && R.c25.primary === R.nochart.primary) L.c25AgreeText = (L.c25AgreeText || 0) + 1;
  const cb = (calib[f.conf] = calib[f.conf] || { n: 0, right: 0 }); if (u.level !== 'none') { cb.n++; if (f.primary === u.T) cb.right++; }
  if (f.primary === u.T) L.top1++;
  if (f.primary === u.T || f.secondary === u.T) L.top2++;
  if (R.nochart && R.nochart.primary === u.T) L.nochartTop1++;
  if (f.primary === f.chartTop) L.primaryIsChartTop++;
  let any = false;
  ['flip0', 'flip1', 'flip2'].forEach(k => { if (R[k] && !R[k].err) { L.flipRuns++; if (R[k].primary !== f.primary) { L.flipChanged++; any = true; } } });
  if (any) L.flipAny++;
  if (R.retest && R.retest.primary === f.primary) L.retestSame++;
  L.conf[f.conf] = (L.conf[f.conf] || 0) + 1;
  if (u.level !== 'none') confusion[u.T][f.primary]++;
  dist.all[f.primary] = (dist.all[f.primary] || 0) + 1;
  if (u.level === 'none') dist.none[f.primary] = (dist.none[f.primary] || 0) + 1;
  chartTopDist[f.chartTop] = (chartTopDist[f.chartTop] || 0) + 1;
});
const levels = {};
for (const [k, L] of Object.entries(lv)) levels[k] = {
  n: L.n, top1_pct: pct(L.top1, L.n), chart25_top1_pct: pct(L.c25 || 0, L.n), chart50_top1_pct: pct(L.c50 || 0, L.n), top2_pct: pct(L.top2, L.n), nochart_top1_pct: pct(L.nochartTop1, L.n),
  primary_equals_chart_pick_pct: pct(L.primaryIsChartTop, L.n),
  birthdate_flip_per_run_pct: pct(L.flipChanged, L.flipRuns), birthdate_flip_any_of3_pct: pct(L.flipAny, L.n),
  retest_same_primary_pct: pct(L.retestSame, L.n), confidence: L.conf
};
const sigRows = users.filter(u => u.level !== 'none').map(u => ({ T: u.T, f: by[u.i] && by[u.i].full })).filter(x => x.f && !x.f.err).sort((a, b) => a.f.margin - b.f.margin);
const marginQ = [0, 1, 2, 3].map(q => { const sl = sigRows.slice(Math.floor(q * sigRows.length / 4), Math.floor((q + 1) * sigRows.length / 4)); return { quartile: q + 1, minMargin: +sl[0].f.margin.toFixed(2), top1_pct: pct(sl.filter(x => x.f.primary === x.T).length, sl.length) }; });
const signal = users.filter(u => u.level !== 'none').map(u => by[u.i] && by[u.i].full).filter(x => x && !x.err);
const recall = {}; ARCHS.forEach(a => { const row = confusion[a]; const n = Object.values(row).reduce((s, x) => s + x, 0); recall[a] = pct(row[a], n); });
const predicted = {}; ARCHS.forEach(a => { predicted[a] = ARCHS.reduce((s, t) => s + confusion[t][a], 0); });

// bank keyword-friendliness: does an on-type sentence contain any keyword the scorer maps to its own archetype?
const html = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
const kwBlock = html.slice(html.indexOf('const KEYWORD_TO_ARCH = {'), html.indexOf('const SHADOW_MARKERS'));
const KW = {}; for (const m of kwBlock.replace(/\/\/.*$/gm, '').matchAll(/(?:'([a-z ]+)'|\b([a-z]+))\s*:\s*'([a-z]+)'/g)) (KW[m[3]] = KW[m[3]] || []).push(m[1] || m[2]);
const bankCoverage = {}; ARCHS.forEach(a => { const s = ON[a]; bankCoverage[a] = pct(s.filter(x => (KW[a] || []).some(k => x.toLowerCase().includes(k))).length, s.length); });
// which keywords fire on NEUTRAL text, and for whom
const neutralHits = {}; NEUTRAL.forEach(s => { for (const [a, ks] of Object.entries(KW)) ks.forEach(k => { if (s.toLowerCase().includes(k)) neutralHits[a + ':' + k] = (neutralHits[a + ':' + k] || 0) + 1; }); });

const report = {
  ran: new Date().toISOString(), users: N, runs: results.length, errors: errs.length, errorSample: errs.slice(0, 3),
  chartSources: results.reduce((m, r) => (r.chartSrc && (m[r.chartSrc] = (m[r.chartSrc] || 0) + 1), m), {}),
  chance_top1_pct: 8.3, chance_top2_pct: 16.7,
  levels,
  confidence_vs_correct_signal_users: calib,
  margin_quartile_accuracy_signal_users: marginQ,
  signal_users: { n: signal.length },
  recall_by_true_archetype_pct: recall, predicted_count_by_archetype_signal_users: predicted,
  primary_distribution_all: dist.all, primary_distribution_no_signal: dist.none, chart_top_distribution: chartTopDist,
  confusion_signal_users: confusion, bank_keyword_coverage_pct: bankCoverage, keywords_fired_by_neutral_bank: neutralHits, keyword_map: KW
};
fs.writeFileSync(OUT + 'results.json', JSON.stringify(report, null, 1));
console.log(JSON.stringify({ calib, marginQ, errors: report.errors, errorSample: report.errorSample, chartSources: report.chartSources, levels, recall, predicted, noSignal: dist.none, bankCoverage, neutralHits }, null, 1));

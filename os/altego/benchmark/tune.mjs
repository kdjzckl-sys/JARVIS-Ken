// Archetype-test benchmark: N synthetic users through the REAL Alt. Ego scoring engine.
//   node os/altego/benchmark/tune.mjs [N=2000]  -- picks the chart weight; see REPORT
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


// ---- pass 1: population mean of the chart prior over 5,000 random births ----
const births = Array.from({ length: 5000 }, birth);
const priors = [];
for (let s = 0; s < births.length; s += 250) {
  priors.push(...await p.evaluate(bs => bs.map(bb => {
    const E = ENGINE; E.reset(); E.newSession('Bench', '');
    E.intakeBirth(bb, bb.resolved); E.computeChart(); return E.buildTraitGraph().archetypePrior;
  }), births.slice(s, s + 250)));
}
const MEAN = {}; ARCHS.forEach(a => MEAN[a] = +(priors.reduce((t, x) => t + (x[a] || 0), 0) / priors.length).toFixed(3));
console.log('CHART_PRIOR_MEAN', JSON.stringify(MEAN));

// ---- pass 2: variants on one population ----
const VARIANTS = [
  { k: 'now', scale: 1, center: false }, { k: 'x0.25', scale: 0.25, center: false },
  { k: 'c x1', scale: 1, center: true }, { k: 'c x0.5', scale: 0.5, center: true },
  { k: 'c x0.35', scale: 0.35, center: true }, { k: 'c x0.25', scale: 0.25, center: true },
  { k: 'c x0.15', scale: 0.15, center: true }, { k: 'off', scale: 0, center: false }
];
const users = [];
for (let i = 0; i < N; i++) {
  const T = ARCHS[i % 12], L = LEVELS[Math.floor(i / 12) % 4];
  users.push({ i, T, level: L.name, birth: birth(), flip: birth(), answers: answers(T, L.on), phil: dilemmas(T, L.c) });
}
const jobs = [];
users.forEach(u => VARIANTS.forEach(v => {
  jobs.push({ u: u.i, v: v.k, birth: u.birth, answers: u.answers, phil: u.phil, scale: v.scale, center: v.center });
  jobs.push({ u: u.i, v: v.k + '#flip', birth: u.flip, answers: u.answers, phil: u.phil, scale: v.scale, center: v.center });
}));
const res = [];
for (let s = 0; s < jobs.length; s += 200) {
  const chunk = jobs.slice(s, s + 200);
  const r = await p.evaluate(([js, M]) => js.map(j => {
    const E = ENGINE; E.reset(); E.newSession('Bench', '');
    E.intakeBirth(j.birth, j.birth.resolved); E.computeChart();
    const tg = E.buildTraitGraph();
    Object.keys(tg.archetypePrior).forEach(k => { tg.archetypePrior[k] = ((tg.archetypePrior[k] || 0) - (j.center ? M[k] : 0)) * j.scale; });
    E.store.put(E.KEYS.traitGraph, tg);
    E.composePhase1Reveal();
    E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
    E.commitPhilosophy(j.phil);
    const o = E.runScoringPipeline(); return o.ok ? o.scoreCard.selectedPrimary : 'ERR';
  }), [chunk, MEAN]);
  r.forEach((x, k) => res.push({ ...chunk[k], primary: x }));
  process.stdout.write(`\r${res.length}/${jobs.length}`);
}
await b.close(); srv.close();
const get = {}; res.forEach(r => { get[r.u + '|' + r.v] = r.primary; });
const rows = [];
VARIANTS.forEach(v => {
  const row = { variant: v.k };
  LEVELS.forEach(L => {
    const us = users.filter(u => u.level === L.name);
    row[L.name] = +(100 * us.filter(u => get[u.i + '|' + v.k] === u.T).length / us.length).toFixed(1);
  });
  row.flip = +(100 * users.filter(u => get[u.i + '|' + v.k] !== get[u.i + '|' + v.k + '#flip']).length / users.length).toFixed(1);
  const sig = users.filter(u => u.level !== 'none');
  const cnt = {}; sig.forEach(u => { const x = get[u.i + '|' + v.k]; cnt[x] = (cnt[x] || 0) + 1; });
  row.maxShare = +(100 * Math.max(...Object.values(cnt)) / sig.length).toFixed(1);
  row.minShare = +(100 * Math.min(...ARCHS.map(a => cnt[a] || 0)) / sig.length).toFixed(1);
  const none = users.filter(u => u.level === 'none'); const nc = {}; none.forEach(u => { const x = get[u.i + '|' + v.k]; nc[x] = (nc[x] || 0) + 1; });
  row.noSignalTop = Object.entries(nc).sort((a, b) => b[1] - a[1]).slice(0, 2).map(([a, n]) => a + ' ' + Math.round(100 * n / none.length) + '%').join(', ');
  rows.push(row);
});
console.log('\n'); console.table(rows);
fs.writeFileSync(OUT + 'tune-results.json', JSON.stringify({ ran: new Date().toISOString(), N, MEAN, rows }, null, 1));

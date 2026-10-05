// Alt. Ego SECONDARY-archetype benchmark: two planted types per user, real ENGINE.
//
//   node os/altego/benchmark/blend.mjs plan [perCell=8]                -> build users, print grid/size, no browser
//   node os/altego/benchmark/blend.mjs run  [perCell=8] [workers=6]    -> writes runs/blend-<stamp>.json
//   node os/altego/benchmark/blend.mjs freeze <runs/blend-file.json>   -> makes it BLEND_BASELINE.json
//   node os/altego/benchmark/blend.mjs compare [runs/blend-file.json]  -> latest (or given) vs BLEND_BASELINE
//   ALTEGO_ROOT=<worktree> points it at another checkout (same as benchmark.mjs).
//
// Grid: ordered pair (A primary, B secondary; A != B, B != A's shadow_pair as the engine reads it)
//   x written-answer split on-type A/B {6/2, 5/3, 4/4, 4/2, 3/3} (rest NEUTRAL)
//   x dilemma consistency {0, .5, 1} (consistent picks maximize 0.65*aff[A] + 0.35*aff[B])
//   x birth time known/unknown.  132 pairs x 5 x 3 x 2 = 3,960 cells; 8/cell = 31,680 users, one run each.
// Birth is random inside a cell and independent of A/B. Seeded per cell: a diff between runs is the code.
//
// What it can claim: whether the engine recovers a planted A-then-B ordering from bank.mjs text and
// map-consistent dilemmas. What it cannot: whether real people's secondary is what they'd endorse.
// 4/4 has no "true" order, so it is scored on pair-either only in the headline (still reported per metric).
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

const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-').replace(/\\/g, '/').replace(/\/$/, '');
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const RUNS = DIR + (process.env.BANK === '2' ? 'runs-bank2/' : 'runs/');
const BASE_FILE = DIR + 'BLEND_BASELINE' + SFX + '.json';
const cmd = process.argv[2] || 'run';
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const SPLITS = [[6, 2], [5, 3], [4, 4], [4, 2], [3, 3]];
const CONS = [0, 0.5, 1];
const TIMES = ['known', 'unknown'];
const METRICS = ['primary', 'secondary', 'both', 'pairEither', 'secGivenPrim'];

function wilson(k, n) {
  if (!n) return { pct: null, lo: null, hi: null, n };
  const z = 1.96, p = k / n, d = 1 + z * z / n;
  const c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  const r = x => +(100 * x).toFixed(2);
  return { pct: r(p), lo: r(c - h), hi: r(c + h), n };
}

if (cmd === 'freeze') {
  const f = process.argv[3]; if (!f) throw new Error('freeze <runs/blend-file.json>');
  fs.copyFileSync(path.resolve(f), BASE_FILE);
  console.log('BLEND_BASELINE.json <- ' + f);
  process.exit(0);
}
if (cmd === 'compare') {
  const latest = process.argv[3] || RUNS + fs.readdirSync(RUNS).filter(x => x.startsWith('blend-') && x.endsWith('.json')).sort().pop();
  const A = JSON.parse(fs.readFileSync(BASE_FILE, 'utf8')), B = JSON.parse(fs.readFileSync(latest, 'utf8'));
  console.log(`blend baseline ${A.meta.appCommit} (${A.meta.ran})  vs  ${B.meta.appCommit}${B.meta.appDirty ? '+dirty' : ''} (${B.meta.ran})`);
  const line = (label, a, b) => {
    const sig = a && b && (b.lo > a.hi || b.hi < a.lo);
    console.log(label.padEnd(36), String(a.pct).padStart(6), '->', String(b.pct).padStart(6), sig ? (b.pct > a.pct ? '  BETTER' : '  WORSE') : '  same within CI');
  };
  METRICS.forEach(m => line('HEADLINE ' + m, A.headline[m], B.headline[m]));
  SPLITS.forEach(s => line('both @ ' + s.join('/'), A.bySplit[s.join('/')].both, B.bySplit[s.join('/')].both));
  CONS.forEach(c => line('both @ cons ' + c, A.byConsistency[c].both, B.byConsistency[c].both));
  ARCHS.forEach(t => line('secondary recall ' + t, A.bySecondaryType[t].secondary, B.bySecondaryType[t].secondary));
  const worse = Object.keys(A.cells).filter(k => B.cells[k] && B.cells[k].pairEither.hi < A.cells[k].pairEither.lo);
  console.log(`cells significantly worse (pairEither): ${worse.length}/${Object.keys(A.cells).length}` + (worse.length ? '  e.g. ' + worse.slice(0, 5).join(', ') : ''));
  process.exit(worse.length ? 2 : 0);
}
if (cmd !== 'run' && cmd !== 'plan') throw new Error('usage: blend.mjs plan|run|freeze|compare');

// ---------------- build users (no browser) ----------------
const perCell = +(process.argv[3] || 8);
const WORKERS = +(process.argv[4] || 6);
const APP = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
// shadow_pair per archetype, parsed from source so `plan` needs no browser; `run` re-checks it against the live ENGINE.
function parseShadowPairs(src) {
  const sp = {};
  ARCHS.forEach(a => {
    const m = src.match(new RegExp('\\b' + a + "\\s*:\\s*\\{[^]*?shadow_pair\\s*:\\s*'([a-z_]+)'"));
    if (!m) throw new Error('shadow_pair not found for ' + a);
    sp[a] = m[1];
  });
  return sp;
}
const SHADOW_PAIR = parseShadowPairs(APP);
const PAIRS = [];
ARCHS.forEach(a => ARCHS.forEach(b => { if (a !== b && b !== SHADOW_PAIR[a]) PAIRS.push([a, b]); }));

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
function makeUser(r, A, B, nA, nB, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
  const d = 1 + Math.floor(r() * dim), city = pick(CITIES);
  const birth = { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
                  birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  const idx = [0, 1, 2, 3, 4, 5, 6, 7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const who = {}; idx.forEach((pos, k) => { who[pos] = k < nA ? A : (k < nA + nB ? B : null); });
  const answers = [0, 1, 2, 3, 4, 5, 6, 7].map(i => who[i] ? pick(ON[who[i]]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => {
    if (r() < c) {
      const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * (0.65 * ((PHIL.affinity[f] || {})[A] || 0) + 0.35 * ((PHIL.affinity[f] || {})[B] || 0)), 0));
      const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id;
    } else phil[it.id] = pick(it.options).id;
  });
  return { birth, answers, phil };
}

const cells = [];
PAIRS.forEach(([A, B]) => SPLITS.forEach(([nA, nB], si) => CONS.forEach((c, ci) => TIMES.forEach((time, mi) => {
  const ai = ARCHS.indexOf(A), bi = ARCHS.indexOf(B);
  cells.push({ key: `${A}>${B}|${nA}/${nB}|${c}|${time}`, A, B, nA, nB, c, time, seed: 7000003 * (ai + 1) + 130003 * (bi + 1) + 1009 * si + 31 * ci + mi });
}))));
const users = [];
cells.forEach((cell, cIdx) => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ cIdx, ...makeUser(r, cell.A, cell.B, cell.nA, cell.nB, cell.c, cell.time) }); });
console.log(`${PAIRS.length} ordered pairs x ${SPLITS.length} splits x ${CONS.length} consistency x ${TIMES.length} birth-time = ${cells.length} cells x ${perCell} = ${users.length} users, ${users.length} pipeline runs, ${WORKERS} workers`);

if (cmd === 'plan') {
  const excluded = ARCHS.filter(a => ARCHS.includes(SHADOW_PAIR[a])).map(a => a + '!>' + SHADOW_PAIR[a]);
  console.log('shadow_pair values:', JSON.stringify(SHADOW_PAIR));
  console.log('pairs excluded by shadow rule:', excluded.length ? excluded.join(', ') : 'none (shadow_pair names a shadow, not an archetype, so the engine\'s secondary exclusion never fires)');
  const u = users[0], cell = cells[u.cIdx];
  console.log('sample cell', cell.key, '| answers:', u.answers.map(a => a.slice(0, 40)).join(' || '));
  console.log('sample dilemmas answered:', Object.keys(u.phil).length, '| birth', u.birth.rawDate, u.birth.rawTime || '(unknown)', u.birth.rawPlaceText);
  const est = users.length / (100440 * 3) * 1234;
  console.log(`estimated runtime at 6 workers: ~${Math.max(1, Math.round(est / 60))} min pipeline + ~1 min browser startup`);
  process.exit(0);
}

// ---------------- run ----------------
const require = createRequire(ROOT + '/server/package.json');
const pw = require('playwright');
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
// The engine's own shadow pairs must match what `plan` parsed, or the grid is wrong.
const live = await pages[0].evaluate(() => {
  const src = (typeof ARCHETYPES === 'object' && ARCHETYPES) || (ENGINE.ARCHETYPES) || null;
  return src ? Object.fromEntries(Object.entries(src).map(([k, v]) => [k, v.shadow_pair])) : null;
});
if (live) {
  const diff = ARCHS.filter(a => live[a] !== SHADOW_PAIR[a]);
  if (diff.length) { console.error('shadow_pair mismatch between source parse and live ENGINE: ' + diff.join(', ')); process.exit(3); }
} else console.log('note: ARCHETYPES not reachable from page scope; using source-parsed shadow pairs');

const one = jobs => jobs.map(j => {
  const E = ENGINE; E.reset(); E.newSession('Bench', '');
  const v = E.intakeBirth(j.birth, j.birth.resolved); if (v && v.ok === false) return { err: 'intake' };
  E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal();
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
  E.commitPhilosophy(j.phil);
  const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
  const sc = o.scoreCard;
  const res = { p: sc.selectedPrimary, s: sc.selectedSecondary, sh: sc.selectedShadow, m: +(sc.ranked[0][1] - sc.ranked[1][1]).toFixed(3) };
  if (j.diag) { // BLEND_DIAG=1: raw components so the secondary failure can be attributed
    const g = k => { try { return JSON.parse(localStorage.getItem('altego.' + k)); } catch (e) { return null; } };
    const tg = g('traitGraph'), ex = g('phase2Extraction'), ph = g('philProfile');
    res.d = { rank: sc.ranked.map(x => x[0]), fs: Object.fromEntries(sc.ranked.map(x => [x[0], +x[1].toFixed(4)])),
              chart: tg && tg.archetypePrior, kw: ex && ex.archetypeUpdates, phil: ph && ph.archetypePrior };
  }
  return res;
});
const out = new Array(users.length);
const CHUNK = 200;
let next = 0, done = 0;
const t0 = Date.now();
await Promise.all(pages.map(async pg => {
  while (next < users.length) {
    const s = next; next += CHUNK;
    const slice = users.slice(s, s + CHUNK);
    const DIAG = !!process.env.BLEND_DIAG;
    const res = await pg.evaluate(`(${one.toString()})(${JSON.stringify(slice.map(u => ({ birth: u.birth, answers: u.answers, phil: u.phil, diag: DIAG })))})`);
    slice.forEach((u, k) => { out[s + k] = res[k]; });
    done += slice.length;
    if (done % 5000 < CHUNK) { const el = (Date.now() - t0) / 1000; process.stdout.write(`\r${done}/${users.length} users  ${el.toFixed(0)}s  eta ${(el / done * (users.length - done)).toFixed(0)}s   `); }
  }
}));
await browser.close(); srv.close();
const secs = (Date.now() - t0) / 1000;
console.log(`\ndone in ${secs.toFixed(0)}s`);

// ---------------- aggregate ----------------
const cnt = () => ({ n: 0, primary: 0, secondary: 0, both: 0, pairEither: 0, primN: 0, secGivenPrim: 0 });
const add = (a, r) => { a.n++; a.primary += r.primary; a.secondary += r.secondary; a.both += r.both; a.pairEither += r.pairEither; if (r.primary) { a.primN++; a.secGivenPrim += r.secondary; } };
const fin = a => ({ primary: wilson(a.primary, a.n), secondary: wilson(a.secondary, a.n), both: wilson(a.both, a.n), pairEither: wilson(a.pairEither, a.n), secGivenPrim: wilson(a.secGivenPrim, a.primN) });
const G = { all: cnt(), ordered: cnt(), split: {}, c: {}, time: {}, B: {}, A: {}, cells: {} };
const secPredicted = {}, swapped = { n: 0, k: 0 };
let errors = 0;
users.forEach((u, i) => {
  const cell = cells[u.cIdx], f = out[i];
  if (!f || f.err) { errors++; return; }
  const r = { primary: f.p === cell.A ? 1 : 0, secondary: f.s === cell.B ? 1 : 0 };
  r.both = r.primary && r.secondary ? 1 : 0;
  r.pairEither = (f.p === cell.A && f.s === cell.B) || (f.p === cell.B && f.s === cell.A) ? 1 : 0;
  const bump = (m, k) => add(m[k] = m[k] || cnt(), r);
  add(G.all, r); if (cell.nA !== cell.nB) add(G.ordered, r);
  bump(G.split, cell.nA + '/' + cell.nB); bump(G.c, cell.c); bump(G.time, cell.time); bump(G.B, cell.B); bump(G.A, cell.A); bump(G.cells, cell.key);
  secPredicted[f.s] = (secPredicted[f.s] || 0) + 1;
  if (cell.nA !== cell.nB) { swapped.n++; if (f.p === cell.B && f.s === cell.A) swapped.k++; }
});
const mapFin = m => Object.fromEntries(Object.entries(m).map(([k, v]) => [k, fin(v)]));
let appCommit = '?', appDirty = false;
try { appCommit = execSync('git -C "' + ROOT + '" rev-parse --short HEAD').toString().trim(); appDirty = execSync('git -C "' + ROOT + '" status --porcelain alt-ego-app.html').toString().trim() !== ''; } catch (e) {}
const report = {
  meta: { ran: new Date().toISOString(), root: ROOT, appCommit, appDirty, users: users.length, perCell, cells: cells.length, pairs: PAIRS.length, errors, seconds: Math.round(secs),
          grid: { splitsAonB: SPLITS.map(s => s.join('/')), dilemmaConsistency: CONS, birthTime: TIMES, dilemmaBlend: '0.65*A + 0.35*B', shadowPair: SHADOW_PAIR },
          definition: 'headline = all users; headlineOrdered excludes the 4/4 split (no true order). Chance: primary 8.33%, secondary 8.33%, both 0.76%, pairEither 1.52%.' },
  headline: fin(G.all), headlineOrdered: fin(G.ordered),
  swappedOrder: wilson(swapped.k, swapped.n),
  bySplit: mapFin(G.split), byConsistency: mapFin(G.c), byBirthTime: mapFin(G.time),
  bySecondaryType: mapFin(G.B), byPrimaryType: mapFin(G.A),
  secondaryPredictedShare: Object.fromEntries(ARCHS.map(a => [a, wilson(secPredicted[a] || 0, users.length - errors)])),
  cells: mapFin(G.cells)
};
fs.mkdirSync(RUNS, { recursive: true });
if (process.env.BLEND_DIAG) {
  const rows = users.map((u, i) => { const c = cells[u.cIdx], f = out[i]; return f && !f.err ? { A: c.A, B: c.B, split: c.nA + '/' + c.nB, c: c.c, time: c.time, p: f.p, s: f.s, ...f.d } : null; }).filter(Boolean);
  fs.writeFileSync(RUNS + 'diag-blend.json', JSON.stringify(rows));
  console.log('diag rows -> runs/diag-blend.json (' + rows.length + ')');
}
const file = RUNS + 'blend-' + report.meta.ran.replace(/[:.]/g, '-') + '-' + appCommit + (appDirty ? '-dirty' : '') + '.json';
fs.writeFileSync(file, JSON.stringify(report));
const h = report.headline, ho = report.headlineOrdered, P = x => x.pct;
console.log(`ALL      primary ${P(h.primary)}  secondary ${P(h.secondary)}  both ${P(h.both)}  pairEither ${P(h.pairEither)}  sec|prim ${P(h.secGivenPrim)}  (n=${h.primary.n}, errors ${errors})`);
console.log(`ORDERED  primary ${P(ho.primary)}  secondary ${P(ho.secondary)}  both ${P(ho.both)}  pairEither ${P(ho.pairEither)}  sec|prim ${P(ho.secGivenPrim)}  swapped A<->B ${report.swappedOrder.pct}`);
console.log('by split (both / pairEither / sec|prim):', SPLITS.map(s => { const x = report.bySplit[s.join('/')]; return s.join('/') + ' ' + P(x.both) + '/' + P(x.pairEither) + '/' + P(x.secGivenPrim); }).join('  '));
console.log('by consistency (both / sec|prim):', CONS.map(c => c + ' ' + P(report.byConsistency[c].both) + '/' + P(report.byConsistency[c].secGivenPrim)).join('  '));
console.log('secondary recall by type:', ARCHS.map(t => t + ' ' + P(report.bySecondaryType[t].secondary)).join(' | '));
console.log('secondary predicted share:', ARCHS.map(a => a + ' ' + report.secondaryPredictedShare[a].pct).join(' | '));
console.log('wrote ' + file);

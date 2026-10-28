// R3 (rebuild 2026-10-28): the shortest test that holds accuracy with the chart ON.
//
//   BANK=1|2 node os/altego/benchmark/r3sim.mjs [perCell=2] [workers=2]   -> runs-r3/<stamp>-<commit>-bankN-R3.json
//   ALTEGO_ROOT=<worktree>  (default altego-wt/cappin = live tip 1b65457)
//
// Grid: true archetype (12) x on-type written answers 0..8 (9) x dilemma consistency (5) x birth time
// known/unknown (2) = 1,080 cells. Per user ONE answer set, scored under:
//   base   off  = no birth data (live since 10-08), on = birth data, flip = same answers + another birth
//   N      written prompts kept: 8 / 6 / 4 / 2  (the extractor ignores promptId, and on-type answers sit at
//          random positions, so "first N" = "any N": the sim can measure HOW MANY prompts, not WHICH)
//   K      quick-pick dilemmas answered in items.json order: 0 / 4 / 8 / 12 / 16 / 20
// Adaptive stop is computed from the K checkpoints, the way earlystop.mjs does.
// Each base is computed once per user and its ENGINE store snapshotted, then restored per variant
// (same trick as the app's _probeMargin); a fresh-reset spot check proves the shortcut is exact.
// Synthetic users only: this measures recovery of a type built into the answers, not real-person truth.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';

const HELD = process.env.BANK === '2';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/cappin').replace(/\\/g, '/').replace(/\/$/, '');
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const RUNS = DIR + 'runs-r3/';
const perCell = +(process.argv[2] || 2);
const WORKERS = +(process.argv[3] || 2);
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0, 1, 2, 3, 4, 5, 6, 7, 8], CONS = [0, 0.25, 0.5, 0.75, 1], TIMES = ['known', 'unknown'];
const NS = [8, 6, 4, 2], KS = [0, 4, 8, 12, 16, 20], BASES = ['off', 'on', 'flip'];

function wilson(k, n) {
  if (!n) return { pct: null, lo: null, hi: null, n };
  const z = 1.96, p = k / n, d = 1 + z * z / n;
  const c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  const r = x => +(100 * x).toFixed(2);
  return { pct: r(p), lo: r(c - h), hi: r(c + h), n };
}
// paired difference of two 0/1 vectors: mean (pts) and 95% CI
function paired(a, b) {
  const n = a.length; if (!n) return null;
  const d = a.map((x, i) => b[i] - x), m = d.reduce((s, x) => s + x, 0) / n;
  const sd = Math.sqrt(d.reduce((s, x) => s + (x - m) ** 2, 0) / Math.max(1, n - 1));
  const r = x => +(100 * x).toFixed(2);
  return { diff: r(m), lo: r(m - 1.96 * sd / Math.sqrt(n)), hi: r(m + 1.96 * sd / Math.sqrt(n)), n };
}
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
const ORDER = PHIL.items.map(it => it.id);
const pad = n => String(n).padStart(2, '0');
function makeUser(r, T, on, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const birth = () => {
    const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
    const d = 1 + Math.floor(r() * dim), city = pick(CITIES);
    return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
             birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  };
  const idx = [0, 1, 2, 3, 4, 5, 6, 7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, on));
  const answers = [0, 1, 2, 3, 4, 5, 6, 7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => {
    if (r() < c) {
      const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0));
      const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id;
    } else phil[it.id] = pick(it.options).id;
  });
  return { birth: birth(), flipBirth: birth(), answers, phil };
}

const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => TIMES.forEach((time, mi) =>
  cells.push({ T, on, c, time, seed: 9100003 * (ti + 1) + 10007 * on + 101 * ci + 7 * mi + (HELD ? 29 : 0) })))));
const users = [];
cells.forEach((cell, cIdx) => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ cIdx, T: cell.T, on: cell.on, c: cell.c, time: cell.time, ...makeUser(r, cell.T, cell.on, cell.c, cell.time) }); });
const VAR = []; BASES.forEach(b => NS.forEach(n => KS.forEach(k => VAR.push({ b, n, k }))));
const vi = (b, n, k) => VAR.findIndex(v => v.b === b && v.n === n && v.k === k);
console.log(`${HELD ? 'BANK 2 (held-out)' : 'BANK 1'}: ${cells.length} cells x ${perCell} = ${users.length} users, ${users.length * VAR.length} pipeline runs, ${WORKERS} workers, root ${ROOT}`);

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]); const f = path.join(ROOT, u === '/' ? '/alt-ego-app.html' : u);
  if (!f.startsWith(path.normalize(ROOT)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s);
});
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const base = 'http://127.0.0.1:' + srv.address().port;
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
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

// In-page. job = { u: {birth, flipBirth, answers, phil}, VAR, ORDER, fresh } -> [{p, m}] per VAR.
const one = (jobs) => jobs.map(j => {
  const E = ENGINE, keys = Object.values(E.KEYS);
  const snap = () => keys.map(k => [k, E.store.get(k)]);
  const restore = s => s.forEach(([k, v]) => { if (v === null || v === undefined) E.store.del(k); else E.store.put(k, v); });
  const mk = b => {
    E.reset(); E.newSession('Bench', '');
    if (b === 'off') { const tg = E.buildTraitGraph(); if (!tg || tg.source !== 'none') throw new Error('no neutral graph'); }
    else { const bd = b === 'on' ? j.u.birth : j.u.flipBirth; const v = E.intakeBirth(bd, bd.resolved); if (v && v.ok === false) throw new Error('intake'); E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal(); }
    return snap();
  };
  const score = (n, k) => {
    for (let i = 0; i < n; i++) E.captureAnswer(E.PHASE2_PROMPTS[i].id, j.u.answers[i]);
    const ph = {}; j.ORDER.slice(0, k).forEach(id => { ph[id] = j.u.phil[id]; }); E.commitPhilosophy(ph);
    const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
    const r = o.scoreCard.ranked; return { p: o.scoreCard.selectedPrimary, m: +(r[0][1] - r[1][1]).toFixed(4) };
  };
  try {
    const S = {}; ['off', 'on', 'flip'].forEach(b => { S[b] = mk(b); });
    const res = j.VAR.map(v => { restore(S[v.b]); return score(v.n, v.k); });
    if (j.fresh) { // shortcut check: fresh reset path for (on, 8, 20) and (off, 4, 12)
      const chk = [['on', 8, 20], ['off', 4, 12]].map(([b, n, k]) => { mk(b); return score(n, k).p; });
      res.push({ fresh: chk });
    }
    return res;
  } catch (e) { return [{ err: String(e) }]; }
});

const out = new Array(users.length);
const CHUNK = 20;
let next = 0, done = 0;
const t0 = Date.now();
await Promise.all(pages.map(async pg => {
  while (next < users.length) {
    const s = next; next += CHUNK;
    const slice = users.slice(s, s + CHUNK);
    const jobs = slice.map((u, k) => ({ u: { birth: u.birth, flipBirth: u.flipBirth, answers: u.answers, phil: u.phil }, VAR, ORDER, fresh: (s + k) % 50 === 0 }));
    const res = await pg.evaluate(`(${one.toString()})(${JSON.stringify(jobs)})`);
    slice.forEach((u, k) => { out[s + k] = res[k]; });
    done += slice.length;
    if (done % 200 < CHUNK) { const el = (Date.now() - t0) / 1000; process.stdout.write(`\r${done}/${users.length} users  ${el.toFixed(0)}s  eta ${(el / done * (users.length - done)).toFixed(0)}s   `); }
  }
}));
await browser.close(); srv.close();
const secs = (Date.now() - t0) / 1000;
console.log(`\ndone in ${secs.toFixed(0)}s`);

// ---------------- aggregate ----------------
const ok = users.map((u, i) => ({ u, r: out[i] })).filter(x => x.r && x.r.length >= VAR.length && !x.r.slice(0, VAR.length).some(v => !v || v.err));
const errors = users.length - ok.length;
let freshChecked = 0, freshMismatch = 0;
ok.forEach(x => { const f = x.r[VAR.length]; if (f && f.fresh) { freshChecked++; if (f.fresh[0] !== x.r[vi('on', 8, 20)].p) freshMismatch++; if (f.fresh[1] !== x.r[vi('off', 4, 12)].p) freshMismatch++; } });
const sig = ok.filter(x => x.u.on >= 1 || x.u.c > 0);
const noSig = ok.filter(x => x.u.on === 0 && x.u.c === 0);

// A "structure" = base + N + stopping rule. stop(x) -> K the user ends at.
const fixedK = k => () => k;
const adaptive = (cps, th) => (x, b, n) => { for (const k of cps) if (x.r[vi(b, n, k)].m >= th) return k; return 20; };
const pickOf = (x, b, n, rule) => { const k = rule(x, b, n); return { p: x.r[vi(b, n, k)].p, k }; };
const LIVE = { b: 'off', n: 8, rule: adaptive([8, 12, 16], 0.4), label: 'LIVE: no chart, 8 prompts, stop 8/12/16 @0.4' };
const hit = (grp, s) => grp.map(x => pickOf(x, s.b, s.n, s.rule).p === x.u.T ? 1 : 0);
const evalS = (s) => {
  const h = hit(sig, s), live = hit(sig, LIVE);
  const ks = sig.map(x => pickOf(x, s.b, s.n, s.rule).k);
  const sameLive = sig.filter(x => pickOf(x, s.b, s.n, s.rule).p === pickOf(x, LIVE.b, LIVE.n, LIVE.rule).p).length;
  const out = { label: s.label, top1: wilson(h.reduce((a, b) => a + b, 0), h.length), vsLive: paired(live, h),
    sameAsLive: wilson(sameLive, sig.length), avgDilemmas: +(ks.reduce((a, b) => a + b, 0) / ks.length).toFixed(2) };
  if (s.b === 'on') {   // birth-date flip: same answers, different birth -> different result?
    const fl = sig.filter(x => pickOf(x, 'on', s.n, s.rule).p !== pickOf(x, 'flip', s.n, s.rule).p).length;
    out.flip = wilson(fl, sig.length);
    ['known', 'unknown'].forEach(t => { const g = sig.filter(x => x.u.time === t); const hh = hit(g, s); out['top1_time_' + t] = wilson(hh.reduce((a, b) => a + b, 0), g.length); });
  }
  // no-signal users: what does the structure hand them? (share of the single most common pick)
  const ns = {}; noSig.forEach(x => { const p = pickOf(x, s.b, s.n, s.rule).p; ns[p] = (ns[p] || 0) + 1; });
  const top = Object.entries(ns).sort((a, b) => b[1] - a[1])[0];
  out.noSignalModal = top ? `${top[0]} ${(100 * top[1] / noSig.length).toFixed(1)}% (n=${noSig.length}, ${Object.keys(ns).length} distinct)` : null;
  return out;
};

const STRUCTS = [];
['off', 'on'].forEach(b => NS.forEach(n => {
  STRUCTS.push({ b, n, rule: fixedK(20), label: `${b} N=${n} K=20 (all dilemmas)` });
  STRUCTS.push({ b, n, rule: adaptive([8, 12, 16], 0.4), label: `${b} N=${n} stop 8/12/16 @0.4` });
  [[4, 8, 12, 16], [4, 8, 12], [8, 12]].forEach(cps => [0.3, 0.4, 0.5, 0.6].forEach(th =>
    STRUCTS.push({ b, n, rule: adaptive(cps, th), label: `${b} N=${n} stop ${cps.join('/')} @${th}` })));
  [8, 12].forEach(k => STRUCTS.push({ b, n, rule: fixedK(k), label: `${b} N=${n} K=${k} fixed` }));
}));
const results = STRUCTS.map(evalS);

let appCommit = 'unknown';
try { appCommit = execSync('git -C "' + ROOT + '" rev-parse --short HEAD').toString().trim(); } catch (_e) {}
const report = {
  meta: { ran: new Date().toISOString(), bank: HELD ? 2 : 1, perCell, users: users.length, signalUsers: sig.length, noSignalUsers: noSig.length,
          errors, freshChecked, freshMismatch, seconds: Math.round(secs), appRoot: ROOT, appCommit, dilemmaOrder: 'items.json',
          note: 'extractor ignores promptId: N measures how many written prompts, not which' },
  live: evalS(LIVE), structures: results
};
fs.mkdirSync(RUNS, { recursive: true });
const file = RUNS + report.meta.ran.replace(/[:.]/g, '-') + '-' + appCommit + '-bank' + (HELD ? 2 : 1) + '-' + (process.env.TAG || 'R3') + '.json';
fs.writeFileSync(file, JSON.stringify(report, null, 1));
console.log('wrote', file);
console.log(`errors ${errors}, fresh-path check ${freshMismatch} mismatches in ${freshChecked * 2}`);
const fmt = r => `${r.label.padEnd(36)} top1 ${String(r.top1.pct).padStart(5)} [${r.top1.lo}-${r.top1.hi}]  vsLive ${String(r.vsLive.diff).padStart(6)} [${r.vsLive.lo},${r.vsLive.hi}]  sameLive ${String(r.sameAsLive.pct).padStart(5)}  K~${r.avgDilemmas}` + (r.flip ? `  flip ${r.flip.pct}` : '');
console.log(fmt(report.live));
results.filter(r => / K=20 | stop 8\/12\/16 @0.4| stop 4\/8\/12\/16 @0.4/.test(r.label)).forEach(r => console.log(fmt(r)));

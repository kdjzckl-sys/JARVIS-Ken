// R3 parity, CHART ON: rebuilds benchmark.mjs's users (same seeds/generator) and runs them through the
// vm ENGINE of a given app root, then compares to a stored Chromium run of the same commit.
//   ALTEGO_ROOT=<export of 322b282> node os/altego/benchmark/r3parity-chart.mjs runs/<file>.json [cellsLimit]
import fs from 'node:fs';
import * as BANK1 from './bank.mjs';
import { loadEngine } from './r3vm.mjs';
const ROOT = process.env.ALTEGO_ROOT;
const stored = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const LIMIT = +(process.argv[3] || 1e9);
const perCell = stored.meta.perCell;
const { ON, NEUTRAL } = BANK1;
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0,1,2,3,4,5,6,7,8], CONS = [0,0.25,0.5,0.75,1], TIMES = ['known','unknown'];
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
const pad = n => String(n).padStart(2, '0');
function makeUser(r, T, on, c, time) {
  const pick = a => a[Math.floor(r() * a.length)];
  const birth = () => {
    const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31,28,31,30,31,30,31,31,30,31,30,31][m - 1];
    const d = 1 + Math.floor(r() * dim), city = pick(CITIES);
    return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
             birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } };
  };
  const answers = () => {
    const idx = [0,1,2,3,4,5,6,7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
    const onSet = new Set(idx.slice(0, on));
    return [0,1,2,3,4,5,6,7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  };
  const dilemmas = () => { const out = {}; PHIL.items.forEach(it => {
    if (r() < c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); out[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; }
    else out[it.id] = pick(it.options).id; }); return out; };
  const b0 = birth(), a0 = answers(), d0 = dilemmas();
  return { birth: b0, answers: a0, phil: d0, flipBirth: birth(), retestAnswers: answers(), retestPhil: dilemmas() };
}
const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => TIMES.forEach((time, mi) => cells.push({ key: `${T}|${on}|${c}|${time}`, T, on, c, time, seed: 1000003 * (ti + 1) + 10007 * on + 101 * ci + mi })))));
const { ENGINE: E } = loadEngine(ROOT); await E.loadPhilosophy();
const run = (b, ans, ph) => { E.reset(); E.newSession('Bench', ''); E.intakeBirth(b, b.resolved); E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal();
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, ans[i])); E.commitPhilosophy(ph); const o = E.runScoringPipeline(); return o.ok ? o.scoreCard.selectedPrimary : 'ERR'; };
let exact = 0, diff = 0, done = 0; const t0 = Date.now(); const bad = [];
for (const cell of cells.slice(0, LIMIT)) {
  const r = rng(cell.seed); let k1 = 0, fl = 0, rt = 0;
  for (let k = 0; k < perCell; k++) { const u = makeUser(r, cell.T, cell.on, cell.c, cell.time); const f = run(u.birth, u.answers, u.phil), x = run(u.flipBirth, u.answers, u.phil), y = run(u.birth, u.retestAnswers, u.retestPhil);
    k1 += f === cell.T; fl += x !== f; rt += y === f; }
  const s = stored.cells[cell.key], pct = +(100 * k1 / perCell).toFixed(2), fpct = +(100 * fl / perCell).toFixed(2), rpct = +(100 * rt / perCell).toFixed(2);
  if (s.top1.pct === pct && s.flip.pct === fpct && s.retest.pct === rpct) exact++; else { diff++; if (bad.length < 5) bad.push(`${cell.key} vm ${pct}/${fpct}/${rpct} stored ${s.top1.pct}/${s.flip.pct}/${s.retest.pct}`); }
  done++;
}
console.log(`chart-on parity vs ${stored.meta.appCommit}: ${done} cells x ${perCell}, exact ${exact}, diff ${diff}, ${((Date.now() - t0) / 1000).toFixed(0)}s`);
bad.forEach(b => console.log('  ' + b));
console.log(diff ? 'PARITY FAIL' : 'PARITY EXACT (top-1, flip, retest per cell)');

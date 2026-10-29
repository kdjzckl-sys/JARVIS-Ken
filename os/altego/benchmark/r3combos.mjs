// R3 2026-10-28 (Kenneth): does the rebuild keep the VARIETY of results (primary + secondary + shadow)?
//
//   TIP=live|integ BANK=1|2 node os/altego/benchmark/r3combos.mjs [perCell=1]   -> runs-r3/combos-<tip>-bankN.json (per-user results)
//   node os/altego/benchmark/r3combos.mjs report                                -> stdout tables over every combos-*.json
//
// live  = altego-wt/cappin  (1b65457): no birth data in scoring, early stop 8/12/16 at margin 0.4 (engine units)
// integ = altego-wt/rebuild (integ/rebuild-2026-10-28): birth first, prior scoring P 1, early stop 8/12/16 at 1.0 hit
// Same synthetic users on both tips (r3sim grid + 600 zero-signal users). Each user also gets a PLANTED shadow
// (uniform over the 12, independent of the true type) and a shadow-item consistency 0 / 0.5 / 1, so the shadow
// items have something real to say. Flow = the app's: 8 prompts -> quick picks with the tip's own early-stop
// probe at 8/12/16 -> 8 shadow items -> final scoring. integ is also scored (a) with all 20 picks, (b) with a
// second birth date (flip), (c) with no birth (prior mode, no starting term), to isolate early stop and chart.
// Engine = the tip's real ENGINE in a Node vm (r3vm.mjs); nothing here is a model of the reranker.
import fs from 'node:fs';
import { execSync } from 'node:child_process';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';
import { loadEngine } from './r3vm.mjs';

const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/runs-r3/';
// wheel = altego-wt/rebuild-wheel (feat/secondary-shadow-wheel-2026-10-28, off 179b1b1): integ + the
// SECONDARY_SHADOW switch, set through ALTEGO_SECONDARY_SHADOW (JSON; unset = app default, mode 'off').
// Writes runs-r3/combos-wheel-<WHEEL_TAG>-bankN.json and adds per-run replay inputs (cap) for r3wheel.mjs.
// WHEEL_ROOT points the wheel tip at another worktree (2026-10-29: altego-wt/rebuild-wheel-on, the switch on by default).
const ROOTS = { live: 'C:/Users/lionelke/Downloads/altego-wt/cappin', integ: 'C:/Users/lionelke/Downloads/altego-wt/rebuild', wheel: process.env.WHEEL_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/rebuild-wheel' };
const STOP = { live: { cps: [8, 12, 16], th: 0.4 }, integ: { cps: [8, 12, 16], th: 1.0 }, wheel: { cps: [8, 12, 16], th: 1.0 } };
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const SH = ['tyrant','cynic','destroyer','perfectionist','manipulator','addict','wanderer','outlaw','martyr','striver','naive','fool'];
const PAIR = { sovereign: 'tyrant', sage: 'cynic', warrior: 'destroyer', creator: 'perfectionist', magician: 'manipulator', lover: 'addict', explorer: 'wanderer', rebel: 'outlaw', caregiver: 'martyr', hero: 'striver', innocent: 'naive', jester: 'fool' };
const mode = process.argv[2] === 'report' ? 'report' : 'run';

// ------------------------------------------------------------------ report
if (mode === 'report') {
  const ent = cnt => { const n = Object.values(cnt).reduce((a, b) => a + b, 0); return -Object.values(cnt).reduce((s, c) => s + (c / n) * Math.log2(c / n), 0); };
  const tally = (rows, f) => { const c = {}; rows.forEach(r => { const k = f(r); c[k] = (c[k] || 0) + 1; }); return c; };
  const top = (c, k) => { const n = Object.values(c).reduce((a, b) => a + b, 0); return +(100 * Object.values(c).sort((a, b) => b - a).slice(0, k).reduce((a, b) => a + b, 0) / n).toFixed(1); };
  const maxShare = c => { const n = Object.values(c).reduce((a, b) => a + b, 0); const [k, v] = Object.entries(c).sort((a, b) => b[1] - a[1])[0]; return `${k} ${(100 * v / n).toFixed(1)}%`; };
  const files = fs.readdirSync(DIR).filter(f => /^combos-(live|integ)-bank[12]\.json$/.test(f)).sort();
  const summary = {};
  for (const f of files) {
    const J = JSON.parse(fs.readFileSync(DIR + f, 'utf8'));
    for (const variant of Object.keys(J.rows[0].v)) {
      for (const grp of ['signal', 'zero']) {
        const rows = J.rows.filter(r => (grp === 'zero') === r.zero).map(r => ({ ...r.v[variant], u: r }));
        if (!rows.length || rows.some(x => !x.p)) continue;
        const combo = tally(rows, x => x.p + '|' + x.s + '|' + x.sh), P = tally(rows, x => x.p), S = tally(rows, x => x.s), Sh = tally(rows, x => x.sh);
        const perP = ARCHS.map(a => { const g = rows.filter(x => x.p === a); return { a, n: g.length, sec: new Set(g.map(x => x.s)).size, sh: new Set(g.map(x => x.sh)).size, def: g.length ? +(100 * g.filter(x => x.sh === PAIR[a]).length / g.length).toFixed(1) : null }; });
        const defAll = +(100 * rows.filter(x => x.sh === PAIR[x.p]).length / rows.length).toFixed(1);
        const src = tally(rows, x => x.src || '?');
        const k8 = rows.filter(x => x.K === 8);
        const key = `${J.meta.tip}|bank${J.meta.bank}|${variant}|${grp}`;
        summary[key] = { n: rows.length, combos: Object.keys(combo).length, top10: top(combo, 10), Hcombo: +ent(combo).toFixed(3), Hp: +ent(P).toFixed(3), Hs: +ent(S).toFixed(3), Hsh: +ent(Sh).toFixed(3),
          maxP: maxShare(P), maxS: maxShare(S), maxSh: maxShare(Sh), shadowIsDefault: defAll, plantedShadowRecovered: +(100 * rows.filter(x => x.sh === x.u.S).length / rows.length).toFixed(1),
          src: Object.fromEntries(Object.entries(src).map(([k, v]) => [k, +(100 * v / rows.length).toFixed(1)])), avgK: +(rows.reduce((a, x) => a + (x.K || 20), 0) / rows.length).toFixed(2),
          stoppedAt8: k8.length, stoppedAt8Hs: k8.length > 20 ? +ent(tally(k8, x => x.s)).toFixed(3) : null,
          perPrimaryMinSec: Math.min(...perP.filter(x => x.n >= 10).map(x => x.sec)), perPrimaryMinSh: Math.min(...perP.filter(x => x.n >= 10).map(x => x.sh)), perP };
        if (J.rows[0].flip && variant === 'final' && grp === 'signal') {
          const fr = J.rows.filter(r => !r.zero);
          summary[key].flip = { primary: +(100 * fr.filter(r => r.flip.p !== r.v.final.p).length / fr.length).toFixed(1), secondary: +(100 * fr.filter(r => r.flip.s !== r.v.final.s).length / fr.length).toFixed(1),
            shadow: +(100 * fr.filter(r => r.flip.sh !== r.v.final.sh).length / fr.length).toFixed(1), secondaryWhenPrimarySame: +(100 * fr.filter(r => r.flip.p === r.v.final.p && r.flip.s !== r.v.final.s).length / Math.max(1, fr.filter(r => r.flip.p === r.v.final.p).length)).toFixed(1),
            combo: +(100 * fr.filter(r => r.flip.p + r.flip.s + r.flip.sh !== r.v.final.p + r.v.final.s + r.v.final.sh).length / fr.length).toFixed(1) };
        }
      }
    }
  }
  fs.writeFileSync(DIR + 'combos-report.json', JSON.stringify(summary, null, 1));
  for (const [k, s] of Object.entries(summary)) {
    console.log(`${k.padEnd(34)} n${String(s.n).padStart(5)} combos ${String(s.combos).padStart(4)} top10 ${String(s.top10).padStart(5)}%  H combo ${s.Hcombo} p ${s.Hp} s ${s.Hs} sh ${s.Hsh} | max P ${s.maxP}, S ${s.maxS}, Sh ${s.maxSh} | sh=default ${s.shadowIsDefault}% planted ${s.plantedShadowRecovered}% | minSec/P ${s.perPrimaryMinSec} minSh/P ${s.perPrimaryMinSh} | K~${s.avgK} @8:${s.stoppedAt8} Hs@8 ${s.stoppedAt8Hs}` + (s.flip ? ` | FLIP p ${s.flip.primary} s ${s.flip.secondary} (s|p same ${s.flip.secondaryWhenPrimarySame}) sh ${s.flip.shadow} combo ${s.flip.combo}` : ''));
  }
  console.log('wrote', DIR + 'combos-report.json');
  process.exit(0);
}

// ------------------------------------------------------------------ run
const TIP = process.env.TIP === 'integ' ? 'integ' : process.env.TIP === 'wheel' ? 'wheel' : 'live';
const BIRTH = TIP !== 'live';   // integ and wheel both score with birth first
const HELD = process.env.BANK === '2';
const ROOT = ROOTS[TIP];
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const perCell = +(process.argv[2] || 1);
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
// Users are generated from the LIVE tip's data files on both runs, so both tips see identical inputs.
const DATA_ROOT = ROOTS.live;
const PHIL = { items: JSON.parse(fs.readFileSync(DATA_ROOT + '/assets/data/philosophy/items.json', 'utf8')).items, affinity: JSON.parse(fs.readFileSync(DATA_ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity };
const SHI = JSON.parse(fs.readFileSync(DATA_ROOT + '/assets/data/shadow/items.json', 'utf8')).items;
const ORDER = PHIL.items.map(it => it.id);
const pad = n => String(n).padStart(2, '0');
const mkBirth = (r, time) => { const pick = a => a[Math.floor(r() * a.length)];
  const y = 1960 + Math.floor(r() * 50), m = 1 + Math.floor(r() * 12), dim = [31,28,31,30,31,30,31,31,30,31,30,31][m - 1], d = 1 + Math.floor(r() * dim), city = pick(CITIES);
  return { rawName: 'Bench', rawDate: `${y}-${pad(m)}-${pad(d)}`, rawTime: time === 'unknown' ? '' : `${pad(Math.floor(r() * 24))}:${pad(Math.floor(r() * 60))}`,
           birthTimeConfidence: time === 'unknown' ? 'unknown' : 'exact', rawPlaceText: city.n, resolved: { canonical: city.n, lat: city.lat, lon: city.lon, tz: city.tz } }; };
function makeUser(r, T, on, c, time, zero) {
  const pick = a => a[Math.floor(r() * a.length)];
  const birth = mkBirth(r, time), flipBirth = mkBirth(r, time);
  const idx = [0,1,2,3,4,5,6,7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, on));
  const answers = [0,1,2,3,4,5,6,7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => { if (r() < c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; } else phil[it.id] = pick(it.options).id; });
  const S = pick(SH), cs = zero ? 0 : pick([0, 0.5, 1]);
  const shItems = {};
  SHI.forEach(it => { const w = it.options.map(o => (o.keys && o.keys[S]) || 0), best = Math.max(...w); shItems[it.id] = (best > 0 && r() < cs) ? pick(it.options.filter((o, i) => w[i] === best)).id : pick(it.options).id; });
  return { birth, flipBirth, answers, phil, S, cs, shItems };
}
const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => TIMES.forEach((time, mi) => cells.push({ T, on, c, time, seed: 9100003 * (ti + 1) + 10007 * on + 101 * ci + 7 * mi + (HELD ? 29 : 0) })))));
const users = [];
cells.forEach(cell => { const r = rng(cell.seed + 555); for (let k = 0; k < perCell; k++) users.push({ T: cell.T, on: cell.on, c: cell.c, time: cell.time, zero: cell.on === 0 && cell.c === 0, ...makeUser(r, cell.T, cell.on, cell.c, cell.time, cell.on === 0 && cell.c === 0) }); });
const zr = rng(HELD ? 515151 : 616161);
for (let i = 0; i < 600; i++) { const T = ARCHS[i % 12], time = i % 2 ? 'unknown' : 'known'; users.push({ T, on: 0, c: 0, time, zero: true, ...makeUser(zr, T, 0, 0, time, true) }); }

const { ENGINE: E } = loadEngine(ROOT);
await E.loadPhilosophy(); await E.loadShadowItems();
const st = STOP[TIP];
// one full run in the app's order; birth = null -> no birth data
function run(u, birth, stopRule) {
  const start = () => { E.reset(); E.newSession('Bench', ''); if (birth) { const v = E.intakeBirth(birth, birth.resolved); if (v && v.ok === false) throw new Error('intake'); E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal(); } else E.buildTraitGraph(); E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, u.answers[i])); };
  start();
  const phK = K => { const s = {}; ORDER.slice(0, K).forEach(id => { s[id] = u.phil[id]; }); return s; };
  let K = 20;
  if (stopRule) for (const k of stopRule.cps) { E.commitPhilosophy(phK(k)); const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error); const r = o.scoreCard.ranked; if (r[0][1] - r[1][1] >= stopRule.th) { K = k; break; } }
  start();   // fresh: the probe leaves a completed session behind
  E.commitPhilosophy(phK(K)); E.commitShadowItems(u.shItems);
  const o = E.runScoringPipeline(); if (!o.ok) throw new Error(o.error);
  const sc = o.scoreCard;
  const out = { p: sc.selectedPrimary, s: sc.selectedSecondary, sh: sc.selectedShadow, src: sc.shadowSource, K, r2: sc.ranked[1][0] };
  if (TIP === 'wheel') {
    // Replay inputs: everything the secondary + shadow rules read, captured after the final scoring.
    // fs = final scores (prior mode, hit units); ap = chart archetypePrior (null = no chart);
    // sp = shadow-item profile; su = free-text shadow marker hits. JSON keeps doubles exact.
    const tg = E.store.get(E.KEYS.traitGraph), sp = E.store.get(E.KEYS.shadowProfile), ex = E.store.get(E.KEYS.phase2Extraction);
    out.cap = { fs: sc.finalScores, ap: tg && tg.source === 'chart' ? tg.archetypePrior : null,
      sp: sp ? { n: sp.answeredCount, m: sp.margin, top: sp.primary, sc: sp.scores } : null, su: (ex && ex.shadowUpdates) || {} };
    if (sc.secondaryShadow) out.d = sc.secondaryShadow;
  }
  return out;
}
const t0 = Date.now();
const rows = users.map((u, i) => {
  const v = {};
  if (TIP === 'live') { v.final = run(u, null, st); v.all20 = run(u, null, null); }
  else { v.final = run(u, u.birth, st); v.all20 = run(u, u.birth, null); v.noBirth = run(u, null, st); }
  const row = { T: u.T, on: u.on, c: u.c, zero: u.zero, S: u.S, cs: u.cs, v };
  if (BIRTH) row.flip = run(u, u.flipBirth, st);
  if ((i + 1) % 200 === 0) process.stdout.write(`\r${i + 1}/${users.length}  ${((Date.now() - t0) / 1000).toFixed(0)}s   `);
  return row;
});
// rule 3 check: does the secondary-exclusion rule ever fire? (secondary != runner-up)
const fired = rows.filter(r => Object.values(r.v).some(x => x.s !== x.r2)).length;
const meta = { tip: TIP, bank: HELD ? 2 : 1, root: ROOT, commit: execSync(`git -C "${ROOT}" rev-parse --short HEAD`).toString().trim(), scoring: E.V && E.V.scoring, perCell, users: users.length, secondaryRuleFired: fired, seconds: Math.round((Date.now() - t0) / 1000) };
if (TIP === 'wheel') { meta.tag = process.env.WHEEL_TAG || 'off'; meta.override = process.env.ALTEGO_SECONDARY_SHADOW || null;
  meta.dirty = execSync(`git -C "${ROOT}" status --porcelain -- alt-ego-app.html`).toString().trim() || null; }
fs.mkdirSync(DIR, { recursive: true });
fs.writeFileSync(DIR + (TIP === 'wheel' ? `combos-wheel-${meta.tag}-bank${meta.bank}.json` : `combos-${TIP}-bank${meta.bank}.json`), JSON.stringify({ meta, rows }));
console.log('\n' + JSON.stringify(meta));

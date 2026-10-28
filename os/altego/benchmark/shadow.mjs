// Alt. Ego shadow benchmark: does the shadow step recover a planted shadow?
//
//   node os/altego/benchmark/shadow.mjs plan [perCell=200]          no app code run, no browser: grid,
//                                                                    item coverage, marker false-fire audit
//   node os/altego/benchmark/shadow.mjs sim  [perCell=200]          node only: the app's REAL shadow functions
//                                                                    (sliced out of alt-ego-app.html, run in vm)
//   node os/altego/benchmark/shadow.mjs run  [perCell=20] [workers=2]   full pipeline in headless Chromium
//                                                                    (needs RAM; PRISM serializes browser runs)
//   ALTEGO_ROOT=<worktree> points any mode at a branch checkout.
//
// Grid: planted shadow (12) x item consistency 0/.25/.5/.75/1 (5) x one planted marker phrase yes/no (2)
//   x primary scenario (2): 'independent' (engine primary unrelated to the shadow, so the default
//   pairing is right 1 time in 12) and 'aligned' (primary's pair IS the planted shadow, so the
//   default is right and the question is whether noisy items talk the engine out of it).
//
// READ THIS BEFORE QUOTING A NUMBER: a consistent synthetic user picks the option keyed to its
// planted shadow, using the SAME keys the engine scores with. High recall at consistency 1 proves
// the plumbing (data loads, scoring, thresholds, fallback order), NOT that the items read a real
// person's shadow. Validity needs real people's choices against a label they agree with
// (friends-beta fit check). Consistency 0 is the honest floor: what noise alone produces.
import fs from 'node:fs';
import vm from 'node:vm';
import { createRequire } from 'node:module';
import { ON, NEUTRAL } from './bank.mjs';

const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/Alt.-Ego-').replace(/\\/g, '/').replace(/\/$/, '');
const mode = process.argv[2] || 'plan';
const perCell = +(process.argv[3] || (mode === 'run' ? 20 : 200));
const WORKERS = +(process.argv[4] || 2);
const SH = ['tyrant','cynic','destroyer','perfectionist','manipulator','addict','wanderer','outlaw','martyr','striver','naive','fool'];
const PAIR_OF = { tyrant: 'sovereign', cynic: 'sage', destroyer: 'warrior', perfectionist: 'creator', manipulator: 'magician', addict: 'lover',
  wanderer: 'explorer', outlaw: 'rebel', martyr: 'caregiver', striver: 'hero', naive: 'innocent', fool: 'jester' };
const ARCHS = Object.values(PAIR_OF);
const CONS = [0, 0.25, 0.5, 0.75, 1];
const MARK = [false, true];
const SCEN = ['independent', 'aligned'];
// The pre-2026-10-05 markers (indexOf substring), kept here only to audit false fires against.
const OLD_MARKERS = {
  tyrant: ['control','dismiss','distance','alone'], cynic: ['cynical','jaded','pointless'],
  destroyer: ['punish myself','grind','nothing is enough'], perfectionist: ['not ready','not perfect','redo'],
  manipulator: ['leverage','play them','manage them'], addict: ["can't stop",'cant stop','need more','intensity','chase'],
  wanderer: ['lost','no direction','running'], outlaw: ['burn it all',"i don't care",'fuck it'],
  martyr: ['nobody helps','always me','have to'], striver: ['never enough','not yet','more more'],
  naive: ["didn't see",'should have known','too trusting'], fool: ['joke about','deflect','laugh it off']
};

const html = fs.readFileSync(ROOT + '/alt-ego-app.html', 'utf8');
const DATA = JSON.parse(fs.readFileSync(ROOT + '/assets/data/shadow/items.json', 'utf8'));
// SHADOW_MARGIN / SHADOW_PAIR_MARGIN env override the item thresholds for a sweep (sim/plan only).
if (process.env.SHADOW_MARGIN) DATA.scoring.margin_items = +process.env.SHADOW_MARGIN;
// R3 2026-10-28: SHADOW_ITEMS=id,id,... keeps only those items (a shorter shadow section);
// SHADOW_MIN overrides scoring.min_items (5 can never be met with 4 items).
if (process.env.SHADOW_ITEMS) { const keep = new Set(process.env.SHADOW_ITEMS.split(',')); DATA.items = DATA.items.filter(it => keep.has(it.id)); }
if (process.env.SHADOW_MIN) DATA.scoring.min_items = +process.env.SHADOW_MIN;
const slice = (a, b) => { const i = html.indexOf(a), j = html.indexOf(b, i); if (i < 0 || j < 0) throw new Error('slice not found: ' + a); return html.slice(i, j); };

function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function wilson(k, n) {
  if (!n) return '  n/a';
  const z = 1.96, p = k / n, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  return `${(100 * p).toFixed(1).padStart(5)} [${(100 * (c - h)).toFixed(1)}-${(100 * (c + h)).toFixed(1)}]`;
}

// ---- the real marker set, read out of the app (so plan audits what ships) ----
const ctx = vm.createContext({ console });
vm.runInContext(slice('  const SHADOW_MARKERS = {', '  function captureAnswer(') + '\n;globalThis.__M = { SHADOW_MARKERS, markerHit };', ctx);
const { SHADOW_MARKERS, markerHit } = ctx.__M;
const shadowHits = text => { const t = text.toLowerCase(), u = {}; SH.forEach(s => { u[s] = 0; (SHADOW_MARKERS[s] || []).forEach(m => { if (markerHit(t, m)) u[s]++; }); }); return u; };

// ---- synthetic users ----
const cells = [];
SH.forEach((S, si) => CONS.forEach((c, ci) => MARK.forEach((mk, mi) => SCEN.forEach((sc, xi) => {
  cells.push({ key: `${S}|${c}|${mk ? 'marker' : 'none'}|${sc}`, S, c, mk, sc, seed: 7000003 * (si + 1) + 70001 * ci + 701 * mi + 7 * xi });
}))));
function makeUser(r, cell) {
  const pick = a => a[Math.floor(r() * a.length)];
  const items = {};
  DATA.items.forEach(it => {
    const w = it.options.map(o => (o.keys && o.keys[cell.S]) || 0), best = Math.max(...w);
    items[it.id] = (best > 0 && r() < cell.c) ? pick(it.options.filter((o, i) => w[i] === best)).id : pick(it.options).id;
  });
  const answers = Array.from({ length: 8 }, () => pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  if (cell.mk) { const k = Math.floor(r() * 8); answers[k] = answers[k] + ' Honestly I ' + pick(SHADOW_MARKERS[cell.S]) + ' sometimes.'; }
  let primary = cell.sc === 'aligned' ? PAIR_OF[cell.S] : pick(ARCHS);
  return { items, answers, primary };
}
const users = [];
cells.forEach((cell, ci) => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ ci, ...makeUser(r, cell) }); });

function report(results) {
  const agg = (f) => { let k = 0, n = 0; results.forEach((res, i) => { if (f(cells[users[i].ci], res)) { n++; if (res.shadow === cells[users[i].ci].S) k++; } }); return wilson(k, n); };
  const src = {}; results.forEach(r => { src[r.source] = (src[r.source] || 0) + 1; });
  console.log('\nshadow recall, % [95% CI]          independent primary      aligned primary (default already right)');
  CONS.forEach(c => MARK.forEach(mk => console.log(`  consistency ${String(c).padEnd(4)} marker ${mk ? 'yes' : 'no '}   ` +
    agg(x => x.c === c && x.mk === mk && x.sc === 'independent') + '     ' + agg(x => x.c === c && x.mk === mk && x.sc === 'aligned'))));
  console.log('\nrecall by planted shadow (independent primary, consistency >= 0.75, no marker):');
  console.log('  ' + SH.map(S => S + ' ' + agg(x => x.S === S && x.c >= 0.75 && !x.mk && x.sc === 'independent').trim().split(' ')[0]).join(' | '));
  console.log('\nselection source share: ' + Object.entries(src).map(([k, v]) => `${k} ${(100 * v / results.length).toFixed(1)}%`).join(' | '));
  const pred = {}; results.forEach((r, i) => { if (cells[users[i].ci].c === 0 && !cells[users[i].ci].mk && cells[users[i].ci].sc === 'independent') pred[r.shadow] = (pred[r.shadow] || 0) + 1; });
  const tot = Object.values(pred).reduce((a, b) => a + b, 0) || 1;
  console.log('pure-noise output share (consistency 0, no marker): ' + SH.map(s => `${s} ${(100 * (pred[s] || 0) / tot).toFixed(1)}`).join(' | '));
}

if (mode === 'plan') {
  console.log(`root ${ROOT}\n${cells.length} cells x ${perCell} = ${users.length} synthetic users (plan only: nothing scored)`);
  console.log(`items: ${DATA.items.length} (${DATA.version}), thresholds ${JSON.stringify(DATA.scoring)}`);
  SH.forEach(s => { let n = 0, o = 0; DATA.items.forEach(it => { const m = Math.max(0, ...it.options.map(x => (x.keys && x.keys[s]) || 0)); if (m) { n++; o += m; } });
    console.log(`  ${s.padEnd(14)} reachable from ${n} items, opportunity ${o}`); });
  // False-fire audit: how many bank sentences (which carry NO shadow signal) trip a marker?
  const bank = [...NEUTRAL, ...Object.values(ON).flat()];
  const fires = (markers, matcher) => bank.filter(t => SH.some(s => markers[s].some(m => matcher(t.toLowerCase(), m)))).length;
  const oldF = fires(OLD_MARKERS, (t, m) => t.indexOf(m) !== -1), newF = fires(SHADOW_MARKERS, markerHit);
  console.log(`\nmarker false fires on ${bank.length} no-shadow bank sentences: old ${oldF} (${(100 * oldF / bank.length).toFixed(1)}%)  ->  new ${newF} (${(100 * newF / bank.length).toFixed(1)}%)`);
  bank.filter(t => SH.some(s => SHADOW_MARKERS[s].some(m => markerHit(t.toLowerCase(), m)))).slice(0, 5).forEach(t => console.log('  still fires: ' + t.slice(0, 90)));
  const planted = SH.filter(s => SHADOW_MARKERS[s].every(m => shadowHits('Honestly I ' + m + ' sometimes.')[s] > 0)).length;
  console.log(`planted marker phrases detected: ${planted}/12 shadows (every phrase)`);
  process.exit(0);
}

if (mode === 'sim') {
  // The app's real scoreShadowItems / selectShadow, sliced out and run against a stub store.
  const mem = new Map();
  const SCTX = vm.createContext({ console, Math, Object, Number, JSON, Date,
    SHADOWS: Object.fromEntries(SH.map(s => [s, s])),
    ARCHETYPES: Object.fromEntries(SH.map(s => [PAIR_OF[s], { shadow_pair: s }])),
    KEYS: { shadowProfile: 'shadowProfile' },
    store: { get: k => mem.get(k) ?? null, put: (k, v) => mem.set(k, v), del: k => mem.delete(k) } });
  vm.runInContext(slice('  let SHI = null;', '  // ----- Stage 6') + '\n;globalThis.__setSHI = d => { SHI = d; };' +
    '\n;globalThis.__F = { scoreShadowItems, commitShadowItems, selectShadow };', SCTX);
  SCTX.__setSHI({ version: DATA.version, scoring: DATA.scoring, items: DATA.items });
  const F = SCTX.__F;
  const t0 = Date.now();
  const results = users.map(u => {
    mem.clear();
    F.commitShadowItems(u.items);
    const ex = { shadowUpdates: shadowHits(u.answers.join(' ')) };
    return F.selectShadow(u.primary, ex);
  });
  console.log(`sim: ${users.length} users through the app's real shadow functions in ${Date.now() - t0} ms (root ${ROOT})`);
  report(results);
  process.exit(0);
}

if (mode === 'run') {
  // Full pipeline in Chromium: intake -> chart -> 8 answers -> shadow items -> runScoringPipeline.
  // Philosophy is skipped (philProfile absent) so the shadow layer is measured on its own.
  const http = await import('node:http'); const path = await import('node:path');
  const require = createRequire(ROOT + '/server/package.json'); const pw = require('playwright');
  const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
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
    await pg.evaluate(() => ENGINE.loadShadowItems());
    pages.push(pg);
  }
  const birth = { rawName: 'Bench', rawDate: '1995-06-15', rawTime: '14:30', birthTimeConfidence: 'exact', rawPlaceText: 'New York, NY',
                  resolved: { canonical: 'New York, NY', lat: 40.71, lon: -74.01, tz: 'America/New_York' } };
  // The real primary comes from the pipeline here, so the 'scenario' axis collapses: shadow truth is
  // the planted one, primary is whatever the neutral answers produce.
  const one = jobs => jobs.map(j => {
    const E = ENGINE; E.reset(); E.newSession('Bench', '');
    E.intakeBirth(j.birth, j.birth.resolved); E.computeChart(); E.buildTraitGraph(); E.composePhase1Reveal();
    E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
    E.store.del(E.KEYS.philProfile);
    E.commitShadowItems(j.items);
    const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
    return { shadow: o.scoreCard.selectedShadow, source: o.scoreCard.shadowSource };
  });
  const CH = 200, results = new Array(users.length); let next = 0, done = 0; const t0 = Date.now();
  await Promise.all(pages.map(async pg => {
    while (next < users.length) {
      const from = next; next = Math.min(users.length, next + CH);
      const out = await pg.evaluate(`(${one.toString()})(${JSON.stringify(users.slice(from, next).map(u => ({ birth, answers: u.answers, items: u.items })))})`);
      out.forEach((r, k) => { results[from + k] = r; }); done += out.length;
      process.stdout.write(`\r${done}/${users.length}  ${Math.round((Date.now() - t0) / 1000)}s`);
    }
  }));
  await browser.close(); srv.close();
  const errs = results.filter(r => r.err).length;
  console.log(`\nrun: ${users.length} users, ${errs} errors (root ${ROOT})`);
  report(results.map(r => r.err ? { shadow: null, source: 'error' } : r));
  process.exit(0);
}
console.log('modes: plan | sim | run');

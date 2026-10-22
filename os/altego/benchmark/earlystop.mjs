// E-1: can the test get shorter without losing accuracy? (TEST-LENGTH-STATUS.md)
//
//   node os/altego/benchmark/earlystop.mjs [perCell=20] [workers=2]          -> runs-earlystop/<stamp>.json
//   BANK=2 node os/altego/benchmark/earlystop.mjs ...                         -> held-out bank (validation)
//
// Live friend path only: no birth data (NOCHART), real ENGINE in headless Chromium, /api aborted.
// Grid: true archetype (12) x on-type written answers 0..8 (9) x dilemma consistency (5) = 540 cells.
// Per user, scored several ways from ONE answer set:
//   K in KS     -> only the first K dilemmas answered (app order), all 8 prompts
//   drop p      -> prompt p left empty (8 runs), all 20 dilemmas   (which prompts carry information)
// Truth = the archetype the synthetic user was built from. Reference = the full test's own pick,
// because a shortened test that changes people's result is a different test, even at equal accuracy.
// Synthetic users only measure recovery of a type built into the answers; real-user truth needs
// fit-check labels (TEST-LENGTH-STATUS.md, E-2).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';

const HELD = process.env.BANK === '2';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/funnel').replace(/\\/g, '/').replace(/\/$/, '');
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const RUNS = DIR + 'runs-earlystop/';
const perCell = +(process.argv[2] || 20);
const WORKERS = +(process.argv[3] || 2);
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0, 1, 2, 3, 4, 5, 6, 7, 8];
const CONS = [0, 0.25, 0.5, 0.75, 1];
const KS = [0, 4, 8, 12, 16, 20];

function wilson(k, n) {
  if (!n) return { pct: null, lo: null, hi: null, n };
  const z = 1.96, p = k / n, d = 1 + z * z / n;
  const c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  const r = x => +(100 * x).toFixed(2);
  return { pct: r(p), lo: r(c - h), hi: r(c + h), n };
}
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

const PHIL = {
  items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity
};
const ORDER = PHIL.items.map(it => it.id);   // app presents dilemmas in items.json order

function makeUser(r, T, on, c) {
  const pick = a => a[Math.floor(r() * a.length)];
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
  return { answers, phil };
}

const cells = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => cells.push({ T, on, c, seed: 7000003 * (ti + 1) + 10007 * on + 101 * ci + (HELD ? 17 : 0) }))));
const users = [];
cells.forEach((cell, cIdx) => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ cIdx, T: cell.T, on: cell.on, c: cell.c, ...makeUser(r, cell.T, cell.on, cell.c) }); });
const VARIANTS = [...KS.map(k => ({ kind: 'K', k })), ...[0, 1, 2, 3, 4, 5, 6, 7].map(p => ({ kind: 'drop', p }))];
console.log(`${HELD ? 'BANK 2 (held-out)' : 'BANK 1'}: ${cells.length} cells x ${perCell} = ${users.length} users, ${users.length * VARIANTS.length} pipeline runs, ${WORKERS} workers`);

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
  await pg.waitForFunction(() => typeof ENGINE === 'object', null, { timeout: 60000 });
  await pg.evaluate(() => ENGINE.loadPhilosophy());
  pages.push(pg);
}

const promptLabels = await pages[0].evaluate(() => ENGINE.PHASE2_PROMPTS.map(p => `${p.id}: ${String(p.text || p.prompt || p.q || '').replace(/\s+/g, ' ').slice(0, 70)}`));

// In-page: one job = (answers, phil subset) -> pick + margin.
const one = jobs => jobs.map(j => {
  const E = ENGINE; E.reset(); E.newSession('Bench', '');
  const tg = E.buildTraitGraph(); if (!tg || tg.source !== 'none') return { err: 'no neutral graph' };
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
  E.commitPhilosophy(j.phil);
  const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
  const sc = o.scoreCard;
  return { p: sc.selectedPrimary, m: +(sc.ranked[0][1] - sc.ranked[1][1]).toFixed(4) };
});
const jobsFor = u => VARIANTS.map(v => {
  if (v.kind === 'K') { const phil = {}; ORDER.slice(0, v.k).forEach(id => { phil[id] = u.phil[id]; }); return { answers: u.answers, phil }; }
  return { answers: u.answers.map((a, i) => i === v.p ? '' : a), phil: u.phil };
});

const out = new Array(users.length);
const CHUNK = 40;
let next = 0, done = 0;
const t0 = Date.now();
await Promise.all(pages.map(async pg => {
  while (next < users.length) {
    const s = next; next += CHUNK;
    const slice = users.slice(s, s + CHUNK);
    const res = await pg.evaluate(`(${one.toString()})(${JSON.stringify(slice.flatMap(jobsFor))})`);
    slice.forEach((u, k) => { out[s + k] = res.slice(k * VARIANTS.length, (k + 1) * VARIANTS.length); });
    done += slice.length;
    if (done % 1000 < CHUNK) { const el = (Date.now() - t0) / 1000; process.stdout.write(`\r${done}/${users.length} users  ${el.toFixed(0)}s  eta ${(el / done * (users.length - done)).toFixed(0)}s   `); }
  }
}));
await browser.close(); srv.close();
console.log(`\ndone in ${((Date.now() - t0) / 1000).toFixed(0)}s`);

// ---------------- aggregate ----------------
// "Any signal" = on-type answers >= 1 or dilemma consistency > 0, as in benchmark.mjs's headline.
const sig = users.map((u, i) => ({ u, r: out[i] })).filter(x => x.u.on >= 1 || x.u.c > 0);
const errs = sig.filter(x => x.r.some(v => !v || v.err)).length;
const good = sig.filter(x => !x.r.some(v => !v || v.err));
const idxK = k => KS.indexOf(k), FULL = idxK(20);

const byK = {};
KS.forEach(k => {
  const i = idxK(k);
  byK[k] = {
    top1: wilson(good.filter(x => x.r[i].p === x.u.T).length, good.length),
    sameAsFull: wilson(good.filter(x => x.r[i].p === x.r[FULL].p).length, good.length)
  };
});
const dropP = {};
for (let p = 0; p < 8; p++) {
  const i = KS.length + p;
  dropP[promptLabels[p] || ('prompt' + (p + 1))] = {
    top1: wilson(good.filter(x => x.r[i].p === x.u.T).length, good.length),
    sameAsFull: wilson(good.filter(x => x.r[i].p === x.r[FULL].p).length, good.length)
  };
}

// Adaptive stop: answer dilemmas in order; at each checkpoint in CHECK, stop if the margin
// at that point clears theta; otherwise answer all 20. Report accuracy, agreement with the
// full test, and the average number of dilemmas answered.
const CHECK = [8, 12, 16];
const thetas = [0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00, 1.50];
const adaptive = thetas.map(th => {
  let ok = 0, same = 0, answered = 0;
  for (const x of good) {
    let stopAt = 20;
    for (const k of CHECK) { if (x.r[idxK(k)].m >= th) { stopAt = k; break; } }
    const pickAt = x.r[idxK(stopAt)].p;
    ok += pickAt === x.u.T; same += pickAt === x.r[FULL].p; answered += stopAt;
  }
  return { theta: th, top1: wilson(ok, good.length), sameAsFull: wilson(same, good.length), avgDilemmas: +(answered / good.length).toFixed(2) };
});

// The early-stop panel promises the RESULT won't change, so check that promise for the users
// the headline excludes too: no-signal users (0 on-type answers, random dilemmas) and everyone.
const noSig = users.map((u, i) => ({ u, r: out[i] })).filter(x => x.u.on === 0 && x.u.c === 0 && !x.r.some(v => !v || v.err));
const everyone = users.map((u, i) => ({ u, r: out[i] })).filter(x => !x.r.some(v => !v || v.err));
const adaptiveFor = (group, th) => {
  let same = 0, answered = 0, offered = 0;
  for (const x of group) {
    let stopAt = 20;
    for (const k of CHECK) { if (x.r[idxK(k)].m >= th) { stopAt = k; break; } }
    same += x.r[idxK(stopAt)].p === x.r[FULL].p; answered += stopAt; offered += stopAt < 20;
  }
  return { theta: th, n: group.length, offeredPct: +(100 * offered / group.length).toFixed(1), sameAsFull: wilson(same, group.length), avgDilemmas: +(answered / group.length).toFixed(2) };
};
const promiseCheck = [0.4, 0.6, 1.0].map(th => ({ noSignal: adaptiveFor(noSig, th), everyone: adaptiveFor(everyone, th) }));

let appCommit = 'unknown';
try { appCommit = execSync('git -C "' + ROOT + '" rev-parse --short HEAD').toString().trim(); } catch (_e) {}
const report = {
  meta: { ran: new Date().toISOString(), bank: HELD ? 2 : 1, perCell, users: users.length, signalUsers: good.length, errors: errs, appRoot: ROOT, appCommit, order: 'items.json', checkpoints: CHECK },
  byK, dropPrompt: dropP, adaptive, promiseCheck
};
fs.mkdirSync(RUNS, { recursive: true });
const file = RUNS + report.meta.ran.replace(/[:.]/g, '-') + '-' + appCommit + (HELD ? '-bank2' : '') + '.json';
fs.writeFileSync(file, JSON.stringify(report, null, 1));
console.log('wrote', file);
console.log('\nfixed K (dilemmas answered): top-1 vs truth | same pick as the full test');
KS.forEach(k => console.log(`  K=${String(k).padStart(2)}  ${String(byK[k].top1.pct).padStart(6)}%  [${byK[k].top1.lo}-${byK[k].top1.hi}]  same-as-full ${byK[k].sameAsFull.pct}%`));
console.log('\ndrop one prompt (all 20 dilemmas): top-1 | same pick as full');
Object.entries(dropP).forEach(([k, v]) => console.log(`  ${String(v.top1.pct).padStart(6)}%  same-as-full ${String(v.sameAsFull.pct).padStart(6)}%   ${k}`));
console.log('\nadaptive stop (checkpoints 8/12/16): theta | top-1 | same-as-full | avg dilemmas');
adaptive.forEach(a => console.log(`  ${String(a.theta).padEnd(5)} ${String(a.top1.pct).padStart(6)}%  ${String(a.sameAsFull.pct).padStart(6)}%  ${a.avgDilemmas}`));
console.log('\npromise check ("finishing rarely changes the result"): theta | group | offered | same-as-full | avg dilemmas');
promiseCheck.forEach(pc => ['noSignal', 'everyone'].forEach(g => { const a = pc[g]; console.log(`  ${String(a.theta).padEnd(4)} ${g.padEnd(9)} n=${a.n}  offered ${a.offeredPct}%  same ${a.sameAsFull.pct}% [${a.sameAsFull.lo}-${a.sameAsFull.hi}]  ${a.avgDilemmas}`); }));
console.log(`\nerrors: ${errs} of ${sig.length} signal users`);

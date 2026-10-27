// abtest.mjs: paired A/B of two app builds on the SAME synthetic users, full test only (all 8 prompts,
// all 20 dilemmas). Built 2026-10-27 for the $0 accuracy proposal (PROPOSAL-2026-10-27-zero-dollar-accuracy.md).
//   ROOT_A=<baseline root> ROOT_B=<candidate root> BANK=1|2|3 node os/altego/benchmark/abtest.mjs [perCell=10] [workers=2]
// A root is any folder holding alt-ego-app.html + assets/ (the engine runs in-page, /api is aborted).
// Users are generated exactly like earlystop.mjs (540 cells: 12 types x on-type 0..8 x dilemma consistency
// 0..1). Reports top-1 for "any signal" users, the paired flips (McNemar), and the on=0 rows, where only
// dilemmas carry signal, so any change there is the keyword change firing on neutral text.
// BANK=3 is the frozen held-out bank: score it once per FINAL change; never tune on it.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const BANKN = process.env.BANK || '1';
const bank = await import(`./${BANKN === '1' ? 'bank' : 'bank' + BANKN}.mjs`);
const ON = bank.ON || bank.ON2 || bank.ON3, NEUTRAL = bank.NEUTRAL || bank.NEUTRAL2 || bank.NEUTRAL3;
const norm = p => (p || '').replace(/\\/g, '/').replace(/\/$/, '');
const ROOTS = { A: norm(process.env.ROOT_A), B: norm(process.env.ROOT_B) };
if (!ROOTS.A || !ROOTS.B) { console.error('ROOT_A and ROOT_B required'); process.exit(2); }
const perCell = +(process.argv[2] || 10), WORKERS = +(process.argv[3] || 2);
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0, 1, 2, 3, 4, 5, 6, 7, 8], CONS = [0, 0.25, 0.5, 0.75, 1];

function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function wilson(k, n) {
  if (!n) return 'n/a';
  const z = 1.96, p = k / n, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  return `${(100 * p).toFixed(1)}% [${(100 * (c - h)).toFixed(1)}-${(100 * (c + h)).toFixed(1)}] n=${n}`;
}
// Exact two-sided McNemar on the discordant pairs.
function mcnemar(b, c) {
  const n = b + c; if (!n) return 1;
  const lgam = x => { let s = 0; for (let i = 2; i < x; i++) s += Math.log(i); return s; };
  const lc = (n, k) => lgam(n + 1) - lgam(k + 1) - lgam(n - k + 1);
  let p = 0; const k = Math.min(b, c);
  for (let i = 0; i <= k; i++) p += Math.exp(lc(n, i) - n * Math.LN2);
  return Math.min(1, 2 * p);
}

const PHIL = {
  items: JSON.parse(fs.readFileSync(ROOTS.A + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOTS.A + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity
};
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
const users = [];
ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => {
  const r = rng(7000003 * (ti + 1) + 10007 * on + 101 * ci + 31 * Number(BANKN));
  for (let k = 0; k < perCell; k++) users.push({ T, on, c, ...makeUser(r, T, on, c) });
})));

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
function serve(ROOT) {
  return http.createServer((q, s) => {
    const u = decodeURIComponent(q.url.split('?')[0]); const f = path.join(ROOT, u === '/' ? '/alt-ego-app.html' : u);
    if (!f.startsWith(path.normalize(ROOT)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); }
    s.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s);
  });
}
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
const one = jobs => jobs.map(j => {
  const E = ENGINE; E.reset(); E.newSession('Bench', '');
  const tg = E.buildTraitGraph(); if (!tg || tg.source !== 'none') return { err: 'no neutral graph' };
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
  E.commitPhilosophy(j.phil);
  const o = E.runScoringPipeline(); if (!o.ok) return { err: o.error };
  return { p: o.scoreCard.selectedPrimary };
});
async function runRoot(ROOT) {
  const srv = serve(ROOT); await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
  const base = 'http://127.0.0.1:' + srv.address().port;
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
  const out = new Array(users.length); let next = 0; const CHUNK = 60;
  await Promise.all(pages.map(async pg => {
    while (next < users.length) {
      const s = next; next += CHUNK;
      const res = await pg.evaluate(`(${one.toString()})(${JSON.stringify(users.slice(s, s + CHUNK).map(u => ({ answers: u.answers, phil: u.phil })))})`);
      res.forEach((r, k) => { out[s + k] = r; });
    }
  }));
  await browser.close(); srv.close();
  return out;
}
const t0 = Date.now();
const A = await runRoot(ROOTS.A), B = await runRoot(ROOTS.B);
const errs = A.filter(x => !x || x.err).length + B.filter(x => !x || x.err).length;
const rows = users.map((u, i) => ({ u, a: A[i] && A[i].p === u.T, b: B[i] && B[i].p === u.T, same: A[i] && B[i] && A[i].p === B[i].p }));
function report(label, set) {
  const ka = set.filter(x => x.a).length, kb = set.filter(x => x.b).length;
  const bWins = set.filter(x => x.b && !x.a).length, aWins = set.filter(x => x.a && !x.b).length;
  return `${label.padEnd(24)} A ${wilson(ka, set.length).padEnd(28)} B ${wilson(kb, set.length).padEnd(28)} delta ${((kb - ka) / set.length * 100).toFixed(2)}pt  flips B+${bWins}/A+${aWins}  McNemar p=${mcnemar(bWins, aWins).toPrecision(2)}  changed ${set.filter(x => !x.same).length}`;
}
const sig = rows.filter(x => x.u.on >= 1 || x.u.c > 0);
const lines = [
  `BANK ${BANKN}: ${users.length} users (${perCell}/cell), A=${ROOTS.A}  B=${ROOTS.B}  errors=${errs}  ${((Date.now() - t0) / 1000).toFixed(0)}s`,
  report('any signal', sig),
  report('written only (c=0,on>=1)', rows.filter(x => x.u.c === 0 && x.u.on >= 1)),
  report('on=0 (dilemmas only)', rows.filter(x => x.u.on === 0 && x.u.c > 0)),
  report('on=0, c=0 (no signal)', rows.filter(x => x.u.on === 0 && x.u.c === 0)),
  ...ARCHS.map(T => report('  ' + T, sig.filter(x => x.u.T === T)))
];
console.log(lines.join('\n'));
fs.mkdirSync(new URL('./runs-ab/', import.meta.url), { recursive: true });
fs.writeFileSync(new URL(`./runs-ab/${new Date().toISOString().slice(0, 16).replace(/:/g, '')}-bank${BANKN}-${process.env.TAG || 'ab'}.txt`, import.meta.url), lines.join('\n') + '\n');

// Does the model read fix real-language accuracy? (TEST-LENGTH-STATUS.md, E-1 finding)
//
//   node os/altego/benchmark/modelread-eval.mjs --mock                 plumbing test, $0, meaningless scores
//   ARCHETYPE_READ_KEY=sk-... node os/altego/benchmark/modelread-eval.mjs --spend [--n 540] [--bank 2]
//
// Held-out bank 2 by default (language the keyword lists were not built on = closest to real people).
// The model call is the route's own: SYSTEM, TOOL, fence and validate are imported from
// server/routes/archetype-read.js (_test), same model / temperature 0 / max_tokens 1200, so this
// measures what production would do. Each read is cached by a hash of its answers
// (runs-modelread/cache.jsonl): a rerun never pays twice. Synthetic text only, no user data.
// Then the REAL engine scores every user twice (keyword only, keyword + stored model read at the
// shipped MODEL_READ_WEIGHT) on the live no-birth path with all 20 dilemmas.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';

const arg = (k, d) => { const i = process.argv.indexOf(k); return i > -1 ? process.argv[i + 1] : d; };
// --oracle: a fake read that scores the TRUE archetype 1 and the rest 0. Free. It is the ceiling:
// if even a perfect read barely moves accuracy, MODEL_READ_WEIGHT is too weak to matter.
const ORACLE = process.argv.includes('--oracle');
const MOCK = process.argv.includes('--mock') || ORACLE, SPEND = process.argv.includes('--spend');
const BANKN = +arg('--bank', 2), N = +arg('--n', 540);
const ON = BANKN === 2 ? BANK2.ON2 : BANK1.ON, NEUTRAL = BANKN === 2 ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/funnel').replace(/\\/g, '/');
const DIR = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/';
const OUT = DIR + 'runs-modelread/';
const KEY = String(process.env.ARCHETYPE_READ_KEY || '').trim();
const MODEL = /^claude-[a-z0-9-]+-\d{8}$/.test(String(process.env.ARCHETYPE_READ_MODEL || '')) ? process.env.ARCHETYPE_READ_MODEL : 'claude-haiku-4-5-20251001';
if (!MOCK && !(SPEND && KEY)) {
  console.log(`Refusing to spend. Real run needs ARCHETYPE_READ_KEY set AND --spend. Estimated cost for --n ${N}: ~$${(N * 0.005).toFixed(2)} (~$0.005/read on ${MODEL}; cached reads cost $0). Use --mock to test the plumbing for free.`);
  process.exit(2);
}
const { _test: R } = await import(pathToFileURL(ROOT + '/server/routes/archetype-read.js').href);

const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const PHIL = {
  items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items,
  affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity
};
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function wilson(k, n) {
  if (!n) return { pct: null, lo: null, hi: null, n };
  const z = 1.96, p = k / n, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
  const r = x => +(100 * x).toFixed(2); return { pct: r(p), lo: r(c - h), hi: r(c + h), n };
}
// One user per cell (archetype x on-type answers 0..8 x dilemma consistency), cycled up to N.
const cells = [];
ARCHS.forEach((T, ti) => [0, 1, 2, 3, 4, 5, 6, 7, 8].forEach(on => [0, 0.25, 0.5, 0.75, 1].forEach((c, ci) => cells.push({ T, on, c, seed: 9100003 * (ti + 1) + 10007 * on + 101 * ci + BANKN }))));
const users = [];
for (let k = 0; users.length < N; k++) {
  const cell = cells[k % cells.length], r = rng(cell.seed + 7919 * Math.floor(k / cells.length));
  const pick = a => a[Math.floor(r() * a.length)];
  const idx = [0, 1, 2, 3, 4, 5, 6, 7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, cell.on));
  const answers = [0, 1, 2, 3, 4, 5, 6, 7].map(i => onSet.has(i) ? pick(ON[cell.T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => {
    if (r() < cell.c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[cell.T] || 0), 0)); const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; }
    else phil[it.id] = pick(it.options).id;
  });
  users.push({ T: cell.T, on: cell.on, c: cell.c, answers, phil });
}

// Browser engine (static server, /api aborted).
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); const f = path.join(ROOT, u === '/' ? '/alt-ego-app.html' : u); if (!f.startsWith(path.normalize(ROOT)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(s); });
await new Promise(ok => srv.listen(0, '127.0.0.1', ok));
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const browser = await require('playwright').chromium.launch();
const pg = await (await browser.newContext()).newPage();
await pg.route('**/api/**', r => r.abort());
await pg.goto('http://127.0.0.1:' + srv.address().port + '/alt-ego-app.html', { waitUntil: 'load' });
await pg.waitForFunction(() => typeof ENGINE === 'object');
await pg.evaluate(() => ENGINE.loadPhilosophy());
const promptIds = await pg.evaluate(() => ENGINE.PHASE2_PROMPTS.map(p => p.id));

// Model reads (cached).
fs.mkdirSync(OUT, { recursive: true });
const CACHE = OUT + 'cache.jsonl';
const cache = new Map();
if (fs.existsSync(CACHE)) for (const line of fs.readFileSync(CACHE, 'utf8').split('\n')) { if (!line.trim()) continue; try { const o = JSON.parse(line); cache.set(o.h, o.read); } catch (_e) {} }
const hashOf = ans => crypto.createHash('sha256').update(MODEL + '\u0000' + ans.map(a => a.promptId + '\u0001' + a.text).join('\u0002')).digest('hex');
let paid = 0, cached = 0, failed = 0, tokensIn = 0, tokensOut = 0;
async function read(answers, T) {
  const ans = answers.map((t, i) => ({ promptId: promptIds[i], text: t }));
  const h = hashOf(ans);
  if (ORACLE) return { archetypes: Object.fromEntries(R.ARCH_IDS.map(id => [id, id === T ? 1 : 0])), shadows: Object.fromEntries(R.SHADOW_IDS.map(id => [id, 0])), evidence: [] };
  if (MOCK) { const r = rng(parseInt(h.slice(0, 8), 16)); const s = ids => Object.fromEntries(ids.map(id => [id, +r().toFixed(3)])); return { archetypes: s(R.ARCH_IDS), shadows: s(R.SHADOW_IDS), evidence: [] }; }
  if (cache.has(h)) { cached++; return cache.get(h); }
  const user = 'Score these answers.\n\n' + ans.map((a, i) => `<answer n="${i + 1}" prompt="${a.promptId}">\n${R.fence(a.text)}\n</answer>`).join('\n\n');
  const res = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST', headers: { 'x-api-key': KEY, 'anthropic-version': '2023-06-01', 'content-type': 'application/json' },
    body: JSON.stringify({ model: MODEL, max_tokens: 1200, temperature: 0, system: R.SYSTEM, tools: [R.TOOL], tool_choice: { type: 'tool', name: R.TOOL.name }, messages: [{ role: 'user', content: user }] }),
    signal: AbortSignal.timeout(30000)
  });
  const j = await res.json().catch(() => null);
  if (!res.ok || !j || j.error) { failed++; return null; }
  paid++; tokensIn += (j.usage && j.usage.input_tokens) || 0; tokensOut += (j.usage && j.usage.output_tokens) || 0;
  const block = (j.content || []).find(b => b.type === 'tool_use' && b.name === R.TOOL.name);
  const v = R.validate(block ? block.input : null, ans);
  if (!v) { failed++; return null; }
  fs.appendFileSync(CACHE, JSON.stringify({ h, read: v }) + '\n'); cache.set(h, v);
  return v;
}
const reads = new Array(users.length);
let next = 0;
await Promise.all([0, 1, 2].map(async () => { while (next < users.length) { const i = next++; reads[i] = await read(users[i].answers, users[i].T); if ((i + 1) % 50 === 0) process.stdout.write(`\rreads ${i + 1}/${users.length}  paid ${paid} cached ${cached} failed ${failed}   `); } }));
console.log(`\nreads done: paid ${paid}, cached ${cached}, failed ${failed}${paid ? `, tokens in/out ${tokensIn}/${tokensOut}` : ''}`);

// Score each user with and without the read, in the real engine.
const res = await pg.evaluate(jobs => {
  const sig = answers => { let h = 5381; const s = answers.map(a => (a.promptId || '') + '\u0001' + (a.rawText || '')).join('\u0002'); for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return answers.length + ':' + h.toString(36); };
  return jobs.map(j => {
    const run = withRead => {
      const E = ENGINE; E.reset(); E.newSession('Bench', ''); E.buildTraitGraph();
      E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, j.answers[i]));
      E.commitPhilosophy(j.phil);
      if (withRead && j.read) { const stored = E.store.get(E.KEYS.phase2Answers) || []; E.store.put(E.KEYS.modelRead, Object.assign({}, j.read, { model: 'eval', sig: sig(stored), at: new Date().toISOString() })); }
      const o = E.runScoringPipeline(); return o.ok ? o.scoreCard.selectedPrimary : null;
    };
    return { base: run(false), model: j.read ? run(true) : null };
  });
}, users.map((u, i) => ({ answers: u.answers, phil: u.phil, read: reads[i] })));
await browser.close(); srv.close();

const rows = users.map((u, i) => ({ ...u, ...res[i] })).filter(x => x.model);
const sigRows = rows.filter(x => x.on >= 1 || x.c > 0);
const textRows = rows.filter(x => x.on >= 1);
const acc = (rs, k) => wilson(rs.filter(x => x[k] === x.T).length, rs.length);
const byOn = {}; for (let on = 0; on <= 8; on++) { const rs = rows.filter(x => x.on === on); byOn[on] = { base: acc(rs, 'base'), model: acc(rs, 'model') }; }
const report = { meta: { ran: new Date().toISOString(), mock: MOCK, bank: BANKN, model: MODEL, n: users.length, scored: rows.length, paid, cached, failed }, anySignal: { base: acc(sigRows, 'base'), model: acc(sigRows, 'model') }, textSignal: { base: acc(textRows, 'base'), model: acc(textRows, 'model') }, byOn };
report.meta.oracle = ORACLE;
const file = OUT + report.meta.ran.replace(/[:.]/g, '-') + (ORACLE ? '-ORACLE' : MOCK ? '-MOCK' : '') + '-bank' + BANKN + '.json';
fs.writeFileSync(file, JSON.stringify(report, null, 1));
console.log(`${ORACLE ? 'ORACLE (a perfect read: the ceiling)' : MOCK ? 'MOCK (random scores, plumbing only, numbers mean nothing)' : 'REAL'} bank ${BANKN}, ${rows.length} users scored -> ${file}`);
console.log(`  any signal : keyword ${report.anySignal.base.pct}%  ->  keyword + model read ${report.anySignal.model.pct}%  [${report.anySignal.model.lo}-${report.anySignal.model.hi}]`);
console.log(`  text signal: keyword ${report.textSignal.base.pct}%  ->  keyword + model read ${report.textSignal.model.pct}%`);
console.log('  by on-type answers (0..8): ' + Object.entries(byOn).map(([k, v]) => `${k}:${v.base.pct}->${v.model.pct}`).join('  '));

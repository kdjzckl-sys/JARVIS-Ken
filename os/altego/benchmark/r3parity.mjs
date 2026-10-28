// R3 parity: does the vm ENGINE reproduce a stored Chromium earlystop run EXACTLY?
//   node os/altego/benchmark/r3parity.mjs [bank=1] [perCell=20]
// Rebuilds earlystop.mjs's users (same seeds, same generator) and compares byK top-1 / dropPrompt to the
// stored runs-earlystop/*-295e907[-bank2].json (ENGINE at 295e907 == 1b65457: only deps/vercel changed since).
import fs from 'node:fs';
import * as BANK1 from './bank.mjs';
import * as BANK2 from './bank2.mjs';
import { loadEngine } from './r3vm.mjs';
const HELD = (process.argv[2] || '1') === '2';
const perCell = +(process.argv[3] || 20);
const ROOT = process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/cappin';
const ON = HELD ? BANK2.ON2 : BANK1.ON, NEUTRAL = HELD ? BANK2.NEUTRAL2 : BANK1.NEUTRAL;
const ARCHS = ['sovereign','sage','warrior','creator','magician','lover','explorer','rebel','caregiver','hero','innocent','jester'];
const ONS = [0,1,2,3,4,5,6,7,8], CONS = [0,0.25,0.5,0.75,1], KS = [0,4,8,12,16,20];
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PHIL = { items: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/items.json', 'utf8')).items, affinity: JSON.parse(fs.readFileSync(ROOT + '/assets/data/philosophy/archetype-map.json', 'utf8')).affinity };
const ORDER = PHIL.items.map(it => it.id);
function makeUser(r, T, on, c) {
  const pick = a => a[Math.floor(r() * a.length)];
  const idx = [0,1,2,3,4,5,6,7]; for (let i = 7; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
  const onSet = new Set(idx.slice(0, on));
  const answers = [0,1,2,3,4,5,6,7].map(i => onSet.has(i) ? pick(ON[T]) + (r() < 0.5 ? ' ' + pick(NEUTRAL) : '') : pick(NEUTRAL) + (r() < 0.4 ? ' ' + pick(NEUTRAL) : ''));
  const phil = {};
  PHIL.items.forEach(it => {
    if (r() < c) { const sc = it.options.map(o => Object.entries(o.keys || {}).reduce((s, [f, w]) => s + w * ((PHIL.affinity[f] || {})[T] || 0), 0)); const best = Math.max(...sc); phil[it.id] = pick(it.options.filter((o, i) => sc[i] === best)).id; }
    else phil[it.id] = pick(it.options).id;
  });
  return { answers, phil };
}
const cells = []; ARCHS.forEach((T, ti) => ONS.forEach(on => CONS.forEach((c, ci) => cells.push({ T, on, c, seed: 7000003 * (ti + 1) + 10007 * on + 101 * ci + (HELD ? 17 : 0) }))));
const users = []; cells.forEach(cell => { const r = rng(cell.seed); for (let k = 0; k < perCell; k++) users.push({ T: cell.T, on: cell.on, c: cell.c, ...makeUser(r, cell.T, cell.on, cell.c) }); });
const { ENGINE: E } = loadEngine(ROOT);
await E.loadPhilosophy();
const t0 = Date.now();
const res = users.map(u => KS.map(k => {
  E.reset(); E.newSession('Bench', ''); const tg = E.buildTraitGraph(); if (!tg || tg.source !== 'none') return { err: 'graph' };
  E.PHASE2_PROMPTS.forEach((pr, i) => E.captureAnswer(pr.id, u.answers[i]));
  const ph = {}; ORDER.slice(0, k).forEach(id => { ph[id] = u.phil[id]; }); E.commitPhilosophy(ph);
  const o = E.runScoringPipeline(); return o.ok ? o.scoreCard.selectedPrimary : { err: o.error };
}));
const good = users.map((u, i) => ({ u, r: res[i] })).filter(x => (x.u.on >= 1 || x.u.c > 0) && !x.r.some(v => typeof v !== 'string'));
const errs = res.filter(r => r.some(v => typeof v !== 'string')).length;
const dir = 'C:/Users/lionelke/Downloads/JARVIS/os/altego/benchmark/runs-earlystop/';
const stored = fs.readdirSync(dir).filter(f => HELD ? f.endsWith('-bank2.json') : !f.includes('bank2')).map(f => JSON.parse(fs.readFileSync(dir + f, 'utf8'))).filter(j => j.meta.perCell === perCell).pop();
console.log(`vm: ${users.length} users x ${KS.length} in ${((Date.now() - t0) / 1000).toFixed(1)}s, errors ${errs}, signal ${good.length}; stored run perCell ${stored ? stored.meta.perCell : 'NONE'} signal ${stored ? stored.meta.signalUsers : '-'}`);
let mismatch = 0;
KS.forEach((k, i) => {
  const n = good.filter(x => x.r[i] === x.u.T).length, pct = +(100 * n / good.length).toFixed(2);
  const s = stored && stored.byK[k].top1.pct; if (stored && pct !== s) mismatch++;
  console.log(`K=${String(k).padStart(2)} vm ${pct}%  stored ${s}%  ${stored && pct === s ? 'EXACT' : 'DIFF'}`);
});
console.log(mismatch ? `PARITY FAIL (${mismatch})` : 'PARITY EXACT');

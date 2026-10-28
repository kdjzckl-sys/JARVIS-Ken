// R3 2026-10-28: which 4 of the 8 shadow items keep every shadow reachable?
//   node os/altego/benchmark/r3-shadow-subsets.mjs   (Class C, no browser)
// Ranks every 4-item subset by (min items reaching a shadow, min opportunity, total opportunity).
import fs from 'node:fs';
const ROOT = (process.env.ALTEGO_ROOT || 'C:/Users/lionelke/Downloads/altego-wt/cappin').replace(/\\/g, '/');
const items = JSON.parse(fs.readFileSync(ROOT + '/assets/data/shadow/items.json', 'utf8')).items;
const SH = ['tyrant','cynic','destroyer','perfectionist','manipulator','addict','wanderer','outlaw','martyr','striver','naive','fool'];
const best = (it, s) => Math.max(0, ...it.options.map(o => (o.keys && o.keys[s]) || 0));
const combos = [];
const K = +(process.argv[2] || 4);
const rec = (start, pick) => { if (pick.length === K) { combos.push(pick.slice()); return; } for (let i = start; i < items.length; i++) { pick.push(i); rec(i + 1, pick); pick.pop(); } };
rec(0, []);
const rows = combos.map(c => {
  const reach = SH.map(s => c.filter(i => best(items[i], s) > 0).length);
  const opp = SH.map(s => c.reduce((a, i) => a + best(items[i], s), 0));
  return { ids: c.map(i => items[i].id), minReach: Math.min(...reach), zero: SH.filter((s, k) => reach[k] === 0), minOpp: Math.min(...opp), totOpp: opp.reduce((a, b) => a + b, 0) };
}).sort((a, b) => (b.minReach - a.minReach) || (b.minOpp - a.minOpp) || (b.totOpp - a.totOpp));
console.log(`items ${items.length}, ${K}-item subsets ${rows.length}`);
rows.slice(0, 6).forEach(r => console.log(`${r.ids.join(',')}  minReach ${r.minReach}  minOpp ${r.minOpp}  totOpp ${r.totOpp}  unreachable: ${r.zero.join(' ') || 'none'}`));
console.log('full 8:', SH.map(s => `${s} ${items.filter(it => best(it, s) > 0).length}`).join(' | '));

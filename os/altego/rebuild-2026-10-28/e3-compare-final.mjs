// E3 (rebuild 2026-10-28): does the integ tip's engine reproduce R3 FINAL?
// Compares two r3prior runs (R3's FINAL vs the integ run) on every number R3 FINAL reports.
// Usage: node os/altego/rebuild-2026-10-28/e3-compare-final.mjs <final.json> <integ.json>
import fs from 'node:fs';
const [a, b] = process.argv.slice(2).map(p => JSON.parse(fs.readFileSync(p, 'utf8')));
const stop = (j) => j.stop.find(s => s.P === 1 && s.cps === '8/12/16' && s.th === 1);
const pr = (j) => j.P.find(p => p.P === 1);
const rows = [
  ['users / signal / zero', j => `${j.meta.users}/${j.meta.signal}/${j.meta.zeroSignal}`],
  ['replication mismatches', j => j.meta.replicationMismatches],
  ['D used', j => j.Dused],
  ['live top-1', j => j.live.top1.pct],
  ['stop 8/12/16 @1.0: top-1', j => stop(j).top1.pct],
  ['stop: same as finishing %', j => stop(j).sameAsOwnFull],
  ['stop: avg quick picks', j => stop(j).avgK],
  ['P=1 all 20: top-1', j => pr(j).top1.pct],
  ['P=1 override moderate', j => pr(j).overrideModerate.diff],
  ['P=1 birth-date flip %', j => pr(j).flip.pct],
  ['P=1 zero-signal gets chart type %', j => pr(j).zeroGetsChartType.pct]
];
let diffs = 0;
console.log('metric'.padEnd(36), 'R3 FINAL'.padStart(14), 'integ'.padStart(14), '');
for (const [n, f] of rows) {
  const x = f(a), y = f(b), same = JSON.stringify(x) === JSON.stringify(y);
  if (!same) diffs++;
  console.log(n.padEnd(36), String(x).padStart(14), String(y).padStart(14), same ? 'same' : 'DIFF');
}
// Whole-object check of every stop rule and every P row, not just the headline ones.
// R3's FINAL ran with R3_PSTOP=1 (21 stop rules); a default run sweeps P 1/1.5/2 (63). Compare the
// stop rules both runs contain, and require every one of the reference's rules to be present.
const k = s => JSON.stringify([s.P, s.cps, s.th]);
const bStop = new Map(b.stop.map(s => [k(s), s]));
const stopSame = a.stop.every(s => bStop.has(k(s)) && JSON.stringify(bStop.get(k(s))) === JSON.stringify(s));
console.log(`stop rules compared: ${a.stop.length} (all identical: ${stopSame})`);
const strip = j => JSON.stringify({ P: j.P, D: j.D, live: j.live, coverage: j.coverage, zero: j.zeroSignalToday });
const whole = stopSame && strip(a) === strip(b);
console.log(`\nall stop rules / P sweep / D sweep / live / coverage identical: ${whole}`);
console.log(`meta: ${a.meta.appCommit} -> ${b.meta.appCommit}`);
process.exit(diffs || !whole ? 1 : 0);

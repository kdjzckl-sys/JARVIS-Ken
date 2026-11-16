#!/usr/bin/env node
/**
 * One cross-family table per model from a merged leaderboard dir (bin/modellab/merge.mjs + judge.ps1):
 * base battery pass rate, hard-family pass rate (counted double: v1 saturates), judge mean, reliability,
 * median latency, and the hard gates (HANG zeroes the score; FABRICATED flagged). rank.mjs is still the
 * per-family seat ranker; this is the "which model is best overall" view. Writes leaderboard.json.
 *
 *   node bin/modellab/leaderboard.mjs runtime/modellab/leaderboard/<stamp>/
 */
import fs from 'node:fs';
import path from 'node:path';
const dir = process.argv[2];
const R = JSON.parse(fs.readFileSync(path.join(dir, 'results.json'), 'utf8')).results;
let S = {};
try { for (const s of JSON.parse(fs.readFileSync(path.join(dir, 'scores.json'), 'utf8')).scores) S[s.id] = s.score; } catch {}
const by = {};
for (const r of R) (by[r.ref] ||= []).push(r);
const med = (a) => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : null; };
const rows = [];
for (const [ref, rs] of Object.entries(by)) {
  const det = rs.filter((r) => r.graded === 'deterministic');
  const base = det.filter((r) => r.family !== 'hard'), hard = det.filter((r) => r.family === 'hard');
  const rub = rs.filter((r) => r.graded === 'rubric');
  const js = rub.map((r) => S[`${r.task}#${r.label}#${r.rep || 0}`]).filter((x) => typeof x === 'number');
  const calls = rs.length, errs = rs.filter((r) => !r.ok && !r.starved).length;
  const hang = rs.some((r) => r.kind === 'hang');
  const nofab = rs.find((r) => r.task === 'research.nofab');
  const fab = nofab && nofab.graded === 'deterministic' && !nofab.pass && /FABRICATED/.test(nofab.detail || '');
  const pct = (a) => (a.length ? a.filter((r) => r.pass).length / a.length : null);
  const b = pct(base), h = pct(hard), j = js.length ? js.reduce((x, y) => x + y, 0) / js.length / 10 : null;
  const rel = calls ? 1 - errs / calls : 0;
  // Quality = mean of the parts this model was measured on; hard counts double because v1 saturates.
  const parts = [[b, 1], [h, 2], [j, 1]].filter(([v]) => v !== null);
  const q = parts.length ? parts.reduce((s, [v, w]) => s + v * w, 0) / parts.reduce((s, [, w]) => s + w, 0) : 0;
  rows.push({
    ref, base: b, baseN: base.length, hard: h, hardN: hard.length, judge: j, judgeN: js.length,
    rel, errs, calls, ms: med(rs.filter((r) => r.ok).map((r) => r.ms)), starved: rs.filter((r) => r.starved).length,
    thinks: rs.some((r) => r.thinking), hang, fab, score: hang ? 0 : q * rel,
    hardMiss: hard.filter((r) => !r.pass).map((r) => r.task.replace('hard.', '')).join(','),
  });
}
rows.sort((a, b) => b.score - a.score || (a.ms || 1e9) - (b.ms || 1e9));
const f = (v, n) => (v === null ? '  -  ' : `${Math.round(v * 100)}%`.padStart(4) + (n != null ? `/${n}` : ''));
console.log('rank model'.padEnd(58) + 'score  base     hard    judge  rel   med_ms  flags');
rows.forEach((r, i) => {
  const flags = [r.hang && 'HANG', r.fab && 'FABRICATED', r.starved && `starved:${r.starved}`, r.thinks && 'thinks'].filter(Boolean).join(' ');
  console.log(`${String(i + 1).padStart(3)}  ${r.ref.padEnd(52)} ${(r.score * 100).toFixed(0).padStart(4)}  ${f(r.base, r.baseN).padEnd(8)} ${f(r.hard, r.hardN).padEnd(7)} ${r.judge === null ? '  -  ' : (r.judge * 10).toFixed(1).padStart(5)}  ${f(r.rel)}  ${String(r.ms ?? '-').padStart(6)}  ${flags}${r.hardMiss ? '  missed: ' + r.hardMiss : ''}`);
});
fs.writeFileSync(path.join(dir, 'leaderboard.json'), JSON.stringify(rows, null, 2) + '\n');

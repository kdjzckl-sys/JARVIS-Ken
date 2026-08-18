#!/usr/bin/env node
/**
 * Fold eval evidence into a proposed firing order per route.
 *
 * The council decides; this script does the arithmetic so the decision argues
 * over numbers instead of impressions. It STAGES a proposal by default and only
 * writes chambers.json with --commit - the same stage-then-ratify discipline as
 * routing/apply.ps1, for the same reason: no agent commits a route change.
 *
 * The score, in order of weight:
 *   correctness  deterministic pass rate, and judge score where a rubric applies.
 *                Nothing else can compensate for this. A fast wrong answer is
 *                worse than no answer, because it looks like work.
 *   reliability  share of calls that returned at all
 *   latency      median ms, normalised - a tiebreak, never a driver
 *
 *   node bin/revolver/rank.mjs --eval-dir runtime/revolver/evals/<stamp>
 *   node bin/revolver/rank.mjs --eval-dir <dir> --commit
 */

import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT } from './lib/keys.mjs';
import { CHAMBERS_FILE, loadChambers } from './lib/revolver.mjs';

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
}

const dir = args['eval-dir'];
if (!dir) { console.error('--eval-dir <runtime/revolver/evals/...> is required'); process.exit(1); }

const results = JSON.parse(fs.readFileSync(path.join(dir, 'results.json'), 'utf8')).results;
let scores = null, labels = null;
try {
  scores = JSON.parse(fs.readFileSync(path.join(dir, 'scores.json'), 'utf8')).scores;
  labels = JSON.parse(fs.readFileSync(path.join(dir, 'labels.json'), 'utf8'));
} catch {
  console.log('No scores.json - ranking on deterministic results only. Rubric tasks are UNSCORED and excluded, not assumed passing.\n');
}

// label -> ref, so judge scores land back on the right chamber
const labelToRef = {};
if (labels) for (const [ref, label] of Object.entries(labels)) labelToRef[label] = ref;

/** { ref: { fit: { correct, total, judgeSum, judgeN, ms[], errors } } } */
const agg = {};
function slot(ref, fit) {
  agg[ref] = agg[ref] || {};
  agg[ref][fit] = agg[ref][fit] || { correct: 0, total: 0, judgeSum: 0, judgeN: 0, ms: [], errors: 0, unscored: 0 };
  return agg[ref][fit];
}

for (const r of results) {
  const s = slot(r.ref, r.fit);
  // An errored call is NOT a wrong answer. A 429 says nothing about quality, and
  // folding it into the correctness denominator would rank a rate-limited
  // chamber as if it had answered incorrectly. Errors hit reliability instead.
  if (r.graded === 'error') { s.errors++; continue; }
  if (typeof r.ms === 'number') s.ms.push(r.ms);
  if (r.graded === 'deterministic') { s.total++; if (r.pass) s.correct++; }
  else if (r.graded === 'pending_judge') { if (!scores) s.unscored++; }
}

if (scores) {
  for (const sc of scores) {
    const ref = labelToRef[sc.label];
    if (!ref) continue;
    const task = results.find((r) => r.ref === ref && r.task === sc.task);
    if (!task) continue;
    const s = slot(ref, task.fit);
    s.judgeSum += Number(sc.score) || 0;
    s.judgeN++;
  }
}

function median(xs) { if (!xs.length) return null; const a = xs.slice().sort((x, y) => x - y); return a[Math.floor(a.length / 2)]; }

/** 0-100. Correctness 70, reliability 20, latency 10. */
function scoreOf(s, allMedians) {
  const detRate = s.total ? s.correct / s.total : null;
  const judgeRate = s.judgeN ? (s.judgeSum / s.judgeN) / 10 : null;
  const parts = [detRate, judgeRate].filter((x) => x !== null);
  const attempted = s.total + s.judgeN + s.errors;

  // No gradeable output at all. Two different situations, and conflating them
  // would be a lie in either direction:
  //   never tried            -> null. Ranks below everything with evidence, but
  //                             is not penalised for a run it was not in.
  //   tried and failed every
  //   time                   -> a real 0. A chamber that always 429s is not
  //                             "unknown", it is unusable right now.
  if (!parts.length) return s.errors ? 0 : null;
  const correctness = parts.reduce((a, b) => a + b, 0) / parts.length;

  const reliability = attempted ? 1 - s.errors / attempted : 0;

  const med = median(s.ms);
  const fastest = Math.min(...allMedians.filter((x) => x != null));
  const latency = med == null || !isFinite(fastest) ? 0.5 : Math.max(0, Math.min(1, fastest / med));

  return +(100 * (0.70 * correctness + 0.20 * reliability + 0.10 * latency)).toFixed(1);
}

const cfg = loadChambers();
const proposals = {};
const report = [];

for (const [routeName, spec] of Object.entries(cfg.routes)) {
  if (routeName.startsWith('_')) continue;
  const fit = spec.fit;
  const current = (spec.order || []).flat();

  const rows = [];
  for (const ref of current) {
    const s = agg[ref]?.[fit];
    if (!s) { rows.push({ ref, score: null, why: 'not evaluated in this run' }); continue; }
    const meds = Object.values(agg).map((f) => median(f[fit]?.ms || []));
    const sc = scoreOf(s, meds);
    rows.push({
      ref, score: sc,
      det: s.total ? `${s.correct}/${s.total}` : '-',
      judge: s.judgeN ? (s.judgeSum / s.judgeN).toFixed(1) : '-',
      errors: s.errors, medianMs: median(s.ms),
      why: sc === null ? (s.unscored ? `${s.unscored} rubric task(s) unjudged` : 'no gradeable result') : '',
    });
  }

  // Scored chambers rank by score. Unscored keep their current relative order
  // and sit BELOW everything with evidence - absence of evidence never promotes.
  const scored = rows.filter((r) => r.score !== null).sort((a, b) => b.score - a.score);
  const unscored = rows.filter((r) => r.score === null);
  const ordered = [...scored, ...unscored];

  // Rebuild tiers: chambers within 5 points are a tier and rotate round-robin.
  const tiers = [];
  for (const r of ordered) {
    const last = tiers[tiers.length - 1];
    const lastScore = last ? rows.find((x) => x.ref === last[0])?.score : null;
    if (last && r.score !== null && lastScore !== null && Math.abs(lastScore - r.score) <= 5) last.push(r.ref);
    else tiers.push([r.ref]);
  }

  proposals[routeName] = tiers;
  report.push({ route: routeName, fit, current: spec.order, proposed: tiers, rows: ordered });
}

console.log('\nREVOLVER rank - proposed firing order\n');
for (const r of report) {
  const changed = JSON.stringify(r.current) !== JSON.stringify(r.proposed);
  console.log(`${r.route}  (${r.fit})${changed ? '   <- CHANGED' : ''}`);
  for (const row of r.rows) {
    console.log(`   ${String(row.score ?? '-').padStart(6)}  ${row.ref.padEnd(46)} det ${String(row.det ?? '-').padEnd(6)} judge ${String(row.judge ?? '-').padEnd(5)} err ${row.errors ?? '-'}  ${String(row.medianMs ?? '-').padStart(6)}ms  ${row.why}`);
  }
  console.log(`   proposed: ${JSON.stringify(r.proposed)}\n`);
}

const stagedPath = path.join(dir, 'proposed-order.json');
fs.writeFileSync(stagedPath, JSON.stringify({ proposals, report }, null, 2), 'utf8');
console.log(`Staged: ${stagedPath}`);

if (!args.commit) {
  console.log('\nNot committed. Review, then re-run with --commit to write these into bin/revolver/chambers.json.');
  console.log('The council stages; Kenneth ratifies - routing/COUNCIL.md section 4.');
  process.exit(0);
}

for (const [routeName, tiers] of Object.entries(proposals)) {
  if (cfg.routes[routeName]) cfg.routes[routeName].order = tiers;
}
cfg.updated = new Date().toISOString().slice(0, 10);
cfg.ranked_from = path.relative(REPO_ROOT, dir).replace(/\\/g, '/');

// UTF-8 with NO BOM, temp file then rename - a partial write here would take the
// whole pool down, and a BOM would break every JSON reader that touches it.
const tmp = CHAMBERS_FILE + `.${process.pid}.tmp`;
fs.writeFileSync(tmp, JSON.stringify(cfg, null, 2) + '\n', 'utf8');
JSON.parse(fs.readFileSync(tmp, 'utf8'));   // re-parse before swapping in
fs.renameSync(tmp, CHAMBERS_FILE);
console.log(`\nCommitted to ${CHAMBERS_FILE}`);

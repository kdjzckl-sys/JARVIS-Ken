#!/usr/bin/env node
/**
 * Merge several bench runs into ONE leaderboard directory, so the judge scores every rubric output in a
 * single anonymized call and rank.mjs ranks every model on one scale.
 *
 * Why it exists (2026-11-15): providers rate-limit separately, so the fastest full sweep is one
 * `bench.mjs --provider X --tag X` per provider, in parallel. But judge.ps1 and rank.mjs each read one
 * directory, and judging four runs in four calls puts four different calibrations on one leaderboard.
 *
 *   node bin/modellab/merge.mjs runtime/modellab/bench/<run-a> runtime/modellab/bench/<run-b> ...
 *   -> runtime/modellab/leaderboard/<stamp>/  results.json  labels.json  judge-input.json  sources.json
 *   then: ./bin/modellab/judge.ps1 -BenchDir <that dir> -Model claude-opus-5-5
 *         node bin/modellab/rank.mjs --bench-dir <that dir>
 *
 * Two properties:
 *   OUTSIDE bench/  models.py globs runtime/modellab/bench/STAR/results.json. A merged copy in there
 *                   would count every row twice.
 *   RELABELED       each run lettered its own models from A, so run-a's "A" and run-b's "A" are different
 *                   models. Labels are reassigned across the merged set; the judge still never sees a name.
 */
import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT } from './lib/keys.mjs';

const dirs = process.argv.slice(2).filter((a) => !a.startsWith('--'));
if (!dirs.length) { console.error('usage: node bin/modellab/merge.mjs <bench-dir> <bench-dir> ...'); process.exit(2); }

const BATTERY = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, 'bin', 'modellab', 'evals', 'battery.json'), 'utf8'));
const TASK = Object.fromEntries(BATTERY.tasks.map((t) => [t.id, t]));

const results = [];
const unavailable = new Set();
const sources = [];
for (const d0 of dirs) {
  const d = path.isAbsolute(d0) ? d0 : path.join(REPO_ROOT, d0);
  const full = path.join(d, 'results.json');
  const part = path.join(d, 'results.partial.json');
  const f = fs.existsSync(full) ? full : fs.existsSync(part) ? part : null;
  if (!f) { console.error(`no results in ${d0} - skipped`); continue; }
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const u of j.unavailable || []) unavailable.add(u);
  results.push(...(j.results || []));
  sources.push({ dir: path.relative(REPO_ROOT, d), file: path.basename(f), rows: (j.results || []).length, battery: j.battery ?? null, complete: f === full });
}

const labels = {};
let next = 0;
const labelFor = (ref) => {
  if (!labels[ref]) {
    let n = next++, s = '';
    do { s = String.fromCharCode(65 + (n % 26)) + s; n = Math.floor(n / 26) - 1; } while (n >= 0);
    labels[ref] = s;
  }
  return labels[ref];
};
for (const ref of [...new Set(results.map((r) => r.ref))]) labelFor(ref);

const submissions = [];
for (const r of results) {
  if (r.graded !== 'rubric') continue;
  const t = TASK[r.task];
  if (!t || !t.rubric) continue;
  r.label = labelFor(r.ref);
  submissions.push({
    id: `${r.task}#${r.label}#${r.rep || 0}`, task: r.task, label: r.label,
    rubric: t.rubric, system: t.system, prompt: t.prompt, output: String(r.output || '').slice(0, 6000),
  });
}

const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
const out = path.join(REPO_ROOT, 'runtime', 'modellab', 'leaderboard', stamp);
fs.mkdirSync(out, { recursive: true });
const w = (n, o) => fs.writeFileSync(path.join(out, n), JSON.stringify(o, null, 2) + '\n');
w('results.json', { run: `merged-${stamp}`, battery: BATTERY.version, merged_from: sources.map((s) => s.dir), unavailable: [...unavailable], results });
w('labels.json', labels);
w('judge-input.json', { submissions });
w('sources.json', sources);

const models = new Set(results.map((r) => r.ref)).size;
console.log(`${sources.length} runs, ${models} models, ${results.length} rows, ${submissions.length} rubric submissions${sources.some((s) => !s.complete) ? ' (includes PARTIAL runs)' : ''}`);
console.log(`out: ${path.relative(REPO_ROOT, out)}`);

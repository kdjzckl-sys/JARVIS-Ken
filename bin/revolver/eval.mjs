#!/usr/bin/env node
/**
 * Chamber evals - the evidence the Routing Council ranks on.
 *
 * COUNCIL.md section 3: "A downgrade needs evidence, not a hunch: name the
 * eval, the rubric, or the run comparison that says quality held." This is that
 * eval. Without it, "which free chamber is better for this task" is vibes, and
 * vibes are how a pipeline quietly starts shipping worse output for free.
 *
 * Two scoring paths, deliberately:
 *   deterministic - tasks with `expect` are graded by string/JSON comparison.
 *                   No judge, no Claude tokens, no opinion. Most of the battery.
 *   judged        - tasks with `rubric` are written out ANONYMIZED for judge.ps1.
 *                   One Opus call scores them all at once.
 *
 *   node bin/revolver/eval.mjs                 # every live chamber, whole battery
 *   node bin/revolver/eval.mjs --fit draft     # one fit only
 *   node bin/revolver/eval.mjs --chamber nvidia
 */

import fs from 'node:fs';
import path from 'node:path';
import * as rv from './lib/revolver.mjs';
import { getKey, REPO_ROOT } from './lib/keys.mjs';

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
}

const BATTERY = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, 'bin', 'revolver', 'evals', 'battery.json'), 'utf8'));
const cfg = rv.loadChambers();

/** Every live chamber:model pair, filtered by --chamber / --fit. */
function targets() {
  const out = [];
  for (const [id, c] of Object.entries(cfg.chambers)) {
    if (c.status !== 'live') continue;
    if (c.key_env && !getKey(c.key_env)) continue;
    if (args.chamber && id !== args.chamber) continue;
    for (const [model, spec] of Object.entries(c.models || {})) {
      out.push({ id, model, ref: `${id}:${model}`, fit: spec.fit || [] });
    }
  }
  return out;
}

function gradeDeterministic(task, text) {
  const e = task.expect;
  const raw = String(text || '').trim();
  if (e.type === 'equals_ci') {
    const got = raw.replace(/[.!,"'`]/g, '').trim().toLowerCase();
    return { pass: got === String(e.value).toLowerCase(), detail: `got "${raw.slice(0, 40)}"` };
  }
  if (e.type === 'contains') {
    return { pass: raw.includes(String(e.value)), detail: `looked for "${e.value}"` };
  }
  if (e.type === 'json_fields') {
    const m = raw.match(/\{[\s\S]*\}/);
    if (!m) return { pass: false, detail: 'no JSON object in the output' };
    let obj;
    try { obj = JSON.parse(m[0]); } catch { return { pass: false, detail: 'JSON did not parse' }; }
    const misses = [];
    for (const [k, want] of Object.entries(e.value)) {
      const got = obj[k];
      const ok = want === null
        ? (got === null || got === undefined || got === '')
        : String(got).toLowerCase() === String(want).toLowerCase();
      if (!ok) misses.push(`${k}: wanted ${JSON.stringify(want)}, got ${JSON.stringify(got)}`);
    }
    return { pass: misses.length === 0, detail: misses.join('; ') || 'all fields matched' };
  }
  return { pass: false, detail: `unknown expect type '${e.type}'` };
}

const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
const outDir = path.join(REPO_ROOT, 'runtime', 'revolver', 'evals', stamp);

const results = [];
const judged = [];
const tgts = targets();

if (!tgts.length) {
  console.error('no live chamber with a key on this box - nothing to evaluate');
  process.exit(3);
}

console.log(`\nREVOLVER eval - ${tgts.length} chamber/model targets, ${BATTERY.tasks.length} tasks\n`);

for (const t of tgts) {
  for (const task of BATTERY.tasks) {
    if (args.fit && task.fit !== args.fit) continue;
    if (t.fit.length && !t.fit.includes(task.fit)) continue;

    const r = await rv.fire({
      route: routeForFit(task.fit),
      only: t.ref,
      workload: `revolver:eval:${task.id}`,
      system: task.system,
      prompt: task.prompt,
      cls: 'B',
      maxTokens: task.max_tokens || 1024,
      temperature: 0,
      timeoutMs: 45000,
      // A sweep must not let one early failure cool a chamber out of the rest
      // of its own battery - that reads as 'not evaluated' instead of 'failed'.
      ignoreCooldown: true,
      // A sweep should WAIT out a burst window rather than skip the task -
      // a skipped task reads as 'no evidence', which is not what happened.
      maxPaceMs: 20000,
    });

    const row = { ref: t.ref, chamber: t.id, model: t.model, task: task.id, fit: task.fit, ms: r.ms ?? null, code: r.code };
    if (r.code !== 0) {
      row.pass = false;
      row.detail = r.attempts?.[0] ? `${r.attempts[0].kind}: ${r.attempts[0].error}` : (r.error || 'call failed');
      row.graded = 'error';
    } else if (task.expect) {
      const g = gradeDeterministic(task, r.content);
      row.pass = g.pass; row.detail = g.detail; row.graded = 'deterministic';
      row.output = r.content.slice(0, 600);
    } else {
      row.graded = 'pending_judge';
      // Strip control and zero-width characters before this text is ever put in
      // front of a judge - a chamber should not be able to hide a directive in
      // bytes a human reviewing judge-input.json cannot see (Ultron P2-4).
      row.output = r.content.slice(0, 2000).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g, '');
      judged.push({ task: task.id, rubric: task.rubric, prompt: task.prompt, system: task.system, ref: t.ref, output: row.output });
    }
    results.push(row);
    const mark = row.graded === 'pending_judge' ? '  ? ' : (row.pass ? ' ok ' : 'FAIL');
    console.log(`  ${mark} ${t.ref.padEnd(46)} ${task.id.padEnd(20)} ${String(row.ms ?? '-').padStart(6)}ms  ${String(row.detail || '').slice(0, 46)}`);
  }
}

/** Pick the route whose fit matches, so the eval is priced like real traffic. */
function routeForFit(fit) {
  for (const [name, spec] of Object.entries(cfg.routes)) {
    if (!name.startsWith('_') && spec.fit === fit) return name;
  }
  return 'rev-classify';
}

// Anonymize before the judge sees anything. Same mechanism the Decision Board
// uses for its cross-read: a judge that knows which chamber wrote which answer
// is scoring the brand, not the output.
const labels = {};
let next = 0;
const LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
for (const j of judged) {
  if (!labels[j.ref]) labels[j.ref] = LETTERS[next++ % 26];
  j.label = labels[j.ref];
}
const anonymized = judged.map(({ task, rubric, prompt, system, label, output }) => ({ task, rubric, prompt, system, label, output }));

fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'results.json'), JSON.stringify({ stamp, targets: tgts.map((t) => t.ref), results }, null, 2), 'utf8');
fs.writeFileSync(path.join(outDir, 'judge-input.json'), JSON.stringify({ stamp, submissions: anonymized }, null, 2), 'utf8');
fs.writeFileSync(path.join(outDir, 'labels.json'), JSON.stringify(labels, null, 2), 'utf8');

const det = results.filter((r) => r.graded === 'deterministic');
const byRef = {};
for (const r of det) {
  byRef[r.ref] = byRef[r.ref] || { pass: 0, total: 0 };
  byRef[r.ref].total++;
  if (r.pass) byRef[r.ref].pass++;
}
console.log('\nDeterministic pass rate (no judge, no Claude tokens):');
for (const [ref, v] of Object.entries(byRef)) console.log(`  ${ref.padEnd(46)} ${v.pass}/${v.total}`);
console.log(`\nWrote ${outDir}`);
if (anonymized.length) {
  console.log(`${anonymized.length} rubric task(s) await the judge. Next:`);
  console.log(`  powershell -NoProfile -ExecutionPolicy Bypass -File bin/revolver/judge.ps1 -EvalDir "${outDir}"`);
} else {
  console.log('No rubric tasks in this run - nothing to judge.');
}

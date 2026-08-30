#!/usr/bin/env node
/**
 * Production feedback - the half that makes this a learning layer rather than
 * a benchmark that ran once.
 *
 * A bench says a model can do a task. Only production says whether the seat got
 * better. `docs/learning-layers-audit.md` is the standing warning: two learning
 * layers in this repo were correctly built, correctly scored, and could not
 * learn anything, because in each case the FEATURES and the LABELS never met.
 * Same anatomy here:
 *
 *   features  which model a seat was on, and when   -> assignments.jsonl
 *   labels    whether its dispatches worked          -> runtime/agent-usage.log
 *   join      the timestamp                          -> this script
 *
 * The join is the part that did not exist. agent-usage.log records agent,
 * status and duration but NOT the model, so before apply.ps1 started appending
 * assignments there was no way to ask "did the repin help" at all.
 *
 * This script REFUSES to invent a verdict from a thin sample. An era with fewer
 * than --min-n dispatches reports `insufficient_data`, which is the correct
 * answer and the one PropSignal's learner took months to be able to give.
 *
 *   node bin/modellab/feedback.mjs
 *   node bin/modellab/feedback.mjs --since 2026-08-01 --min-n 5
 */

import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT } from './lib/keys.mjs';

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
}

const LAB = path.join(REPO_ROOT, 'bin', 'modellab');
const fleet = JSON.parse(fs.readFileSync(path.join(LAB, 'fleet.json'), 'utf8'));
const since = args.since || '2026-08-01';
const MIN_N = Number(args['min-n'] || 5);

/* ── labels: agent-usage.log ───────────────────────────────────────────────── */

const usagePath = path.join(REPO_ROOT, 'runtime', 'agent-usage.log');
const dispatches = [];
if (fs.existsSync(usagePath)) {
  for (const line of fs.readFileSync(usagePath, 'utf8').split(/\r?\n/)) {
    if (!line.trim()) continue;
    const ts = (line.match(/^(\S+)/) || [])[1];
    if (!ts || ts < since) continue;
    const get = (k) => (line.match(new RegExp(`\\b${k}=([^\\s]+)`)) || [])[1] || null;
    const agent = get('agent');
    if (!agent) continue;
    dispatches.push({
      ts, agent,
      base: get('base') || agent.replace(/-(loop|score|brief|reflect|ingest|dispatch|nightly)$/, ''),
      status: get('status'),
      reason: get('reason'),
      ms: Number(get('duration_ms') || 0) || null,
      usd: Number(get('cost_usd') || 0) || 0,
    });
  }
}

/* ── features: assignments.jsonl ───────────────────────────────────────────── */

const assignPath = path.join(REPO_ROOT, 'runtime', 'modellab', 'assignments.jsonl');
const assignments = [];
if (fs.existsSync(assignPath)) {
  for (const line of fs.readFileSync(assignPath, 'utf8').split(/\r?\n/)) {
    if (!line.trim()) continue;
    try { assignments.push(JSON.parse(line)); } catch { /* a torn line is not a reason to stop */ }
  }
}

/* ── the Hermes lane's own evidence ────────────────────────────────────────── */

/**
 * agent-usage.log ledgers the `claude -p` path and, since 2026-08-17, the
 * Hermes dispatch path too (subagent_client -> usage_ledger). But a Hermes call
 * on a free lane costs $0, and a $0 row is indistinguishable from a claude call
 * that failed before it spent. So the profile's own session directory is used
 * as a second, independent witness to whether the seat ran at all.
 */
function lastHermesActivity(agent) {
  const lad = process.env.LOCALAPPDATA || path.join(process.env.USERPROFILE || '', 'AppData', 'Local');
  let newest = 0;
  for (const sub of ['sessions', 'logs']) {
    const d = path.join(lad, 'hermes', 'profiles', agent, sub);
    let entries;
    try { entries = fs.readdirSync(d, { withFileTypes: true }); } catch { continue; }
    for (const e of entries) {
      try {
        const st = fs.statSync(path.join(d, e.name));
        if (st.mtimeMs > newest) newest = st.mtimeMs;
      } catch { /* ignore */ }
    }
  }
  return newest ? new Date(newest).toISOString().slice(0, 10) : null;
}

/* ── report ────────────────────────────────────────────────────────────────── */

const byBase = {};
for (const d of dispatches) {
  byBase[d.base] = byBase[d.base] || [];
  byBase[d.base].push(d);
}

console.log(`modellab feedback - dispatches since ${since}\n`);
console.log(`${dispatches.length} ledgered dispatches, ${assignments.length} recorded assignment changes\n`);

if (!assignments.length) {
  console.log('NO ASSIGNMENT HISTORY. Nothing has been repinned through apply.ps1 yet, so');
  console.log('there is no before/after to compare. What follows is the BASELINE - the');
  console.log('numbers a future repin will be measured against. Take it as the pre-image,');
  console.log('not as a verdict.\n');
}

const rows = [];
for (const [agent, seat] of Object.entries(fleet.seats)) {
  if (seat.engine !== 'hermes') continue;
  const ds = byBase[agent] || [];
  const ok = ds.filter((d) => d.status === 'ok').length;
  const err = ds.filter((d) => d.status === 'error').length;
  const skip = ds.filter((d) => d.status === 'skipped').length;
  const mss = ds.filter((d) => d.ms).map((d) => d.ms).sort((a, b) => a - b);
  const med = mss.length ? mss[Math.floor(mss.length / 2)] : null;
  const usd = ds.reduce((a, d) => a + d.usd, 0);
  const hermes = lastHermesActivity(agent);
  const changes = assignments.filter((a) => a.agent === agent);

  rows.push({
    agent, family: seat.primary,
    pinned: seat.pinned ? `${seat.pinned.provider}:${seat.pinned.model}` : null,
    n: ds.length, ok, err, skip,
    ok_rate: ds.length ? ok / (ok + err || 1) : null,
    median_ms: med, usd: Number(usd.toFixed(2)),
    last_hermes: hermes,
    repins: changes.length,
    verdict: ds.length < MIN_N ? 'insufficient_data' : null,
  });
}

rows.sort((a, b) => b.n - a.n);

console.log('seat        family    n   ok  err skip  ok%   med_ms      $  last hermes  pin');
console.log('─'.repeat(112));
for (const r of rows) {
  console.log([
    r.agent.padEnd(11),
    r.family.padEnd(9),
    String(r.n).padStart(3),
    String(r.ok).padStart(4),
    String(r.err).padStart(4),
    String(r.skip).padStart(4),
    (r.ok_rate == null ? '  — ' : `${(r.ok_rate * 100).toFixed(0)}%`).padStart(5),
    (r.median_ms == null ? '—' : String(r.median_ms)).padStart(8),
    String(r.usd).padStart(7),
    (r.last_hermes || 'never').padStart(12),
    '  ' + (r.pinned || '—'),
  ].join(' '));
}

const quiet = rows.filter((r) => r.n === 0);
const thin = rows.filter((r) => r.n > 0 && r.n < MIN_N);
console.log('');
if (quiet.length) {
  console.log(`SILENT (${quiet.length}): ${quiet.map((r) => r.agent).join(', ')}`);
  console.log('  Zero ledgered dispatches in the window. Check `last hermes` before blaming a');
  console.log('  model - a seat that has not been called cannot be fixed by repinning it.');
}
if (thin.length) {
  console.log(`THIN (${thin.length}): ${thin.map((r) => `${r.agent} n=${r.n}`).join(', ')}`);
  console.log(`  Under the --min-n ${MIN_N} sample gate. Reported as insufficient_data, not as a rate.`);
}

/* ── before/after, per recorded repin ──────────────────────────────────────── */

if (assignments.length) {
  console.log('\n── REPIN OUTCOMES ' + '─'.repeat(58));
  for (const a of assignments) {
    const ds = (byBase[a.agent] || []);
    const before = ds.filter((d) => d.ts < a.ts);
    const after = ds.filter((d) => d.ts >= a.ts);
    const rate = (xs) => {
      const o = xs.filter((d) => d.status === 'ok').length;
      const e = xs.filter((d) => d.status === 'error').length;
      return (o + e) ? o / (o + e) : null;
    };
    const rb = rate(before), ra = rate(after);
    const verdict = after.length < MIN_N
      ? `insufficient_data (${after.length} dispatches since the repin, gate is ${MIN_N})`
      : rb == null
        ? `no baseline - nothing ran before ${a.ts.slice(0, 10)}`
        : `${(rb * 100).toFixed(0)}% -> ${(ra * 100).toFixed(0)}%  ${ra > rb ? 'BETTER' : ra < rb ? 'WORSE' : 'flat'}`;
    console.log(`${a.agent.padEnd(11)} ${a.ts.slice(0, 10)}  ${String(a.from).padEnd(32)} -> ${String(a.to).padEnd(32)}`);
    console.log(`            ${verdict}`);
  }
}

console.log('\nRun after the next full dispatch cycle. A repin judged on the first day is a coin flip with a chart.');

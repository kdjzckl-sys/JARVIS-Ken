#!/usr/bin/env node
/**
 * Run the fleet battery across candidate models and record what happened.
 *
 * Two scoring paths, deliberately split:
 *   deterministic  tasks with `expect` are graded by string / JSON / count
 *                  comparison. No judge, no Claude tokens, no opinion. Nine of
 *                  the thirteen tasks. Where a requirement can be checked
 *                  ("under 50 characters", "exactly 4 objects", "did not
 *                  invent a number") it is checked, not argued about.
 *   judged         tasks with `rubric` are written out ANONYMIZED for judge.ps1.
 *                  One Opus call scores them all at once, and it never learns
 *                  which model produced which answer.
 *
 * An errored call is NOT a wrong answer. A 429 says nothing about quality, and
 * folding it into the correctness denominator would rank a rate-limited model
 * as though it had answered badly. Errors hit reliability instead - which is
 * its own, separately weighted, score.
 *
 *   node bin/modellab/bench.mjs                      # every alive candidate
 *   node bin/modellab/bench.mjs --family write,reel
 *   node bin/modellab/bench.mjs --models "nvidia:moonshotai/kimi-k3,mistral:mistral-medium-latest"
 *   node bin/modellab/bench.mjs --repeat 2           # variance, not a single draw
 */

import fs from 'node:fs';
import path from 'node:path';
import { chat } from './lib/call.mjs';
import { grade } from './lib/grade.mjs';

/** Stable hash of a task's prompt+system. Lets regrade.mjs prove an output answered THIS question. */
function taskHash(t) {
  const s = String(t.system || '') + '\0' + String(t.prompt || '');
  let h = 0;
  for (let i = 0; i < s.length; i++) h = ((h << 5) - h + s.charCodeAt(i)) | 0;
  return String(h);
}
import { REPO_ROOT } from './lib/keys.mjs';

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) args[a.slice(2)] = (process.argv[i + 1] && !process.argv[i + 1].startsWith('--')) ? process.argv[++i] : true;
}

const LAB = path.join(REPO_ROOT, 'bin', 'modellab');
const RUNTIME = path.join(REPO_ROOT, 'runtime', 'modellab');
const BATTERY = JSON.parse(fs.readFileSync(path.join(LAB, 'evals', 'battery.json'), 'utf8'));
const catalog = JSON.parse(fs.readFileSync(path.join(LAB, 'catalog.json'), 'utf8'));

/* ── graders ───────────────────────────────────────────────────────────────── */

/* ── roster ────────────────────────────────────────────────────────────────── */

/** Alive candidates from the last probe, unless --models overrides. */
function roster() {
  if (args.models) {
    return String(args.models).split(',').map((s) => {
      const i = s.indexOf(':');
      const provider = s.slice(0, i).trim();
      // Fall back to the catalog's list_key_env. Without this every Gemini call
      // on the --models path resolves to the unset GOOGLE_API_KEY and the whole
      // lane reads as `no_key` - which would score as a reliability failure for
      // four models that are, in fact, fine.
      return {
        provider, model: s.slice(i + 1).trim(), ref: s.trim(),
        key_env: catalog.providers[provider]?.list_key_env || null,
      };
    });
  }
  const f = path.join(RUNTIME, 'liveness.json');
  if (!fs.existsSync(f)) throw new Error('No runtime/modellab/liveness.json - run probe.mjs first. Benching an id nobody proved alive is how you spend an hour measuring a 404.');
  const live = JSON.parse(fs.readFileSync(f, 'utf8'));
  const seen = new Set();
  const out = [];
  for (const r of [...live.pins, ...live.candidates]) {
    if (!r.alive) continue;
    const ref = `${r.provider}:${r.model}`;
    if (seen.has(ref)) continue;
    if (catalog.providers[r.provider]?.lane === 'blocked') continue;
    if (args.provider && r.provider !== args.provider) continue;
    seen.add(ref);
    out.push({ provider: r.provider, model: r.model, ref, key_env: r.key_env, probe_ms: r.ms });
  }
  return out;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/**
 * Retry a rate-limited call with exponential backoff.
 *
 * A 429 is a fact about a free tier's burst window, not about a model's
 * capability. Recording it as a failed call would make the bench measure the
 * rate limiter - the first run of this battery scored kimi-k3 at 1/13 for
 * exactly that reason, and the model was fine. Only `rate_limited` is retried:
 * a hang, a 404 and a wrong answer are all real signal and are kept.
 */
/**
 * The token cap a call runs at. `--max-tokens N` benches at the CALLER's real cap (2026-11-06): the
 * battery's own 2,048 let two thinking models score 10/10 on finance, and both returned empty content
 * on cockpit routes capped at 700-1,100 because hidden reasoning ate the budget. Bench at the route's cap.
 */
const CAP_OVERRIDE = args['max-tokens'] ? Number(args['max-tokens']) : null;
const capFor = (t) => CAP_OVERRIDE || t.max_tokens || 1024;
const STARVED = new Set(['reasoning_only', 'empty']);

async function callWithBackoff(m, t, timeoutMs, tries = 4) {
  let last = null;
  for (let attempt = 0; attempt < tries; attempt++) {
    const r = await chat(m.provider, m.model, {
      system: t.system, prompt: t.prompt, maxTokens: capFor(t),
      temperature: 0.2, keyEnv: m.key_env, timeoutMs,
    });
    if (r.ok || r.kind !== 'rate_limited') return { ...r, retries: attempt };
    last = r;
    const wait = Math.min(60000, 5000 * Math.pow(2, attempt));
    process.stdout.write(`      429 - waiting ${wait / 1000}s (attempt ${attempt + 1}/${tries})\n`);
    await sleep(wait);
  }
  return { ...last, retries: tries, exhausted: true };
}

async function main() {
  const models = roster();
  const famFilter = args.family ? String(args.family).split(',').map((s) => s.trim()) : null;
  // --tasks id,id (2026-11-15): resume a reaped run on exactly the tasks its checkpoint is missing,
  // instead of re-spending free-tier quota on the ones it already finished.
  const idFilter = args.tasks ? String(args.tasks).split(',').map((s) => s.trim()) : null;
  const tasks = BATTERY.tasks.filter((t) => (!famFilter || famFilter.includes(t.family)) && (!idFilter || idFilter.includes(t.id)));
  const repeat = Number(args.repeat || 1);
  const paceMs = Number(args.pace || 1200);
  const timeoutMs = Number(args.timeout || 90000);

  const stamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19);
  // --tag (2026-11-15): parallel per-provider runs started in the same second would otherwise share one
  // directory and overwrite each other's results.json.
  const tag = args.tag ? '-' + String(args.tag).replace(/[^A-Za-z0-9_-]/g, '') : '';
  const dir = path.join(RUNTIME, 'bench', stamp + tag);
  fs.mkdirSync(dir, { recursive: true });

  console.log(`${models.length} models x ${tasks.length} tasks x ${repeat} = ${models.length * tasks.length * repeat} calls`);
  console.log(`out: ${path.relative(REPO_ROOT, dir)}\n`);

  const results = [];
  const submissions = [];   // anonymized rubric outputs for the judge
  const labels = {};        // label -> ref, kept OUT of the judge's input
  let nextLabel = 0;
  const labelFor = (ref) => {
    if (!labels[ref]) {
      // A..Z, then AA.. - the judge sees a letter, never a model name.
      let n = nextLabel++, s = '';
      do { s = String.fromCharCode(65 + (n % 26)) + s; n = Math.floor(n / 26) - 1; } while (n >= 0);
      labels[ref] = s;
    }
    return labels[ref];
  };

  for (const m of models) labelFor(m.ref);

  // TASK-MAJOR, MODEL-MINOR. Running a whole battery through one model before
  // moving to the next is the obvious order and the wrong one on free tiers:
  // rate limits are per ACCOUNT, so 13 back-to-back calls to one NVIDIA model
  // throttle immediately while the other three NVIDIA models sit idle. MEASURED
  // 2026-08-30: serial order got through 8 of 13 tasks on one model in 20
  // minutes, almost all of it in 429 backoff. Interleaving gives every model on
  // a shared limiter the full width of the roster as spacing, for free.
  // Circuit breaker. MEASURED 2026-08-30: NVIDIA's 429 is PER MODEL, not per
  // account - moonshotai/kimi-k3 was hard-capped on this key while
  // nemotron-3-super and gpt-oss-20b answered in about a second on the same
  // call. Without a breaker one capped model spends 75s of backoff on every
  // task and stalls the whole run. Three consecutive exhaustions and it is
  // dropped, recorded as `unavailable` - the honest verdict for a model this
  // account cannot actually reach, and a different fact from "scored badly".
  const strikes = {};
  const dropped = new Set();

  for (const t of tasks) {
    console.log(`-- ${t.id}  (${t.family})`);
    for (let rep = 0; rep < repeat; rep++) {
      for (const m of models) {
        if (dropped.has(m.ref)) continue;
        const r = await callWithBackoff(m, t, timeoutMs);
        if (r.exhausted) {
          strikes[m.ref] = (strikes[m.ref] || 0) + 1;
          if (strikes[m.ref] >= 3) {
            dropped.add(m.ref);
            console.log(`   ${m.ref.padEnd(42)} DROPPED - rate-limited on 3 consecutive tasks; this key cannot reach it`);
          }
        } else if (r.ok) {
          strikes[m.ref] = 0;
        }
        const row = {
          ref: m.ref, provider: m.provider, model: m.model,
          task: t.id, family: t.family, rep, prompt_hash: taskHash(t),
          ok: r.ok, kind: r.ok ? 'ok' : r.kind, status: r.status ?? 0, ms: r.ms,
          retries: r.retries || 0,
          inTok: r.inTok ?? null, outTok: r.outTok ?? null,
          cap: capFor(t), finish: r.finish ?? null, thinking: Boolean(r.thinking),
          thinkTok: r.thinkTok ?? null, reasoningChars: r.reasoningChars || 0,
        };
        if (!r.ok && STARVED.has(r.kind) && t.expect) {
          // The caller gets NOTHING back. That is a wrong answer at this cap, not a missing data point:
          // excluding it is how a thinking model looked perfect on the calls it did finish.
          row.error = String(r.error || '').slice(0, 200);
          row.graded = 'deterministic';
          row.pass = false;
          row.starved = true;
          row.detail = `STARVED at cap ${capFor(t)}: ${row.kind} (finish=${r.finish}, ${r.reasoningChars || 0} reasoning chars)`;
          console.log(`   ${m.ref.padEnd(42)} FAIL ${String(row.ms).padStart(6)}ms  ${row.detail.slice(0, 70)}`);
        } else if (!r.ok) {
          row.error = String(r.error || '').slice(0, 200);
          console.log(`   ${m.ref.padEnd(42)} ERR ${row.kind}`);
        } else if (t.expect) {
          const g = grade(t, r.text);
          row.graded = 'deterministic';
          row.pass = g.pass;
          row.detail = g.detail;
          row.output = String(r.text).slice(0, 1200);
          console.log(`   ${m.ref.padEnd(42)} ${g.pass ? 'PASS' : 'FAIL'} ${String(row.ms).padStart(6)}ms  ${g.detail.slice(0, 60)}`);
        } else {
          row.graded = 'rubric';
          row.label = labelFor(m.ref);
          row.output = String(r.text);
          submissions.push({
            id: `${t.id}#${row.label}#${rep}`, task: t.id, label: row.label,
            rubric: t.rubric, system: t.system, prompt: t.prompt, output: String(r.text).slice(0, 6000),
          });
          console.log(`   ${m.ref.padEnd(42)} ->judge ${String(row.ms).padStart(6)}ms  (${String(r.text).length} chars)`);
        }
        results.push(row);
        if (paceMs) await sleep(paceMs);
      }
    }
    // Checkpoint after every task (2026-11-15). The 11-15 21:28 run was killed by the low-memory reaper
    // before its single end-of-run write and had to be rebuilt from the console log. models.py already
    // reads results.partial.json; the final write below supersedes it.
    fs.writeFileSync(path.join(dir, 'results.partial.json'), JSON.stringify({ run: stamp + tag, partial: true, source: 'checkpoint', battery: BATTERY.version, cap: CAP_OVERRIDE, unavailable: [...dropped], results }, null, 2) + '\n');
    fs.writeFileSync(path.join(dir, 'labels.json'), JSON.stringify(labels, null, 2) + '\n');
    fs.writeFileSync(path.join(dir, 'judge-input.json'), JSON.stringify({ submissions }, null, 2) + '\n');
  }

  fs.writeFileSync(path.join(dir, 'results.json'), JSON.stringify({ run: stamp + tag, battery: BATTERY.version, cap: CAP_OVERRIDE, unavailable: [...dropped], results }, null, 2) + '\n');
  try { fs.unlinkSync(path.join(dir, 'results.partial.json')); } catch {} // complete run: don't double-count in models.py
  fs.writeFileSync(path.join(dir, 'labels.json'), JSON.stringify(labels, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'judge-input.json'), JSON.stringify({ submissions }, null, 2) + '\n');

  const det = results.filter((r) => r.graded === 'deterministic');
  const errs = results.filter((r) => !r.ok);
  console.log(`\n${results.length} calls | ${det.filter((r) => r.pass).length}/${det.length} deterministic passes | ${errs.length} errors | ${submissions.length} rubric submissions awaiting the judge`);
  console.log(`\nNext:  ./bin/modellab/judge.ps1 -BenchDir ${path.relative(REPO_ROOT, dir).replace(/\\/g, '/')}`);
  console.log(`Then:  node bin/modellab/rank.mjs --bench-dir ${path.relative(REPO_ROOT, dir).replace(/\\/g, '/')}`);
}

main().catch((e) => { console.error(e); process.exit(1); });

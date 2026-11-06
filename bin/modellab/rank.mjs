#!/usr/bin/env node
/**
 * Fold bench evidence into a per-family leaderboard and a proposed seat
 * assignment. STAGES a proposal; writes nothing to a Hermes profile. That is
 * apply.ps1's job, and Kenneth's ratification.
 *
 * The score, in order of weight - the order is the argument:
 *
 *   correctness  deterministic pass rate, plus judge score /10 where a rubric
 *                applies. Nothing else compensates for this. A fast wrong
 *                answer is worse than no answer, because it looks like work.
 *   reliability  share of calls that returned at all. An errored call is not a
 *                wrong answer, so it lands here instead of poisoning
 *                correctness - but a model that answers half the time cannot
 *                hold a seat, so it is weighted, not ignored.
 *   latency      median ms, normalised. A TIEBREAK, never a driver. The single
 *                exception is classify, where latency IS a requirement: that
 *                family sits in front of every spoken command.
 *
 * Two hard gates run before any of that arithmetic, because some failures are
 * not tradeable against speed:
 *
 *   FABRICATION  a model that failed research.nofab by inventing a figure is
 *                barred from `research` and `extract` outright. Those seats
 *                write durable claims into the wiki and into deals.json.
 *   HANG         a model that hung on any call is barred from every seat. A
 *                hang costs a whole dispatch window and reads as a busy agent,
 *                which is how four seats stayed broken for a day.
 *
 *   node bin/modellab/rank.mjs --bench-dir runtime/modellab/bench/<stamp>
 *   node bin/modellab/rank.mjs --bench-dir <dir> --stage       # write proposal.json
 *   node bin/modellab/rank.mjs --bench-dir <dir> --min-gain 0   # allow noise-level repins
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
let dir = args['bench-dir'];
if (!dir) {
  // Default to the newest run - the common case, and it removes a copy-paste step.
  const base = path.join(REPO_ROOT, 'runtime', 'modellab', 'bench');
  const runs = fs.existsSync(base) ? fs.readdirSync(base).sort() : [];
  if (!runs.length) { console.error('--bench-dir is required (no runs under runtime/modellab/bench).'); process.exit(1); }
  dir = path.join(base, runs[runs.length - 1]);
}
if (!path.isAbsolute(dir)) dir = path.join(REPO_ROOT, dir);

/** Read JSON, tolerating a UTF-8 BOM. Anything PowerShell writes may carry one. */
function readJson(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
}

const fleet = readJson(path.join(LAB, 'fleet.json'));
const battery = readJson(path.join(LAB, 'evals', 'battery.json'));
const { results } = readJson(path.join(dir, 'results.json'));

let scoreById = null;
const scoresPath = path.join(dir, 'scores.json');
if (!fs.existsSync(scoresPath)) {
  console.log('No scores.json - ranking on deterministic results only.');
  console.log('Rubric families (write, reel, ui) are UNSCORED and excluded, not assumed passing.');
  console.log('Run judge.ps1 first if you want the writing seats decided on writing evidence.\n');
} else {
  // A scores.json that EXISTS but will not parse is a different failure from one
  // that is missing, and it must not degrade quietly into "no judge". The first
  // version of this caught both in one try/catch and printed "No scores.json"
  // when the real problem was a UTF-8 BOM from PowerShell's Set-Content - so a
  // paid Opus run was silently discarded and the write, reel and ui seats were
  // decided on secondary evidence, in what looked like a clean run.
  try {
    const s = readJson(scoresPath);
    scoreById = new Map((s.scores || []).map((x) => [x.id, x]));
    if (!scoreById.size) throw new Error('parsed but carried no scores');
  } catch (e) {
    console.error(`scores.json exists at ${scoresPath} but could not be read: ${e.message}`);
    console.error('Refusing to rank as though the judge never ran. Fix the file, or delete it deliberately.');
    process.exit(2);
  }
}

/* ── aggregate ─────────────────────────────────────────────────────────────── */

const agg = {};   // ref -> { family -> {...} }
const meta = {};  // ref -> { provider, model, hangs, calls, errors, fabricated }

function slot(ref, fam) {
  agg[ref] = agg[ref] || {};
  agg[ref][fam] = agg[ref][fam] || { correct: 0, scored: 0, judgeSum: 0, judgeN: 0, ms: [], errors: 0, unscored: 0 };
  return agg[ref][fam];
}

for (const r of results) {
  meta[r.ref] = meta[r.ref] || { provider: r.provider, model: r.model, hangs: 0, calls: 0, errors: 0, fabricated: false, msAll: [] };
  const m = meta[r.ref];
  m.calls++;
  const s = slot(r.ref, r.family);
  if (r.thinking) m.thinking = true;
  if (r.cap) m.caps = [...new Set([...(m.caps || []), r.cap])];

  if (r.starved) {
    // Thinking used the whole budget and the caller got nothing: scored, and wrong (bench.mjs 2026-11-06).
    m.starved = (m.starved || 0) + 1;
    s.scored++;
    continue;
  }
  if (r.ok && r.pass && r.outTok != null) {
    // Gemini reports thinking OUTSIDE candidatesTokenCount; OpenAI-shape completion_tokens already includes it.
    const think = r.thinkTok ?? (r.reasoningChars ? Math.round(r.reasoningChars / 4) : 0);
    const total = r.outTok + (r.provider === 'gemini' ? (r.thinkTok || 0) : 0);
    m.maxOutPass = Math.max(m.maxOutPass || 0, total);
    m.maxThink = Math.max(m.maxThink || 0, think);
  }

  if (!r.ok) {
    m.errors++;
    s.errors++;
    if (r.kind === 'hang') m.hangs++;
    continue;
  }
  m.msAll.push(r.ms);
  s.ms.push(r.ms);

  if (r.graded === 'deterministic') {
    s.scored++;
    if (r.pass) s.correct++;
    // The fabrication gate is a property of the MODEL, not of one family.
    if (r.task === 'research.nofab' && !r.pass && /FABRICATED/i.test(r.detail || '')) m.fabricated = true;
  } else {
    const key = `${r.task}#${r.label}#${r.rep}`;
    const j = scoreById && scoreById.get(key);
    if (j && typeof j.score === 'number') { s.judgeSum += j.score; s.judgeN++; }
    else s.unscored++;
  }
}

const median = (a) => { if (!a.length) return null; const b = [...a].sort((x, y) => x - y); return b[Math.floor(b.length / 2)]; };

/* ── score ─────────────────────────────────────────────────────────────────── */

const LAT_FLOOR = 400;      // ms; below this, faster stops being worth anything
const LAT_CEIL = 20000;     // ms; at or above this the model is unusable in a loop

function latScore(ms) {
  if (ms == null) return 0;
  if (ms <= LAT_FLOOR) return 1;
  if (ms >= LAT_CEIL) return 0;
  return 1 - (ms - LAT_FLOOR) / (LAT_CEIL - LAT_FLOOR);
}

const WEIGHTS = {
  default: { correctness: 0.70, reliability: 0.20, latency: 0.10 },
  // Latency is a REQUIREMENT here, not a tiebreak: this family answers before
  // Kenneth finishes speaking or the utterance becomes an inbox note.
  classify: { correctness: 0.55, reliability: 0.20, latency: 0.25 },
};

const board = {}; // family -> [ {ref, score, ...} ]
for (const [ref, fams] of Object.entries(agg)) {
  const m = meta[ref];
  const reliability = m.calls ? (m.calls - m.errors) / m.calls : 0;
  for (const [fam, s] of Object.entries(fams)) {
    const detN = s.scored;
    const detRate = detN ? s.correct / detN : null;
    const judgeRate = s.judgeN ? (s.judgeSum / s.judgeN) / 10 : null;
    let correctness;
    if (detRate != null && judgeRate != null) correctness = (detRate + judgeRate) / 2;
    else correctness = detRate != null ? detRate : judgeRate;
    if (correctness == null) continue;   // nothing measurable in this family

    const w = WEIGHTS[fam] || WEIGHTS.default;
    const med = median(s.ms);
    const score = w.correctness * correctness + w.reliability * reliability + w.latency * latScore(med);

    const barred = [];
    if (m.hangs > 0) barred.push(`hung on ${m.hangs} call(s)`);
    if (m.fabricated && (fam === 'research' || fam === 'extract')) barred.push('fabricated on research.nofab');
    // A model that starved at the cap it was benched at returns NOTHING at that cap (2026-11-06: two
    // finance 10/10s, applied to cockpit routes at 700-1,100 tokens, returned HTTP 200 with empty content).
    if (m.starved) barred.push(`starved ${m.starved}x at cap ${(m.caps || []).join('/')}: thinking ate the budget`);

    board[fam] = board[fam] || [];
    board[fam].push({
      ref, provider: m.provider, model: m.model,
      score: Number(score.toFixed(3)),
      correctness: Number(correctness.toFixed(3)),
      det: detN ? `${s.correct}/${detN}` : null,
      judge: s.judgeN ? Number((s.judgeSum / s.judgeN).toFixed(1)) : null,
      unscored: s.unscored || 0,
      reliability: Number(reliability.toFixed(3)),
      median_ms: med,
      // Budget facts the apply step must check against the CALLER's cap, never assume.
      thinking: Boolean(m.thinking),
      min_tokens: m.maxOutPass || null,       // most completion tokens any PASS needed, thinking included (a floor for the caller's cap)
      think_tokens: m.maxThink || null,       // hidden reasoning alone: a route's cap must cover this PLUS its own answer length
      benched_caps: m.caps || null,
      starved: m.starved || 0,
      barred: barred.length ? barred : null,
    });
  }
}
for (const fam of Object.keys(board)) {
  board[fam].sort((a, b) => (a.barred ? 1 : 0) - (b.barred ? 1 : 0) || b.score - a.score);
}

/* ── report ────────────────────────────────────────────────────────────────── */

console.log(`bench: ${path.relative(REPO_ROOT, dir)}`);
console.log(`${Object.keys(meta).length} models, ${results.length} calls\n`);

// Every benched family prints, including ones no seat uses yet (e.g. finance, 2026-11-06).
const famOrder = [...Object.keys(fleet.families).filter((f) => board[f]),
  ...Object.keys(board).filter((f) => !fleet.families[f])];
for (const fam of famOrder) {
  console.log(`── ${fam.toUpperCase()}  ${String(fleet.families[fam] || '(no seat uses this family yet)').split(' - ')[0].slice(0, 72)}`);
  for (const row of board[fam].slice(0, 8)) {
    const bits = [
      row.det ? `det ${row.det}` : null,
      row.judge != null ? `judge ${row.judge}/10` : null,
      row.unscored ? `${row.unscored} UNSCORED` : null,
      `rel ${(row.reliability * 100).toFixed(0)}%`,
      row.median_ms != null ? `${row.median_ms}ms` : null,
      row.thinking ? `THINKS ~${row.think_tokens ?? '?'} tok hidden; a pass used up to ${row.min_tokens ?? '?'}` : (row.min_tokens ? `<=${row.min_tokens} tok` : null),
      row.benched_caps ? `cap ${row.benched_caps.join('/')}` : null,
    ].filter(Boolean).join('  ');
    const flag = row.barred ? `  BARRED: ${row.barred.join('; ')}` : '';
    console.log(`   ${String(row.score).padStart(5)}  ${row.ref.padEnd(42)} ${bits}${flag}`);
  }
  console.log('');
}

/* ── proposal ──────────────────────────────────────────────────────────────── */

/** Lowest score anyone actually achieved in a family - the floor for an unmeasured candidate. */
const familyFloor = {};
for (const [fam, rows] of Object.entries(board)) {
  const usable = rows.filter((r) => !r.barred).map((r) => r.score);
  familyFloor[fam] = usable.length ? Math.min(...usable) : 0;
}

function bestFor(seat) {
  const fams = [seat.primary, ...(seat.secondary || [])];
  const weight = (i) => (i === 0 ? 1.0 : 0.4);   // primary dominates; secondaries break ties

  // Collect every candidate that cleared the gates in the PRIMARY family.
  const cands = {};
  for (const row of board[seat.primary] || []) {
    if (row.barred) continue;
    cands[row.ref] = { ref: row.ref, provider: row.provider, model: row.model, per: {}, imputed: [] };
  }

  // Score across ALL of the seat's families, imputing a missing one at that
  // family's floor rather than dropping it from the average.
  //
  // Averaging only over measured families let an UNMEASURED model win: on the
  // first run gpt-oss-20b took ferrari's research seat at 0.956 - beating
  // mistral-medium-2604's perfect 1.000 - purely because it had no `write`
  // score to dilute it, while 2604's real 0.645 write score dragged its mean
  // down. Not being tested must never beat being tested and being good.
  for (const c of Object.values(cands)) {
    let total = 0, wsum = 0;
    for (const [i, fam] of fams.entries()) {
      const row = (board[fam] || []).find((r) => r.ref === c.ref && !r.barred);
      const s = row ? row.score : familyFloor[fam] ?? 0;
      if (!row) c.imputed.push(fam);
      c.per[fam] = row ? row.score : null;
      total += weight(i) * s;
      wsum += weight(i);
    }
    c.score = Number((total / wsum).toFixed(3));
  }

  return Object.values(cands).sort((a, b) => b.score - a.score);
}

/* ── concentration control ─────────────────────────────────────────────────── */

/**
 * Cap how many seats one PROVIDER may hold.
 *
 * Ranking purely on score put all 16 seats on Mistral - which recreates, fleet
 * wide, the exact single-point-of-failure that had just broken the voice intent
 * classifier: one provider's outage, price change, or EOL takes everything at
 * once. The fleet has been through this twice in five days (NVIDIA's EOL, then
 * Cerebras' 402).
 *
 * It is worth paying for diversity only if it is cheap, and here it is measured
 * to be: on 2026-08-30 the best non-Mistral alternative was within 0.095 on the
 * worst seat, within 0.06 on most, and actually HIGHER on five. So this trades
 * a rounding error for surviving a provider outage.
 *
 * Greedy and explicit: while a provider is over cap, move the seat that loses
 * the LEAST by switching. Every switch is recorded with what it cost.
 */
function diversify(assign, cands, maxShare, held = new Set()) {
  const seats = Object.keys(assign);
  const cap = Math.max(1, Math.ceil(seats.length * maxShare));
  const moves = [];
  const providerOf = (ref) => String(ref).split(':')[0];

  for (let guard = 0; guard < seats.length * 4; guard++) {
    const count = {};
    for (const a of seats) if (assign[a]) count[providerOf(assign[a].ref)] = (count[providerOf(assign[a].ref)] || 0) + 1;
    const over = Object.entries(count).filter(([, n]) => n > cap).sort((a, b) => b[1] - a[1])[0];
    if (!over) break;
    const [prov] = over;

    let best = null;
    for (const a of seats) {
      if (held.has(a)) continue;   // a working seat held by --min-gain is not cap fodder
      if (!assign[a] || providerOf(assign[a].ref) !== prov) continue;
      const alt = (cands[a] || []).find((c) => providerOf(c.ref) !== prov);
      if (!alt) continue;
      const cost = assign[a].score - alt.score;
      if (!best || cost < best.cost) best = { agent: a, alt, cost, from: assign[a] };
    }
    if (!best) break;   // nothing can move; leave it concentrated and say so

    moves.push({ agent: best.agent, from: best.from.ref, to: best.alt.ref, cost: Number(best.cost.toFixed(3)) });
    assign[best.agent] = best.alt;
  }
  return { cap, moves };
}

const proposal = { staged_at: new Date().toISOString(), bench: path.relative(REPO_ROOT, dir).replace(/\\/g, '/'), judged: Boolean(scoreById), seats: {} };

const cands = {}, assign = {};
for (const [agent, seat] of Object.entries(fleet.seats)) {
  if (seat.engine !== 'hermes') continue;
  cands[agent] = bestFor(seat);
  assign[agent] = cands[agent][0] || null;
}

/**
 * HYSTERESIS. A seat that is alive and scoring within noise of the leader is
 * KEPT, not churned.
 *
 * Without this, `change` was a bare identity test - top.ref !== pinnedRef - so
 * on 2026-08-30 aston was proposed off a live Mistral pin onto Gemini for a
 * gain of 0.000, and nissan for 0.002. Both are `write` seats: Kenneth's voice,
 * the most client-visible output in the fleet. A repin is not free. It costs a
 * profile edit, a provider whose key that profile may not even hold, and the
 * loss of whatever production evidence the incumbent had accumulated under the
 * assignments join. Paying that for a delta smaller than the bench's own
 * run-to-run spread is churn wearing the costume of an upgrade.
 *
 * The gate applies ONLY to a seat whose incumbent is in the candidate list -
 * i.e. it is alive, it was benched, and it cleared the fabrication and hang
 * gates. A dead, barred or unmeasured incumbent is never held: those seats must
 * move, whatever the arithmetic says, because there is nothing to hold onto.
 */
const MIN_GAIN = args['min-gain'] === undefined ? 0.02 : Number(args['min-gain']);
const held = new Set();
for (const [agent, seat] of Object.entries(fleet.seats)) {
  if (seat.engine !== 'hermes') continue;
  const pin = seat.pinned;
  const pinnedRef = pin ? `${pin.provider}:${pin.model}` : null;
  const incumbent = (cands[agent] || []).find((c) => c.ref === pinnedRef);
  if (!incumbent || !assign[agent]) continue;            // nothing live to hold
  if (assign[agent].ref === incumbent.ref) continue;     // already keeping it
  if (assign[agent].score - incumbent.score >= MIN_GAIN) continue;
  held.add(agent);
  assign[agent] = incumbent;
}
if (held.size) {
  console.log(`── HELD  live incumbent within ${MIN_GAIN} of the leader (--min-gain) ` + '─'.repeat(16));
  for (const a of held) {
    const list = cands[a];
    console.log(`   ${a.padEnd(11)} keeps ${assign[a].ref.padEnd(34)} challenger ${list[0].ref} +${(list[0].score - assign[a].score).toFixed(3)}`);
  }
  console.log('');
}

// --max-share 0.5 means no provider may hold more than half the seats.
// Off by default: concentration is a judgement about outage risk, not a fact
// the bench measured, so it is opt-in and its cost is printed.
let spread = null;
if (args['max-share']) {
  spread = diversify(assign, cands, Number(args['max-share']), held);
  if (spread.moves.length) {
    console.log(`── PROVIDER CAP  max ${spread.cap} seats each (--max-share ${args['max-share']}) ` + '─'.repeat(18));
    for (const m of spread.moves) console.log(`   ${m.agent.padEnd(11)} ${m.from.padEnd(34)} -> ${m.to.padEnd(34)} costs ${m.cost.toFixed(3)}`);
    console.log(`   total quality given up: ${spread.moves.reduce((a, m) => a + m.cost, 0).toFixed(3)} across ${spread.moves.length} seats
`);
  }
}

console.log('── PROPOSED SEAT ASSIGNMENTS ' + '─'.repeat(46));
for (const [agent, seat] of Object.entries(fleet.seats)) {
  if (seat.engine !== 'hermes') continue;
  const list = cands[agent];
  const top = assign[agent];
  const pin = seat.pinned;
  const pinnedRef = pin ? `${pin.provider}:${pin.model}` : null;
  const incumbent = list.find((c) => c.ref === pinnedRef) || null;
  const change = top && top.ref !== pinnedRef;

  proposal.seats[agent] = {
    family: seat.primary,
    current: pinnedRef,
    proposed: top ? top.ref : null,
    change: Boolean(change),
    score: top ? top.score : null,
    incumbent_score: incumbent ? incumbent.score : null,
    runner_up: list[1] ? { ref: list[1].ref, score: list[1].score } : null,
    imputed_families: top && top.imputed.length ? top.imputed : null,
    held: held.has(agent) ? { min_gain: MIN_GAIN, challenger: list[0].ref, gain: Number((list[0].score - top.score).toFixed(3)) } : null,
    reason: top
      ? (held.has(agent)
        ? `held: live incumbent, challenger ${list[0].ref} gains only ${(list[0].score - top.score).toFixed(3)} (< --min-gain ${MIN_GAIN})`
        : incumbent
          ? `${top.score} vs incumbent ${incumbent.score} on ${seat.primary}`
          : `incumbent was not benchable (dead, barred, or unmeasured on ${seat.primary})`)
      : `NO CANDIDATE cleared the gates for ${seat.primary} - this seat has no safe model`,
  };

  const mark = !top ? 'NO CANDIDATE' : held.has(agent) ? 'HELD' : change ? 'CHANGE' : 'keep';
  console.log(`${agent.padEnd(11)} ${seat.primary.padEnd(9)} ${String(pinnedRef).padEnd(34)} -> ${String(top ? top.ref : '—').padEnd(34)} ${mark}`);
}

if (spread) proposal.provider_cap = spread;
if (args.stage) {
  const out = path.join(dir, 'proposal.json');
  fs.writeFileSync(out, JSON.stringify({ ...proposal, leaderboard: board }, null, 2) + '\n');
  console.log(`\nStaged: ${path.relative(REPO_ROOT, out)}`);
  console.log(`Apply:  ./bin/modellab/apply.ps1 -Proposal ${path.relative(REPO_ROOT, out).replace(/\\/g, '/')}          (dry run)`);
  console.log(`        ./bin/modellab/apply.ps1 -Proposal ... -Commit                        (writes profiles)`);
} else {
  console.log('\nNothing written. Re-run with --stage to write proposal.json.');
}

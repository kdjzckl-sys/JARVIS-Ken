export const meta = {
  name: 'forge-eng-bench',
  description: 'ANVIL Engineering Bench - CS-specialist seats diagnose one target in isolation, a skeptic re-checks every finding, a scribe writes the brief. Read-only; gated on RAM, commit, disk and cockpit latency.',
  whenToUse: 'From ANVIL, when Kenneth asks for the engineering bench (or names forge-eng-bench) on a bug, a slow surface, a design question or a code path. Run py -3 -I os/forge/bench/preflight.py --json first and pass the JSON as args.preflight, plus args.task in his words and args.date.',
  phases: [
    { title: 'Gate', detail: 'preflight verdict GO / DEGRADED / HOLD sets concurrency' },
    { title: 'Map', detail: 'one CLERK maps the target and picks lenses' },
    { title: 'Bench', detail: 'lens seats in isolation behind the concurrency cap' },
    { title: 'Verify', detail: 'one skeptic per seat tries to refute its findings' },
    { title: 'Brief', detail: 'scribe writes os/forge/bench/runs/ and re-probes localhost' },
  ],
}

// Constitution: os/forge/bench/README.md. Seat contract: .claude/agents/eng-seat.md.
// Lens files: os/forge/bench/lenses/<lens>.md. Harness test: node os/forge/bench/test_workflow.mjs

const LENSES = ['systems', 'architecture', 'data', 'web', 'algorithms', 'reliability']
const LENS_LINE = {
  systems: 'OS, memory/commit, paging, processes, I/O, event loop, latency',
  architecture: 'shared state, queues/bus, retries, idempotency, supervision, failure modes, clocks',
  data: 'source of truth, Postgres/Neon/Supabase, migrations, plans, file-backed state, atomic writes',
  web: 'Next.js App Router, client/server boundary, rendering, bundles, polling, caching, WebView',
  algorithms: 'contracts, edge cases, complexity vs real n, determinism, numerics, in-process races',
  reliability: 'SLIs/SLOs, health checks, gates that cannot fail, torn artifacts, detection, rollback',
}
const SEV = { P0: 0, P1: 1, P2: 2, P3: 3 }
const sevRank = s => (s in SEV ? SEV[s] : 9)

const PREFLIGHT_SCHEMA = {
  type: 'object',
  properties: {
    verdict: { type: 'string', enum: ['GO', 'DEGRADED', 'HOLD'] },
    concurrency: { type: 'integer' },
    free_mb: { type: 'integer' },
    commit_pct: { type: 'number' },
    disk_free_mb: { type: 'integer' },
    cockpit: { type: 'object', properties: { cold_ms: { type: 'integer' }, warm_ms: { type: 'integer' }, slo_ms: { type: 'integer' } } },
    reasons: { type: 'array', items: { type: 'string' } },
    at: { type: 'string' },
  },
  required: ['verdict', 'concurrency'],
}
const CLERK_SCHEMA = {
  type: 'object',
  properties: {
    target_summary: { type: 'string' },
    files: { type: 'array', items: { type: 'object', properties: { path: { type: 'string' }, why: { type: 'string' } }, required: ['path', 'why'] } },
    measurements: { type: 'array', items: { type: 'object', properties: { what: { type: 'string' }, value: { type: 'string' }, command: { type: 'string' } }, required: ['what', 'value', 'command'] } },
    lenses: { type: 'array', items: { type: 'string', enum: LENSES } },
    lens_reasons: { type: 'string' },
    unknowns: { type: 'array', items: { type: 'string' } },
  },
  required: ['target_summary', 'files', 'lenses', 'lens_reasons'],
}
const FINDINGS_SCHEMA = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    summary: { type: 'string' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          title: { type: 'string' },
          severity: { type: 'string', enum: ['P0', 'P1', 'P2', 'P3'] },
          claim: { type: 'string' },
          evidence: { type: 'array', items: { type: 'string' } },
          fix: { type: 'string' },
          verify_by: { type: 'string' },
          falsifier: { type: 'string' },
          confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
          route: { type: 'string', enum: ['stark', 'ultron', 'vision', 'kenneth', 'none'] },
        },
        required: ['id', 'title', 'severity', 'claim', 'evidence', 'fix', 'verify_by', 'falsifier', 'confidence', 'route'],
      },
    },
    not_checked: { type: 'array', items: { type: 'string' } },
    needs_heavy_run: { type: 'array', items: { type: 'string' } },
  },
  required: ['lens', 'summary', 'findings', 'not_checked'],
}
const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'refuted', 'unverifiable'] },
          reason: { type: 'string' },
          checked: { type: 'string' },
          severity_adjusted: { type: 'string', enum: ['P0', 'P1', 'P2', 'P3', 'unchanged'] },
        },
        required: ['id', 'verdict', 'reason', 'checked'],
      },
    },
  },
  required: ['verdicts'],
}
const SCRIBE_SCHEMA = {
  type: 'object',
  properties: { brief_path: { type: 'string' }, written: { type: 'boolean' }, postflight: { type: 'object' } },
  required: ['brief_path', 'written'],
}

// ---------- args ----------
const A = args && typeof args === 'object' ? args : { task: typeof args === 'string' ? args : '' }
const task = String(A.task || '').trim()
if (!task) return { status: 'refused', reason: "args.task is required: what to look at, in Kenneth's words." }
const targets = Array.isArray(A.target) ? A.target.map(String) : A.target ? [String(A.target)] : []
const maxLenses = Math.max(1, Math.min(6, Math.floor(Number(A.max_lenses)) || 4))
const slug = String(A.slug || task).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'run'

// ---------- Gate: no fan-out unless the box can take it ----------
phase('Gate')
let pf = A.preflight && typeof A.preflight === 'object' ? A.preflight : null
let pfSource = 'args'
if (!pf) {
  pfSource = 'agent'
  log('No args.preflight passed: running preflight.py through one low-effort agent.')
  pf = await agent(
    'Run exactly this one command from the repo root and return its JSON fields:\npy -3 -I os/forge/bench/preflight.py --json\nRun nothing else. If the command fails, return verdict HOLD, concurrency 0, and the error text as the only reason.',
    { label: 'preflight', phase: 'Gate', schema: PREFLIGHT_SCHEMA, effort: 'low' },
  )
}
if (!pf || !pf.verdict) return { status: 'hold', reason: 'preflight unavailable: the bench fails closed. Nothing launched.' }
if (pf.verdict === 'HOLD') {
  log(`HOLD: ${(pf.reasons || []).join('; ')}`)
  return { status: 'hold', gate: pf, reason: 'resource guard (free RAM, commit or disk). Nothing launched.' }
}
const cap = Math.max(1, Math.min(4, Math.floor(Number(pf.concurrency)) || 1))
const warmAtGate = pf.cockpit && typeof pf.cockpit.warm_ms === 'number' ? pf.cockpit.warm_ms : -1
const sloMs = (pf.cockpit && pf.cockpit.slo_ms) || 1000
const dateOk = s => /^\d{4}-\d{2}-\d{2}$/.test(String(s || ''))
const date = dateOk(A.date) ? A.date : typeof pf.at === 'string' && dateOk(pf.at.slice(0, 10)) ? pf.at.slice(0, 10) : 'undated'
const briefPath = `os/forge/bench/runs/${date}-${slug}.md`
log(`Gate ${pf.verdict}: ${cap} agent(s) at a time (free ${pf.free_mb} MB, commit ${pf.commit_pct}%, C: ${pf.disk_free_mb} MB, cockpit warm ${warmAtGate} ms).`)

// One limiter for every agent below, so seats + skeptics + scribe never exceed the preflight's number.
function limiter(n) {
  let active = 0
  const queue = []
  const pump = () => {
    while (active < n && queue.length) {
      const job = queue.shift()
      active++
      Promise.resolve()
        .then(job.fn)
        .then(job.resolve, () => job.resolve(null))
        .then(() => { active--; pump() })
    }
  }
  return fn => new Promise(resolve => { queue.push({ fn, resolve }); pump() })
}
const slot = limiter(cap)

// eng-seat is registered at session start; a seat opened before the file existed won't have it.
let fallback = false
async function seat(prompt, opts) {
  if (!fallback) {
    try {
      return await agent(prompt, { ...opts, agentType: 'eng-seat' })
    } catch (e) {
      if (!fallback) log(`eng-seat agent type unavailable (${String((e && e.message) || e).slice(0, 120)}). Falling back to the default subagent; its read-only tool list is NOT enforced in fallback.`)
      fallback = true
    }
  }
  return agent(
    `Your role contract is .claude/agents/eng-seat.md. Read it first and obey it exactly. You are READ-ONLY: never use Write or Edit, and never run a command that changes a file.\n\n${prompt}`,
    opts,
  )
}

// ---------- Map ----------
phase('Map')
const asked = A.lenses === 'all' ? LENSES.slice() : Array.isArray(A.lenses) ? A.lenses.map(String) : null
const fixed = asked ? asked.filter(l => LENSES.includes(l)) : null
if (asked && fixed.length !== asked.length) log(`Ignored unknown lenses: ${asked.filter(l => !LENSES.includes(l)).join(', ')}`)
const lensMenu = LENSES.map(l => `- ${l}: ${LENS_LINE[l]}`).join('\n')
const clerk = await slot(() => seat(
  `MODE: CLERK
TASK (Kenneth's words): ${task}
TARGET HINTS: ${targets.length ? targets.join(', ') : 'none given. Find the target yourself, with scoped searches only.'}
${fixed && fixed.length ? `LENSES ARE FIXED by Kenneth: ${fixed.join(', ')}. Return exactly these as your lens list; still map the target.` : `Pick 2-${maxLenses} lenses from this menu, most relevant first:\n${lensMenu}`}
Return the fact pack: target_summary, files (max 25, path + why), measurements (what, value, exact command), lenses, lens_reasons, unknowns (security questions prefixed "ultron:").`,
  { label: 'clerk', phase: 'Map', schema: CLERK_SCHEMA, effort: 'medium' },
))
if (!clerk) return { status: 'failed', stage: 'map', gate: pf, reason: 'the CLERK returned nothing' }

let lenses = fixed && fixed.length ? fixed : (clerk.lenses || []).filter(l => LENSES.includes(l))
lenses = lenses.filter((l, i) => lenses.indexOf(l) === i)
if (!lenses.length) {
  lenses = ['systems', 'reliability']
  log('CLERK picked no valid lens: defaulting to systems + reliability.')
}
const droppedByCap = fixed && fixed.length ? [] : lenses.slice(maxLenses)
if (droppedByCap.length) {
  lenses = lenses.slice(0, maxLenses)
  log(`Lens cap ${maxLenses}: dropped ${droppedByCap.join(', ')} (pass args.lenses to force them).`)
}
log(`Bench: ${lenses.join(', ')}. ${lenses.length} seats + up to ${lenses.length} skeptics, ${cap} at a time.`)

const pack = JSON.stringify({
  target_summary: clerk.target_summary,
  files: clerk.files || [],
  measurements: clerk.measurements || [],
  unknowns: clerk.unknowns || [],
})
const box = `BOX AT GATE: free ${pf.free_mb} MB, commit ${pf.commit_pct}%, C: ${pf.disk_free_mb} MB, cockpit warm ${warmAtGate} ms. ${cap} agent(s) run at a time. Light commands only (contract: Latency rules).`

// ---------- Bench -> Verify (pipeline: a seat's skeptic starts the moment that seat returns) ----------
phase('Bench')
const rows = await pipeline(
  lenses,
  lens => slot(() => seat(
    `MODE: SEAT ${lens}
TASK (Kenneth's words): ${task}
LENS FILE: os/forge/bench/lenses/${lens}.md. Read it first and stay inside its Owns list.
FACT PACK from the CLERK (re-read any file you cite):
${pack}
${box}
At most 8 findings, ids ${lens}-1, ${lens}-2, ... Zero is a valid answer.`,
    { label: `seat:${lens}`, phase: 'Bench', schema: FINDINGS_SCHEMA },
  )),
  (s, lens) => {
    if (!s) return { lens, seat: null, verdicts: null }
    const findings = Array.isArray(s.findings) ? s.findings : []
    if (!findings.length) return { lens, seat: s, verdicts: [] }
    return slot(() => seat(
      `MODE: VERIFY
You are the skeptic for the ${lens} seat. Refute what does not hold up on re-read.
TASK the seat was given: ${task}
FINDINGS:
${JSON.stringify(findings)}
${box}`,
      { label: `verify:${lens}`, phase: 'Verify', schema: VERDICT_SCHEMA, effort: 'high' },
    )).then(v => ({ lens, seat: s, verdicts: v && Array.isArray(v.verdicts) ? v.verdicts : null }))
  },
)

// ---------- Compile (plain code: nothing dropped, every status explicit) ----------
const all = []
const seatsFailed = []
rows.forEach((r, i) => {
  if (!r || !r.seat) { seatsFailed.push(lenses[i]); return }
  const vmap = {}
  for (const v of r.verdicts || []) if (v && v.id) vmap[v.id] = v
  for (const f of r.seat.findings || []) {
    const v = vmap[f.id]
    const status = r.verdicts === null ? 'unverified' : v ? v.verdict : 'unverified'
    const severity = v && v.severity_adjusted && v.severity_adjusted !== 'unchanged' ? v.severity_adjusted : f.severity
    all.push({
      ...f,
      lens: r.lens,
      severity,
      severity_seat: f.severity,
      status,
      verdict_reason: v ? v.reason : r.verdicts === null ? 'skeptic returned nothing' : 'skeptic gave no verdict for this id',
      checked: v ? v.checked : '',
    })
  }
})
// Isolated lenses landing on the same path:line is a stronger signal; annotate, never merge.
const refOf = f => {
  const ev = Array.isArray(f.evidence) ? f.evidence.join(' ') : String(f.evidence || '')
  const m = ev.match(/[A-Za-z0-9_./\\-]+\.[A-Za-z0-9]+:\d+/)
  return m ? m[0].replace(/\\/g, '/').toLowerCase() : null
}
const byRef = {}
for (const f of all) { f.ref = refOf(f); if (f.ref) (byRef[f.ref] = byRef[f.ref] || []).push(f) }
for (const f of all) {
  f.corroborated_by = f.ref ? byRef[f.ref].filter(g => g !== f && g.lens !== f.lens).map(g => g.lens).filter((l, i, a) => a.indexOf(l) === i) : []
}
const confirmed = all
  .filter(f => f.status === 'confirmed' && f.route !== 'ultron')
  .sort((a, b) => sevRank(a.severity) - sevRank(b.severity) || b.corroborated_by.length - a.corroborated_by.length)
const refuted = all.filter(f => f.status === 'refuted' && f.route !== 'ultron')
const unresolved = all.filter(f => (f.status === 'unverifiable' || f.status === 'unverified') && f.route !== 'ultron')
const toUltron = all.filter(f => f.route === 'ultron') // security fails toward review: every verdict travels with it
const fixQueue = confirmed.filter(f => f.route === 'stark').map(f => ({ id: f.id, severity: f.severity, title: f.title, fix: f.fix, verify_by: f.verify_by }))
const heavy = rows.filter(Boolean).flatMap(r => (r.seat && r.seat.needs_heavy_run) || [])
const notChecked = rows.filter(Boolean).flatMap(r => ((r.seat && r.seat.not_checked) || []).map(x => `${r.lens}: ${x}`))

const compiled = {
  task, date, brief_path: briefPath,
  gate: pf, gate_source: pfSource, concurrency: cap,
  lenses, lenses_dropped_by_cap: droppedByCap, seats_failed: seatsFailed, fallback_used: fallback,
  clerk: { target_summary: clerk.target_summary, files: clerk.files || [], measurements: clerk.measurements || [], unknowns: clerk.unknowns || [], lens_reasons: clerk.lens_reasons },
  confirmed, unresolved, refuted, to_ultron: toUltron, fix_queue: fixQueue,
  needs_heavy_run: heavy, not_checked: notChecked,
}
log(`Compiled: ${confirmed.length} confirmed, ${unresolved.length} unresolved, ${refuted.length} refuted, ${toUltron.length} to ultron.`)

// ---------- Brief ----------
phase('Brief')
const scribe = await slot(() => agent(
  `You are the SCRIBE for one Engineering Bench run (constitution: os/forge/bench/README.md).
First run this once from the repo root and keep its JSON as the postflight: py -3 -I os/forge/bench/preflight.py --json
Then write exactly ONE file, once: ${briefPath} (create the folder if missing). Write nothing else and edit nothing else.
Use ONLY the DATA below plus the postflight. Add no finding, number or claim that is not in them. Plain, direct prose.
Sections, in this order:
1. "# Engineering Bench - <short task> (${date})", then one line: lenses, concurrency, gate verdict, and "fallback used" if fallback_used is true.
2. "## What the bench could not resolve" FIRST: unresolved findings, seats_failed, lenses_dropped_by_cap, not_checked, needs_heavy_run, clerk.unknowns. If none, say so.
3. "## Confirmed findings", ranked P0 to P3: id, title, lens (+ corroborated_by), claim, evidence, fix, verify_by, falsifier.
4. "## Fix queue for stark": in order, one line each.
5. "## Routed to ultron": each with the bench's verdict attached. The bench does not adjudicate security.
6. "## Refuted": one line each with the skeptic's reason.
7. "## Localhost before/after": a table of gate (before) vs postflight (after) for free RAM, commit %, C: free, cockpit cold/warm ms. If warm ms is above ${sloMs} after and was not before, say the run coincided with an SLO miss.
Return brief_path, written (true only if the file exists on disk), and postflight (the JSON object).
DATA:
${JSON.stringify(compiled)}`,
  { label: 'scribe', phase: 'Brief', schema: SCRIBE_SCHEMA, effort: 'medium' },
))

const post = scribe && scribe.postflight && typeof scribe.postflight === 'object' ? scribe.postflight : null
const warmAfter = post && post.cockpit && typeof post.cockpit.warm_ms === 'number' ? post.cockpit.warm_ms : -1
const sloMissAfter = warmAfter > sloMs && !(warmAtGate > sloMs)
if (sloMissAfter) log(`Cockpit warm latency crossed the ${sloMs} ms SLO during this run (${warmAtGate} -> ${warmAfter} ms).`)
const written = !!(scribe && scribe.written)
if (!written) log(`Scribe did not confirm a brief on disk. The compiled data is in the return value; write ${briefPath} from it.`)

return {
  status: written ? 'done' : 'done-no-brief',
  brief_path: written ? scribe.brief_path || briefPath : null,
  gate: { verdict: pf.verdict, concurrency: cap, source: pfSource },
  counts: { confirmed: confirmed.length, unresolved: unresolved.length, refuted: refuted.length, to_ultron: toUltron.length },
  fix_queue: fixQueue,
  lenses, lenses_dropped_by_cap: droppedByCap, seats_failed: seatsFailed, fallback_used: fallback,
  postflight: post, slo_miss_after: sloMissAfter,
  data: written ? undefined : compiled,
}

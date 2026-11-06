// Class C harness for .claude/workflows/forge-eng-bench.js. No model, no tokens.
// Runs the real script body against mocked agent()/pipeline()/parallel() and asserts the gate,
// the concurrency cap, the agentType fallback, lens selection and the compile step.
//   node os/forge/bench/test_workflow.mjs
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import path from 'node:path'
import assert from 'node:assert/strict'

const here = path.dirname(fileURLToPath(import.meta.url))
// BENCH_WORKFLOW points the harness at a mutated copy, to prove the assertions can go red.
const src = readFileSync(process.env.BENCH_WORKFLOW || path.join(here, '..', '..', '..', '.claude', 'workflows', 'forge-eng-bench.js'), 'utf8')
assert.match(src, /^export const meta = \{/, 'script must begin with export const meta')
const body = src.replace(/^export const meta =/, 'const meta =')
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const compile = () => new AsyncFunction('agent', 'parallel', 'pipeline', 'log', 'phase', 'args', 'budget', 'Date', 'Math', body)

// The runtime throws on these (they would break resume). Shadow them so a regression fails here too.
const GuardDate = new Proxy(Date, {
  get(t, p) { if (p === 'now') throw new Error('Date.now() is banned in workflow scripts'); return Reflect.get(t, p) },
  construct(t, a) { if (!a.length) throw new Error('argless new Date() is banned'); return new t(...a) },
})
const GuardMath = new Proxy(Math, { get(t, p) { if (p === 'random') throw new Error('Math.random() is banned'); return Reflect.get(t, p) } })

// Semantics from the workflow reference: pipeline has no barrier; a throwing stage drops the item to null.
const pipeline = (items, ...stages) => Promise.all(items.map(async (item, i) => {
  let prev = item
  try { for (const st of stages) prev = await st(prev, item, i); return prev } catch { return null }
}))
const parallel = thunks => Promise.all(thunks.map(t => Promise.resolve().then(t).catch(() => null)))

const GATE = (conc, verdict = 'GO', warm = 300) => ({
  verdict, concurrency: conc, free_mb: 4000, commit_pct: 80, disk_free_mb: 6000,
  cockpit: { cold_ms: 900, warm_ms: warm, slo_ms: 1000 }, reasons: [], at: '2026-11-06T10:50:00-05:00',
})
const F = (lens, n, sev, route, ref) => ({
  id: `${lens}-${n}`, title: `${lens} finding ${n}`, severity: sev, claim: 'c', evidence: [`${ref} reads x`],
  fix: 'f', verify_by: 'v', falsifier: 'x', confidence: 'high', route,
})

async function run(args, o = {}) {
  const calls = [], logs = []
  let active = 0, maxActive = 0
  const agent = async (prompt, opts = {}) => {
    if (opts.agentType === 'eng-seat' && o.noSeatType) throw new Error("Agent type 'eng-seat' not found")
    calls.push({ label: opts.label, agentType: opts.agentType, prompt })
    active++; maxActive = Math.max(maxActive, active)
    await new Promise(r => setTimeout(r, 4 + (calls.length % 4) * 6))
    active--
    const L = opts.label || ''
    if (L === 'preflight') return o.preflightAgent || GATE(2)
    if (L === 'clerk') return { target_summary: 't', files: [{ path: 'src/a.ts', why: 'w' }], measurements: [], lenses: o.clerkLenses || ['systems', 'web', 'reliability', 'data'], lens_reasons: 'r', unknowns: ['ultron: session cookie?'] }
    if (L.startsWith('seat:')) {
      const lens = L.slice(5)
      if (o.seatNull === lens) return null
      if (o.emptySeat === lens) return { lens, summary: 's', findings: [], not_checked: [] }
      return {
        lens, summary: 's', not_checked: ['nc'], needs_heavy_run: lens === 'web' ? ['next build'] : [],
        findings: [F(lens, 1, 'P1', 'stark', 'src/a.ts:10'), F(lens, 2, 'P2', 'ultron', 'src/b.ts:5'), F(lens, 3, 'P3', 'stark', `src/${lens}.ts:1`)],
      }
    }
    if (L.startsWith('verify:')) {
      const lens = L.slice(7)
      if (o.verifyNull === lens) return null
      return { verdicts: [
        { id: `${lens}-1`, verdict: 'confirmed', reason: 'ok', checked: 'read' },
        { id: `${lens}-2`, verdict: 'refuted', reason: 'no', checked: 'read' },
        { id: `${lens}-3`, verdict: 'unverifiable', reason: 'heavy', checked: 'n/a' },
      ] }
    }
    if (L === 'scribe') {
      const m = prompt.match(/os\/forge\/bench\/runs\/[^\s]+\.md/)
      const data = JSON.parse(prompt.slice(prompt.indexOf('DATA:\n') + 6))
      return { brief_path: m && m[0], written: o.scribeWritten !== false, postflight: o.post || { cockpit: { warm_ms: 400 } }, _data: data }
    }
    throw new Error('unexpected agent label ' + L)
  }
  const result = await compile()(agent, parallel, pipeline, m => logs.push(m), () => {}, args, { total: null }, GuardDate, GuardMath)
  return { result, calls, logs, maxActive, labels: calls.map(c => c.label) }
}

const tests = []
const test = (name, fn) => tests.push({ name, fn })

test('refuses without a task', async () => {
  const r = await run({})
  assert.equal(r.result.status, 'refused'); assert.equal(r.calls.length, 0)
})
test('HOLD in args launches nothing', async () => {
  const r = await run({ task: 'x', preflight: GATE(0, 'HOLD') })
  assert.equal(r.result.status, 'hold'); assert.equal(r.calls.length, 0)
})
test('missing preflight runs one low-effort agent and honours its HOLD', async () => {
  const r = await run({ task: 'x' }, { preflightAgent: GATE(0, 'HOLD') })
  assert.equal(r.result.status, 'hold'); assert.deepEqual(r.labels, ['preflight'])
})
test('GO at concurrency 2: full run, cap respected, statuses compiled', async () => {
  const r = await run({ task: 'Why is the cockpit slow on localhost', date: '2026-11-06', preflight: GATE(2) })
  const x = r.result
  assert.equal(x.status, 'done')
  assert.equal(r.calls.length, 1 + 4 + 4 + 1, 'clerk + 4 seats + 4 skeptics + scribe')
  assert.ok(r.maxActive <= 2, `maxActive ${r.maxActive} > cap 2`)
  assert.deepEqual(x.counts, { confirmed: 4, unresolved: 4, refuted: 0, to_ultron: 4 })
  assert.equal(x.fix_queue.length, 4); assert.ok(x.fix_queue.every(f => f.severity === 'P1'))
  assert.equal(x.brief_path, 'os/forge/bench/runs/2026-11-06-why-is-the-cockpit-slow-on-localhost.md')
  assert.equal(x.fallback_used, false)
  assert.ok(r.calls.filter(c => /^(clerk|seat:|verify:)/.test(c.label)).every(c => c.agentType === 'eng-seat'))
  assert.equal(r.calls.find(c => c.label === 'scribe').agentType, undefined, 'scribe needs Write: default subagent')
})
test('corroboration: isolated lenses on the same path:line are annotated, not merged', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) })
  const data = JSON.parse(r.calls.find(c => c.label === 'scribe').prompt.split('DATA:\n')[1])
  const s1 = data.confirmed.find(f => f.id === 'systems-1')
  assert.deepEqual(s1.corroborated_by.sort(), ['data', 'reliability', 'web'])
  assert.equal(data.confirmed.length, 4, 'nothing merged away')
})
test('concurrency 1 serializes everything', async () => {
  const r = await run({ task: 'x', preflight: GATE(1, 'DEGRADED', 2400) })
  assert.equal(r.result.status, 'done'); assert.equal(r.maxActive, 1)
})
test('concurrency 4 + clerk picks 5: one lens dropped and logged', async () => {
  const r = await run({ task: 'x', preflight: GATE(4) }, { clerkLenses: ['systems', 'web', 'data', 'architecture', 'algorithms'] })
  assert.deepEqual(r.result.lenses_dropped_by_cap, ['algorithms'])
  assert.ok(r.logs.some(l => l.includes('dropped algorithms')))
  assert.ok(r.maxActive <= 4)
})
test("lenses 'all' forces six, no cap", async () => {
  const r = await run({ task: 'x', lenses: 'all', preflight: GATE(4) })
  assert.equal(r.result.lenses.length, 6); assert.deepEqual(r.result.lenses_dropped_by_cap, [])
})
test('unknown lenses ignored and logged', async () => {
  const r = await run({ task: 'x', lenses: ['systems', 'bogus'], preflight: GATE(2) })
  assert.deepEqual(r.result.lenses, ['systems']); assert.ok(r.logs.some(l => l.includes('bogus')))
})
test('agentType missing: falls back, contract inlined by path, still completes', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) }, { noSeatType: true })
  assert.equal(r.result.status, 'done'); assert.equal(r.result.fallback_used, true)
  assert.ok(r.calls.filter(c => /^seat:/.test(c.label)).every(c => c.prompt.startsWith('Your role contract is .claude/agents/eng-seat.md')))
  assert.ok(r.logs.some(l => l.includes('NOT enforced')))
})
test('dead skeptic: that lens is unverified, never confirmed; dead seat is reported', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) }, { verifyNull: 'web', seatNull: 'data' })
  assert.deepEqual(r.result.seats_failed, ['data'])
  assert.ok(!r.result.fix_queue.some(f => f.id.startsWith('web-')))
  assert.equal(r.result.counts.confirmed, 2)
})
test('empty seat skips its skeptic', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) }, { emptySeat: 'web' })
  assert.ok(!r.labels.includes('verify:web'))
})
test('SLO crossed during the run is flagged', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) }, { post: { cockpit: { warm_ms: 1500 } } })
  assert.equal(r.result.slo_miss_after, true)
})
test('scribe failure returns the compiled data instead of losing it', async () => {
  const r = await run({ task: 'x', preflight: GATE(2) }, { scribeWritten: false })
  assert.equal(r.result.status, 'done-no-brief'); assert.ok(r.result.data && r.result.data.confirmed.length === 4)
})

let failed = 0
for (const t of tests) {
  try { await t.fn(); console.log('ok   ' + t.name) } catch (e) { failed++; console.log('FAIL ' + t.name + '\n     ' + e.message) }
}
console.log(`\n${tests.length - failed}/${tests.length} passed`)
process.exit(failed ? 1 : 0)

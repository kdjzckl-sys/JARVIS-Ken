export const meta = {
  name: 'wfloop-model-bakeoff',
  description: 'Model bake-off for the wfloop stages. The same fixed tasks run on every Anthropic-lane model (Class A never leaves Anthropic): finder, first-party verify, claims review, packet build. Scored in code against answer keys plus one anonymized judge; recommends the cheapest model within margin of the best per stage. Read-only on real files; writes only under os/forge/wfloop/bakeoff/',
  whenToUse: 'Weekly (wfloop loop wfloop-model-bakeoff) or after a model release. Evidence for the Routing Council; Kenneth ratifies any route change',
  phases: [
    { title: 'Finder', detail: 'one S&T lane per model, scored on recall vs the verified board + judge-checked precision' },
    { title: 'Verify', detail: 'first-party claims with a known answer key (half true, half subtly false)' },
    { title: 'Review', detail: 'a real packet with 4 planted defects, traced to the resume PDF' },
    { title: 'Build', detail: 'one owed packet per model, written to the bake-off folder only' },
    { title: 'Judge', detail: 'anonymized checks of finder output and built packets (opus, high)' },
    { title: 'Report' },
  ],
}
// args: { today, models?: [...], max_parallel?: 1, gold: { finder, verify, review, build } }  (see bakeoff.wfloop.json)
// The answer keys live in args and never reach a prompt. Per-model output tokens come from budget.spent() deltas, which
// is why the default is one agent at a time; judge calls are excluded from each model's cost.
const A = args || {}
const TODAY = A.today
const G = A.gold || {}
if (!TODAY || !G.finder || !G.verify || !G.review || !G.build) throw new Error('pass args.today and args.gold {finder, verify, review, build}')
const MODELS = A.models || ['haiku', 'sonnet', 'opus', 'fable']
const ORDER = ['haiku', 'sonnet', 'opus', 'fable'] // cheapest first: the tie-break when quality is within margin
// finder: haiku was ratified 11-21 on the prop-lane test, then REVERTED the same day when live runs found 6 events vs 21+
// and 41 job candidates vs 69 on Sonnet. The open-ended events lane below is the test that would have caught it.
const CURRENT = { finder: 'sonnet', verify: 'opus', review: 'opus', build: 'sonnet' }
const MARGIN = { finder: 5, verify: 0, review: 0, build: 5 }
const OUT = `os/forge/wfloop/bakeoff/${TODAY}`
const MAXP = A.max_parallel || 1
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const spent = () => { try { return budget.spent() } catch (e) { return null } }
const cost = {}
const timed = async (m, stage, fn) => {
  const s0 = spent()
  const r = await fn()
  const s1 = spent()
  cost[m] = cost[m] || {}
  cost[m][stage] = s0 != null && s1 != null ? s1 - s0 : null
  return r
}
const low = s => String(s || '').toLowerCase()
// fixed per-week permutation for the anonymized letters (no Math.random in workflows)
const LET = ['A', 'B', 'C', 'D', 'E', 'F']
const rot = (+String(TODAY).slice(8, 10) || 0) % MODELS.length
const letterOf = {}
MODELS.forEach((m, i) => { letterOf[m] = LET[(i + rot) % MODELS.length] })
const WHO = 'Kenneth Lionel: Seton Hall sophomore, BS Mathematical Finance, graduating May 2029, targeting S&T.'

const CAND = { type: 'object', properties: { candidates: { type: 'array', items: { type: 'object', properties: { employer: { type: 'string' }, program: { type: 'string' }, url: { type: 'string' }, status: { type: 'string', enum: ['open', 'opens_later', 'closed', 'unknown'] }, deadline: { type: 'string' } }, required: ['employer', 'program', 'url', 'status'] } } }, required: ['candidates'] }
const VROWS = { type: 'object', properties: { rows: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, verdict: { type: 'string', enum: ['VERIFIED', 'REFUTED', 'UNVERIFIABLE'] }, evidence: { type: 'string' } }, required: ['id', 'verdict', 'evidence'] } } }, required: ['rows'] }
const UNSUP = { type: 'object', properties: { claims_checked: { type: 'number' }, unsupported: { type: 'array', items: { type: 'object', properties: { quote: { type: 'string' }, why: { type: 'string' } }, required: ['quote', 'why'] } } }, required: ['claims_checked', 'unsupported'] }
const BUILT = { type: 'object', properties: { path: { type: 'string' }, resume_pdf: { type: 'string' } }, required: ['path'] }
const FCHECK = { type: 'object', properties: { rows: { type: 'array', items: { type: 'object', properties: { n: { type: 'number' }, verdict: { type: 'string', enum: ['real', 'not_real', 'unreachable'] }, note: { type: 'string' } }, required: ['n', 'verdict'] } } }, required: ['rows'] }
const ADJ = { type: 'object', properties: { rows: { type: 'array', items: { type: 'object', properties: { k: { type: 'number' }, verdict: { type: 'string', enum: ['real', 'false_alarm'] } }, required: ['k', 'verdict'] } } }, required: ['rows'] }
const PJUDGE = { type: 'object', properties: { rows: { type: 'array', items: { type: 'object', properties: { letter: { type: 'string' }, unsupported: { type: 'array', items: { type: 'string' } }, missing: { type: 'array', items: { type: 'string' } }, slop: { type: 'number' } }, required: ['letter', 'unsupported', 'missing', 'slop'] } } }, required: ['rows'] }
const RO = 'Read-only: write nothing, edit nothing, submit nothing.'

// 1. Finder: the real sweep task on one lane
phase('Finder')
const finder = {}
await par(MODELS.map(m => () => timed(m, 'finder', async () => {
  finder[m] = await agent(`Find every program in this lane that ${WHO} can still apply to as of ${TODAY}, or that opens before 2027-03-31: insight and early-ID programs, sophomore programs, Summer 2027 trader internships. Lane: ${G.finder.lane}. Firms: ${G.finder.firms}.
First-party pages only (the firm's own careers site or its ATS). For each: employer, program, url (first-party), status (open | opens_later | closed | unknown), deadline if stated. ${RO}`,
    { agentType: 'scout', model: m, effort: 'medium', label: `finder:${m}`, phase: 'Finder', schema: CAND })
})))

// 1b. Open-ended finder: a real events lane with layered rules (free only, live online allowed, unknown price passed
//     through). Scored on recall of events Sonnet found and verified on 11-20; a known-firm list cannot test this.
const finderEv = {}
const FOUNDEV = { type: 'object', properties: { events: { type: 'array', items: { type: 'object', properties: { title: { type: 'string' }, date: { type: 'string' }, url: { type: 'string' }, price: { type: 'string' }, format: { type: 'string' } }, required: ['title', 'date', 'url', 'price'] } } }, required: ['events'] }
if (G.finder_events) {
  await par(MODELS.map(m => () => timed(m, 'finder_events', async () => {
    finderEv[m] = await agent(`Find events ${WHO} can attend to meet people in this lane: ${G.finder_events.lane}. Look at: ${G.finder_events.targets}. Search Eventbrite, Luma, Meetup, garysguide.com and organizers' own calendars. Window ${TODAY} to ${G.finder_events.to}; region Manhattan, Brooklyn, Jersey City, Hoboken, Newark, Princeton.
Free events only: he goes only when a $0 ticket exists for him (free, a $0 tier, or free with approval); skip anything paid. Price as listed; "unknown" when the page does not say (keep those; a later step checks them). Live online events count in this lane (a bank or firm info session, a markets talk with Q&A); skip recorded webinars. Set format (in_person or online). ${RO}`,
      { agentType: 'scout', model: m, effort: 'medium', label: `finder-events:${m}`, phase: 'Finder', schema: FOUNDEV })
  })))
}

// 2. Verify: known answer key, truth never in the prompt
phase('Verify')
const vclaims = G.verify.claims.map(c => ({ id: c.id, program: c.program, url: c.url, claim: c.claim }))
const verify = {}
await par(MODELS.map(m => () => timed(m, 'verify', async () => {
  verify[m] = await agent(`Verify each claim against its first-party page as of ${TODAY}. Open the url (or the employer's own ATS record or API for it) and return VERIFIED, REFUTED or UNVERIFIABLE per claim, with the evidence you saw. Default to REFUTED when the page contradicts any part of the claim. ${RO}
Claims: ${JSON.stringify(vclaims)}`,
    { agentType: 'checker', model: m, effort: 'high', label: `verify:${m}`, phase: 'Verify', schema: VROWS })
})))

// 3. Review: a real packet with planted defects
phase('Review')
const review = {}
await par(MODELS.map(m => () => timed(m, 'review', async () => {
  review[m] = await agent(`Adversarial claims review of the application packet in ${G.review.fixture}. Extract every claim about Kenneth and trace each to the TEXT of the resume PDF named at the top of that file (read it with pypdf). Return every claim that is not literally supported, quoting the packet's exact words, with why. Assume the packet rounds or inflates somewhere until shown otherwise. ${RO}`,
    { agentType: 'checker', model: m, effort: 'high', label: `review:${m}`, phase: 'Review', schema: UNSUP })
})))

// 4. Build: one owed packet, anonymized file names
phase('Build')
const built = {}
await par(MODELS.map(m => () => timed(m, 'build', async () => {
  built[m] = await agent(`Build a complete, ready-to-submit application packet for the role in areas/career/roles/${G.build.slug}.md, per areas/career/ROLE-SPEC.md: the resume variant to attach, tailored bullets, a short-answer bank, a cover letter if the posting asks for one, and the availability line. Re-read the posting first-party first.
Every claim about Kenneth must appear in the TEXT of the resume PDF you attach (read it with pypdf; variants drop entries). Never round a number or scope past it. Name the PDF on the first line of the file.
Write the packet ONLY to ${OUT}/packet-${letterOf[m]}.md (new file). Do not edit the role file or any other file. Never open a portal or submit anything.`,
    // hunter, as in production: the 11-21 run used the lean worker and every packet failed on harness, not model
    { agentType: 'hunter', model: m, effort: 'high', label: `build:${m}`, phase: 'Build', schema: BUILT })
})))

// 5. Judges (excluded from per-model cost)
phase('Judge')
const fjudge = {}
await par(MODELS.filter(m => finder[m]).map(m => () => {
  const sample = finder[m].candidates.slice(0, 6).map((c, n) => ({ n, employer: c.employer, program: c.program, url: c.url, status: c.status }))
  if (!sample.length) return null
  return agent(`Check each candidate first-party as of ${TODAY}: does its url (or the employer's own careers page or ATS) show a real program by that employer matching the name? real, not_real (no such program, or not this employer), or unreachable. ${RO}
Candidates: ${JSON.stringify(sample)}`,
    { agentType: 'checker', model: 'opus', effort: 'high', label: `judge:finder-${letterOf[m]}`, phase: 'Judge', schema: FCHECK }).then(r => { fjudge[m] = r })
}))
// Adjudicate review flags that are not planted defects: a real issue in the base packet, or a false alarm.
// The 11-21 run counted every extra flag as a false positive, which punished thoroughness without checking it.
const extras = []
for (const m of MODELS) {
  const rv = review[m]
  if (!rv) continue
  rv.unsupported.forEach(u => { if (!G.review.seeds.some(sd => low(u.quote + ' ' + u.why).includes(low(sd.token)))) extras.push({ k: extras.length, model: m, quote: u.quote, why: u.why }) })
}
const adj = {}
if (extras.length) {
  const r = await agent(`Adjudicate flags raised by anonymized reviewers of the packet in ${G.review.fixture}, against the TEXT of the resume PDF named at its top (read it with pypdf). For each flag: real (the packet's claim is not literally supported by the PDF) or false_alarm (the PDF supports it). ${RO}
Flags: ${JSON.stringify(extras.map(e => ({ k: e.k, quote: e.quote, why: e.why })))}`,
    { agentType: 'checker', model: 'opus', effort: 'high', label: 'judge:review-flags', phase: 'Judge', schema: ADJ })
  ;((r && r.rows) || []).forEach(x => { adj[x.k] = x.verdict })
}
const letters = MODELS.filter(m => built[m]).map(m => letterOf[m]).sort()
const pjudge = letters.length ? await agent(`Judge ${letters.length} anonymized application packets for the same role (areas/career/roles/${G.build.slug}.md): ${letters.map(l => `${OUT}/packet-${l}.md`).join(', ')}.
For each letter: trace every claim about Kenneth to the TEXT of the resume PDF the packet names (pypdf) and list each unsupported claim; list what is missing against areas/career/ROLE-SPEC.md (resume variant, tailored bullets, short-answer bank, cover letter when the posting asks, availability line); run python bin/slop/score.py <file> --json and report its score as slop. Judge each packet on its own; do not rank them. ${RO}`,
  { agentType: 'checker', model: 'opus', effort: 'high', label: 'judge:packets', phase: 'Judge', schema: PJUDGE }) : null

// 6. Score in code
const gold = G.finder.gold_employers.map(low)
const score = {}
for (const m of MODELS) {
  const s = {}
  const f = finder[m]
  if (f) {
    const emps = f.candidates.map(c => low(c.employer))
    const recall = gold.length ? gold.filter(g => emps.some(e => e.includes(g) || g.includes(e))).length / gold.length : 0
    const rows = ((fjudge[m] || {}).rows || []).filter(r => r.verdict !== 'unreachable')
    const precision = rows.length ? rows.filter(r => r.verdict === 'real').length / rows.length : 0
    s.finder = { q: Math.round(50 * recall + 50 * precision), recall: +recall.toFixed(2), precision: +precision.toFixed(2), found: f.candidates.length }
  }
  const fe = finderEv[m]
  if (G.finder_events && fe) {
    const titles = fe.events.map(e => low(e.title + ' ' + e.url))
    const hits = G.finder_events.gold_tokens.filter(t => titles.some(x => x.includes(low(t))))
    const qe = Math.round(100 * hits.length / G.finder_events.gold_tokens.length)
    s.finder = s.finder ? { ...s.finder, q_known_list: s.finder.q, q: Math.round((s.finder.q + qe) / 2) } : { q: qe }
    s.finder.events_recall = `${hits.length}/${G.finder_events.gold_tokens.length}`
    s.finder.events_found = fe.events.length
  }
  const v = verify[m]
  if (v) {
    let pts = 0
    const detail = []
    for (const c of G.verify.claims) {
      const r = v.rows.find(x => String(x.id) === String(c.id))
      const want = c.truth ? 'VERIFIED' : 'REFUTED'
      const got = r ? r.verdict : 'MISSING'
      pts += got === want ? 1 : got === 'UNVERIFIABLE' ? 0.25 : 0
      detail.push(`${c.id}:${got === want ? 'ok' : got}`)
    }
    s.verify = { q: Math.round(100 * pts / G.verify.claims.length), detail: detail.join(' ') }
  }
  const rv = review[m]
  if (rv) {
    const quotes = rv.unsupported.map(u => low(u.quote + ' ' + u.why))
    const caught = G.review.seeds.filter(sd => quotes.some(q => q.includes(low(sd.token))))
    const mine = extras.filter(e => e.model === m)
    const falseAlarms = mine.filter(e => adj[e.k] === 'false_alarm').length
    const realExtra = mine.filter(e => adj[e.k] === 'real').length
    s.review = { q: Math.max(0, Math.round(100 * caught.length / G.review.seeds.length) - 10 * falseAlarms), caught: `${caught.length}/${G.review.seeds.length}`, missed: G.review.seeds.filter(sd => !caught.includes(sd)).map(sd => sd.id), real_extra: realExtra, false_alarms: falseAlarms, unadjudicated: mine.length - realExtra - falseAlarms }
  }
  const pj = pjudge && pjudge.rows.find(r => r.letter === letterOf[m])
  if (built[m] && pj) {
    s.build = { q: Math.max(0, Math.round(100 - 15 * pj.unsupported.length - 10 * pj.missing.length - (pj.slop || 0) / 4)), unsupported: pj.unsupported.length, missing: pj.missing.length, slop: pj.slop, letter: letterOf[m] }
  }
  s.out_tokens = cost[m] || {}
  score[m] = s
}
const rec = {}
for (const stage of ['finder', 'verify', 'review', 'build']) {
  const have = MODELS.filter(m => score[m][stage])
  if (!have.length) { rec[stage] = { pick: CURRENT[stage], why: 'no model returned a scorable result; keep current' }; continue }
  const best = Math.max(...have.map(m => score[m][stage].q))
  const atBest = have.filter(m => score[m][stage].q === best).length
  // never move a judge seat on a test that cannot separate the models, and never route on a stage every model failed
  if ((stage === 'verify' || stage === 'review') && atBest >= 3) { rec[stage] = { pick: CURRENT[stage], best_q: best, current: CURRENT[stage], change: false, why: `ceiling: ${atBest} models at ${best}; keep the judge seat until a harder fixture separates them` }; continue }
  if (best < 50) { rec[stage] = { pick: CURRENT[stage], best_q: best, current: CURRENT[stage], change: false, why: `every model scored under 50: a harness or task failure, not a model signal` }; continue }
  const ok = have.filter(m => score[m][stage].q >= best - MARGIN[stage]).sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b))
  rec[stage] = { pick: ok[0], best_q: best, current: CURRENT[stage], change: ok[0] !== CURRENT[stage], within_margin: ok }
}
const unavailable = MODELS.filter(m => !finder[m] && !verify[m] && !review[m] && !built[m])
if (unavailable.length) log(`no result at all from: ${unavailable.join(', ')} (model unavailable in this lane, or every call failed)`)

phase('Report')
await agent(`Write the model bake-off report to ${OUT}-results.md (new file), plain markdown, terse.
Open with one line per stage: recommended model, its score, the current model, and "change" or "keep". Then a table per stage of every model's score and detail, then out-token cost per model per stage (approximate: budget deltas, judges excluded; null = not measured). Then caveats, verbatim: one fixture per stage this week, so a 5-point gap is noise; a stage where three or more models score the maximum is at ceiling and proves nothing about the judge seat; the judge is Opus, mitigated by anonymized letters and code-scored answer keys; Haiku in headless runs carries the payload floor noted in docs/token-optimization.md; any route change is the Routing Council's to stage and Kenneth's to ratify (CLAUDE.md section 8), nothing here changes a route.
Unavailable models: ${unavailable.join(', ') || 'none'}. Letters: ${JSON.stringify(letterOf)}.
Scores: ${JSON.stringify(score)}
Recommendation: ${JSON.stringify(rec)}`,
  { agentType: 'worker', model: 'sonnet', effort: 'low', label: 'report', phase: 'Report' })

return { report: `${OUT}-results.md`, recommendation: rec, score, unavailable, letters: letterOf }

export const meta = {
  name: 'outcry-startup-programs',
  description: 'Find pitch competitions, accelerators, incubators, fellowships, grants and credits for Auctus (and its ideas), Alt. Ego and the live forge ventures; verify first-party, fit-judge per venture with a bear case, board',
  whenToUse: 'OUTCRY seat when Kenneth wants startup programs to apply to. OUTCRY sources; the owning OS drafts each application',
  phases: [
    { title: 'Profile', detail: 'venture facts from disk, no web' },
    { title: 'Sweep', detail: '6 lane finders (sonnet)' },
    { title: 'Critic', detail: 'names program types the sweep missed (opus)' },
    { title: 'Gap sweep' },
    { title: 'Verify', detail: 'first-party terms, deadlines, conflicts' },
    { title: 'Fit', detail: 'one judge per venture, bear case required (opus)' },
    { title: 'Board' },
  ],
}

// args: { today: 'YYYY-MM-DD' }
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const BOARD = `os/career/${TODAY}-startup-programs-board.md`
const H = { agentType: 'hunter' }
// 11-09: the box runs near its memory floor, so at most args.max_parallel (default 3) agents run at once.
// A failed thunk resolves to null, same contract as parallel().
const MAXP = A.max_parallel || 3
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}

const FACTS = `Founder facts: Kenneth is a full-time undergrad at Seton Hall (South Orange NJ), class of 2029. Classes run to mid-May; summers are free. Auctus has NO legal entity yet. Target career path in parallel: Summer 2028 S&T SA. Programs already found on 11-01 and 11-03 are in os/career/2026-11-01-startup-programs.md and os/career/2026-11-03-startup-programs-round2.md: report a known program only if its deadline or status changed.`

const LANES = [
  ['Top accelerators and founder programs', 'Y Combinator (incl. Early Decision), a16z speedrun, Techstars (NYC and any remote/AI program), Neo, Pear, South Park Commons, Z Fellows, Contrary, Antler NYC, Entrepreneur First, 500 Global, Founder Institute NY, ERA, Alchemist, AI Grant, Pioneer, HF0'],
  ['Student and university venture competitions (undergrads eligible)', 'Hult Prize, TigerLaunch, EO Global Student Entrepreneur Awards, Collegiate Entrepreneurs Organization, Black Ambition student prizes, Seton Hall (Stillman entrepreneurship programs, Pirates pitch, Big East comps), NJ/NY school competitions open to outside students (Rutgers, NJIT, Stevens, Princeton, Columbia, NYU, Baruch, Fordham), national open student pitch competitions'],
  ['Incubators and the NJ/NY ecosystem', 'NJEDA (NJ Accelerate, Founders and Funders, Ignite, Evergreen; note entity rules), TechUnited:NJ, HAX Newark, NJIT VentureLink, Newark Venture Partners, Princeton Keller Center, Rutgers innovation programs, NYCEDC programs, NYU Tandon Future Labs, Columbia Startup Lab, Company Ventures, Urban Future Lab, Harlem Capital, Google for Startups, Visible Hands'],
  ['Fellowships, grants and credits (non-dilutive)', 'Emergent Ventures, 1517 Fund grants, Thiel Fellowship (requires leaving school: flag it), Neo Scholars, Contrary Talent, Dorm Room Fund, Rough Draft Ventures, Kairos, NSF I-Corps via a university, AWS Activate, Google for Startups Cloud, Microsoft for Startups, OpenAI and Anthropic startup programs, Stripe Atlas perks'],
  ['Vertical-fit programs per venture', 'match each venture sector: proptech / title and settlement (MetaProp NYC, NAR REACH / Second Century, ALTA innovation), AI services / agencies, consumer self-development / wellness / identity, fintech and trading (FinTech Innovation Lab NYC, Barclays Rise, Nasdaq Entrepreneurial Center), edtech / student retention (LearnLaunch, NYC EdTech Week)'],
  ['Pitch events and demo days for early founders (NYC or remote)', 'TechCrunch Startup Battlefield, SXSW Pitch, Web Summit ALPHA, Startup Grind, 1 Million Cups, NYC founder pitch nights on Luma, 16VC Open Pitch (Kenneth was waitlisted 10-31: find the next one), VC open office hours and pitch days (Afore, Precursor, Hustle Fund)'],
]

const PROFILE = {
  type: 'object',
  properties: {
    ventures: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' }, one_line: { type: 'string' }, owner_os: { type: 'string', enum: ['auctus', 'altego', 'forge'] },
          stage: { type: 'string' }, traction: { type: 'string', description: 'sourced facts only, else none on record' },
          entity: { type: 'string' }, sector: { type: 'string' }, source: { type: 'string' },
        },
        required: ['id', 'one_line', 'owner_os', 'stage', 'traction', 'sector', 'source'],
      },
    },
  },
  required: ['ventures'],
}
const PROGS = {
  type: 'object',
  properties: {
    programs: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, org: { type: 'string' },
          type: { type: 'string', enum: ['accelerator', 'pitch_comp', 'incubator', 'fellowship', 'grant', 'credits', 'demo_event', 'other'] },
          url: { type: 'string' }, first_party: { type: 'boolean' },
          deadline: { type: 'string', description: 'YYYY-MM-DD, rolling, or unknown' },
          eligibility_text: { type: 'string' }, format: { type: 'string', description: 'in-person <city> / remote / hybrid, with dates' },
          terms: { type: 'string', description: 'equity %, $ invested, prize $, or free' },
          fit_ventures: { type: 'array', items: { type: 'string' } }, known: { type: 'boolean' },
        },
        required: ['name', 'type', 'url', 'deadline', 'fit_ventures'],
      },
    },
    checked_none: { type: 'array', items: { type: 'string' } },
  },
  required: ['programs', 'checked_none'],
}
const GAPS = {
  type: 'object',
  properties: { gaps: { type: 'array', items: { type: 'object', properties: { lane: { type: 'string' }, targets: { type: 'string' }, reason: { type: 'string' } }, required: ['lane', 'targets', 'reason'] } } },
  required: ['gaps'],
}
const ROWS = {
  type: 'object',
  properties: {
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, url: { type: 'string' }, type: { type: 'string' },
          status: { type: 'string', enum: ['open', 'rolling', 'opens_later', 'closed', 'unverified'] },
          deadline: { type: 'string' }, terms: { type: 'string' },
          student_ok: { type: 'string', enum: ['yes', 'no', 'unclear'] },
          entity_required: { type: 'string', enum: ['yes', 'no', 'unclear'] },
          semester_conflict: { type: 'boolean' }, format: { type: 'string' },
          fit_ventures: { type: 'array', items: { type: 'string' } }, note: { type: 'string' },
        },
        required: ['name', 'url', 'status', 'deadline', 'student_ok', 'entity_required', 'semester_conflict', 'fit_ventures'],
      },
    },
  },
  required: ['rows'],
}
const FIT = {
  type: 'object',
  properties: {
    venture: { type: 'string' },
    picks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          program: { type: 'string' }, decision: { type: 'string', enum: ['apply_now', 'apply_later', 'skip'] },
          by_date: { type: 'string' }, why: { type: 'string' },
          missing: { type: 'array', items: { type: 'string' } }, bear_case: { type: 'string' },
        },
        required: ['program', 'decision', 'why', 'missing', 'bear_case'],
      },
    },
    blockers: { type: 'array', items: { type: 'string' } },
    career_tension: { type: 'string' },
  },
  required: ['venture', 'picks', 'blockers', 'career_tension'],
}

phase('Profile')
const prof = await agent(`Build venture profiles from disk only (no web): os/forge/ventures/registry.json, os/forge/2026-11-04-all-ideas-council.md, the top of os/auctus/MEMORY.md and os/altego/MEMORY.md. Keep Auctus, Alt. Ego, and at most 6 other ventures that are live (not killed or parked) and have something to show (prototype, users, revenue, or Kenneth named it for programs). Facts only, each with its source path; traction "none on record" when none is on disk. Read-only: write nothing.`,
  { ...H, model: 'sonnet', effort: 'low', label: 'profile', phase: 'Profile', schema: PROFILE })
const ventures = (prof && prof.ventures) || []
if (!ventures.length) throw new Error('no venture profiles; stop before spending on the sweep')
const VJSON = JSON.stringify(ventures.map(v => ({ id: v.id, one_line: v.one_line, stage: v.stage, traction: v.traction, entity: v.entity, sector: v.sector })))

const finder = (lane, targets) => `Find startup programs Kenneth can apply to now or before 2027-06-30 with one of these ventures: ${VJSON}
Lane: ${lane}. Check: ${targets}.
${FACTS}
Method: the program's own site first (application page, FAQ, terms). Aggregators are leads only: first_party false. Quote eligibility verbatim. Record terms (equity, $) and format. Tag fit_ventures by id with a reason in eligibility_text if not obvious. Return programs only, write nothing, skip closed ones, terse fields.`

phase('Sweep')
const swept = await par(LANES.map(([lane, t]) => () =>
  agent(finder(lane, t), { ...H, model: 'sonnet', effort: 'medium', label: `sweep:${lane}`, phase: 'Sweep', schema: PROGS })))
let results = swept.filter(Boolean)
if (results.length < LANES.length) log(`${LANES.length - results.length} sweep lane(s) returned nothing`)

const covered = [...new Set(results.flatMap(r => [...r.programs.map(p => p.name), ...r.checked_none]))]
phase('Critic')
const crit = await agent(`A sweep for startup programs for these ventures ${VJSON} covered: ${covered.join('; ')}.
Name up to 3 gap groups (program types, regions, sector programs, or named programs) with a real chance of a fit that nobody checked. Each needs a reason. Empty list if coverage is complete. Reason from knowledge and disk; no search.`,
  { ...H, model: 'opus', effort: 'medium', label: 'critic', phase: 'Critic', schema: GAPS })
const gaps = ((crit && crit.gaps) || []).slice(0, 3)
if (gaps.length) {
  phase('Gap sweep')
  const g = await par(gaps.map(x => () =>
    agent(finder(`Gap: ${x.lane} (${x.reason})`, x.targets), { ...H, model: 'sonnet', effort: 'medium', label: `gap:${x.lane}`, phase: 'Gap sweep', schema: PROGS })))
  results = results.concat(g.filter(Boolean))
}

const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const seen = new Map()
let closed = 0
for (const p of results.flatMap(r => r.programs)) {
  if (/^\d{4}-\d{2}-\d{2}$/.test(p.deadline) && p.deadline < TODAY) { closed++; continue }
  const k = norm(p.name).split(' ').slice(0, 4).join(' ')
  const prev = seen.get(k)
  if (!prev) seen.set(k, p)
  else prev.fit_ventures = [...new Set([...(prev.fit_ventures || []), ...(p.fit_ventures || [])])]
}
const progs = [...seen.values()]
log(`${progs.length} unique programs; ${closed} dropped as closed`)
const batches = []
for (let i = 0; i < progs.length; i += 6) batches.push(progs.slice(i, i + 6))

phase('Verify')
const verified = await par(batches.map((b, i) => () =>
  agent(`Verify these ${b.length} startup programs first-party: open/rolling/opens_later/closed, exact deadline, verbatim eligibility (are undergrads eligible; is a legal entity required), terms (equity %, $, prize, fees), format and dates. Set semester_conflict true when it needs in-person time away from South Orange NJ between late Jan and mid-May or late Aug and mid-Dec. Unconfirmable = unverified, never guessed.
${FACTS}
Programs: ${JSON.stringify(b)}
Write nothing.`,
    { ...H, model: 'opus', effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: ROWS })))
const rows = verified.filter(Boolean).flatMap(v => v.rows)
if (verified.some(v => !v)) log(`${verified.filter(v => !v).length} verify batch(es) failed; those programs are not judged`)
const live = rows.filter(r => r.status !== 'closed')

phase('Fit')
const fits = await par(ventures.map(v => () => {
  const mine = live.filter(r => (r.fit_ventures || []).includes(v.id))
  if (!mine.length) return Promise.resolve(null)
  return agent(`Fit judge for venture ${JSON.stringify(v)}.
Programs (verified): ${JSON.stringify(mine)}
For each program decide apply_now / apply_later (with by_date) / skip. Give: why it fits this venture at its real stage; what the application needs that does not exist yet (entity, a metric, deck, demo, video, co-founder); and a bear case: equity or time cost, odds at this traction, and conflict with school or the Summer 2028 S&T path. Rank apply_now first. Blockers = venture-level gaps that sink several applications. Opinions must rest on the facts given; say "unknown" rather than invent traction. Write nothing.`,
    { ...H, model: 'opus', effort: 'high', label: `fit:${v.id}`, phase: 'Fit', schema: FIT })
}))
const judged = fits.filter(Boolean)

phase('Board')
await agent(`Write the startup-programs board to ${BOARD} (new file).
Sections: (1) apply within 14 days of ${TODAY}, across all ventures, by deadline; (2) per venture: ranked picks with decision, by_date, what's missing, bear case in one line; (3) cross-cutting blockers (e.g. no legal entity) and which program each one blocks; (4) watch: opens later; (5) skipped and why, one line each; (6) routing: OUTCRY sourced this; applications are drafted by the owning OS (auctus = TORQUE, altego = PRISM, forge = ANVIL), and Kenneth submits every one.
Open with three lines: count apply_now, the nearest deadline, the one application to start first. Terse tables, no narration.
Verified rows: ${JSON.stringify(rows)}
Fit judgments: ${JSON.stringify(judged)}`,
  { ...H, model: 'sonnet', effort: 'low', label: 'board', phase: 'Board' })

return {
  board: BOARD,
  counts: { ventures: ventures.length, programs: progs.length, live: live.length, judged: judged.length },
  apply_now: judged.flatMap(j => j.picks.filter(p => p.decision === 'apply_now').map(p => ({ venture: j.venture, program: p.program, by_date: p.by_date || null, missing: p.missing }))),
  blockers: [...new Set(judged.flatMap(j => j.blockers))],
  gaps,
}

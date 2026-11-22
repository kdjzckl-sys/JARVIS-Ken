export const meta = {
  name: 'torque-funding-apply',
  description: 'Auctus funding: build or refresh an Auctus application core, refresh accelerator / incubator / grant / small-business / pitch programs, verify first-party, fit-judge with a services-business bear case, draft complete applications from the core only, adversarially check every claim, board. Kenneth submits every one',
  whenToUse: 'TORQUE seat (or JARVIS on Kenneth\'s ask, 2026-11-20: "accelerator/incubator programs etc for funding for Auctus"). Reuses OUTCRY\'s latest startup-programs board when it is fresh, so sourcing is not paid twice',
  phases: [
    { title: 'Core', detail: 'create or refresh os/auctus/funding/APPLICATION-CORE.md from disk (sonnet), then refute it (opus)' },
    { title: 'Sweep', detail: '5 Auctus lanes (sonnet); skipped when the OUTCRY board is fresh' },
    { title: 'Verify', detail: 'first-party status, deadline, terms (opus)' },
    { title: 'Fit', detail: 'apply_now / apply_later / skip with a bear case (opus)' },
    { title: 'Draft', detail: 'one complete application per pick, from the core only (sonnet)' },
    { title: 'Check', detail: 'every claim traced to the core (opus); a fix pass only where it fails' },
    { title: 'Board' },
  ],
}

// args: { today: 'YYYY-MM-DD', max_drafts?: 4, sweep?: 'auto'|'full'|'skip', board_max_age?: 7, max_parallel?: 3 }
// Token plan (docs/token-optimization.md): finders and drafters on sonnet, verify / fit / check on opus,
// lean agent types (scout, checker, worker), no verify spend on an empty list, fix pass only on failed checks.
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const MAX_DRAFTS = A.max_drafts == null ? 4 : A.max_drafts
const SWEEP = A.sweep || 'auto'
const MAX_AGE = A.board_max_age == null ? 7 : A.board_max_age
const CORE = 'os/auctus/funding/APPLICATION-CORE.md'
const DIR = `os/auctus/funding/apply/${TODAY}`
const BOARD = `os/auctus/funding/${TODAY}-FUNDING-BOARD.md`
const MAXP = A.max_parallel || 3 // the box runs near its memory floor
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const day = s => { const m = String(s || '').match(/(\d{4})-(\d{2})-(\d{2})/); return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / 864e5 : null }
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const slug = s => norm(s).split(' ').slice(0, 6).join('-')
const FILE_RULE = 'Never open a form for writing, never create an account, never submit. Kenneth submits every application himself.'
const CLIENT_RULE = 'Client and prospect names are Class A: describe them by segment ("a NJ real-estate brokerage") unless the core marks that client as a named public reference Kenneth approved.'

const LANES = [
  ['Accelerators that take AI-enabled services and agency models', 'Y Combinator (AI-enabled services batches; Early Decision), a16z speedrun, Techstars AI programs, Antler NYC, Entrepreneur First, Neo, Pear, Z Fellows, Contrary, HF0; note which say they reject services or agency businesses'],
  ['Student and university competitions and funds (undergrads eligible)', 'Seton Hall CIE (Pirates Pitch, LaunchPad, Gebhardt, Endowed Fund), TiE U Jersey, BIG EAST, UPitchNJ, Hult Prize, TigerLaunch, CEO, EO GSEA, open competitions at Rutgers, NJIT, Stevens, Princeton, Columbia, NYU, Baruch, Fordham'],
  ['Small-business and services programs (grants, loans, cohorts)', 'NJEDA (entity rules), NJ SBDC, SCORE, SBA programs, NYC SBS, Goldman Sachs 10,000 Small Businesses (revenue floor: flag), Comcast RISE, Verizon Small Business Digital Ready, Amazon / Google / FedEx small-business grants, NJ and NY chamber of commerce startup programs'],
  ['Non-dilutive credits and partner programs (in-kind, label as not cash)', 'AWS Activate, Google for Startups Cloud, Microsoft for Startups Founders Hub, OpenAI and Anthropic startup programs, HubSpot for Startups, Stripe Atlas perks, Zapier / Make / n8n partner and expert programs (these also send leads)'],
  ['NJ / NY ecosystem pitch nights and demo days', 'TechUnited:NJ, Newark Venture Partners, NJ Tech Meetup, Startup Grind NYC, 1 Million Cups Newark, NYC founder pitch nights on Luma, VC open office hours (Afore, Precursor, Hustle Fund)'],
]

const CORE_OUT = {
  type: 'object',
  properties: {
    path: { type: 'string' }, action: { type: 'string', enum: ['created', 'updated', 'unchanged'] },
    one_line: { type: 'string' }, stage: { type: 'string' }, founder: { type: 'string' }, entity: { type: 'string' },
    revenue: { type: 'string', description: 'signed / invoiced / collected, each dated and sourced, or "none on record"' },
    deck_path: { type: 'string' },
    numbers: { type: 'array', items: { type: 'string' }, description: 'every number in the core, each with its date window and source path' },
    banned: { type: 'array', items: { type: 'string' } }, constraints: { type: 'array', items: { type: 'string' } },
    changed_lines: { type: 'array', items: { type: 'string' } },
    filed: { type: 'array', items: { type: 'object', properties: { program: { type: 'string' }, status: { type: 'string', enum: ['submitted', 'drafted', 'declined', 'killed'] }, date: { type: 'string' }, source: { type: 'string' } }, required: ['program', 'status', 'source'] } },
    board: { type: 'object', properties: { path: { type: 'string' }, date: { type: 'string' } } },
    board_programs: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, url: { type: 'string' }, decision: { type: 'string' }, by_date: { type: 'string' }, missing: { type: 'string' } }, required: ['name'] } },
  },
  required: ['path', 'action', 'one_line', 'stage', 'founder', 'entity', 'revenue', 'numbers', 'banned', 'constraints', 'changed_lines', 'filed', 'board_programs'],
}
const VERDICTS = {
  type: 'object',
  properties: { refuted: { type: 'array', items: { type: 'object', properties: { line: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } }, required: ['line', 'why', 'fix'] } } },
  required: ['refuted'],
}
const PROGS = {
  type: 'object',
  properties: {
    programs: { type: 'array', items: { type: 'object', properties: {
      name: { type: 'string' }, org: { type: 'string' },
      type: { type: 'string', enum: ['accelerator', 'pitch_comp', 'incubator', 'fellowship', 'grant', 'loan', 'credits', 'partner', 'demo_event', 'other'] },
      url: { type: 'string' }, first_party: { type: 'boolean' }, deadline: { type: 'string', description: 'YYYY-MM-DD, rolling, or unknown' },
      eligibility_text: { type: 'string' }, terms: { type: 'string' }, format: { type: 'string' },
    }, required: ['name', 'type', 'url', 'deadline'] } },
    checked_none: { type: 'array', items: { type: 'string' } },
  },
  required: ['programs', 'checked_none'],
}
const ROWS = {
  type: 'object',
  properties: {
    rows: { type: 'array', items: { type: 'object', properties: {
      name: { type: 'string' }, url: { type: 'string' }, form_url: { type: 'string' }, type: { type: 'string' },
      status: { type: 'string', enum: ['open', 'rolling', 'opens_later', 'closed', 'unverified'] },
      deadline: { type: 'string' }, terms: { type: 'string' }, cash: { type: 'boolean', description: 'false for credits, perks and partner programs' },
      student_ok: { type: 'string', enum: ['yes', 'no', 'unclear'] }, entity_required: { type: 'string', enum: ['yes', 'no', 'unclear'] },
      services_ok: { type: 'string', enum: ['yes', 'no', 'unclear'], description: 'does it accept a services / consultancy business' },
      semester_conflict: { type: 'boolean' }, format: { type: 'string' }, note: { type: 'string' },
    }, required: ['name', 'url', 'status', 'deadline', 'student_ok', 'entity_required', 'services_ok', 'semester_conflict'] } },
  },
  required: ['rows'],
}
const FIT = {
  type: 'object',
  properties: {
    picks: { type: 'array', items: { type: 'object', properties: {
      program: { type: 'string' }, decision: { type: 'string', enum: ['apply_now', 'apply_later', 'skip'] },
      by_date: { type: 'string' }, why: { type: 'string' }, missing: { type: 'array', items: { type: 'string' } },
      bear_case: { type: 'string' }, draftable: { type: 'boolean', description: 'false when an entity, a co-founder or a metric blocks the form itself' },
    }, required: ['program', 'decision', 'why', 'missing', 'bear_case', 'draftable'] } },
    blockers: { type: 'array', items: { type: 'string' } },
  },
  required: ['picks', 'blockers'],
}
const DRAFT = {
  type: 'object',
  properties: {
    program: { type: 'string' }, path: { type: 'string' }, questions_source: { type: 'string', enum: ['first_party', 'inferred'] },
    minutes_to_submit: { type: 'number' }, needs_from_kenneth: { type: 'array', items: { type: 'string' } }, decide: { type: 'array', items: { type: 'string' } },
  },
  required: ['program', 'path', 'questions_source', 'needs_from_kenneth', 'decide'],
}
const CHECK = {
  type: 'object',
  properties: {
    path: { type: 'string' }, claims_checked: { type: 'number' },
    refuted: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } }, required: ['claim', 'why', 'fix'] } },
    unverifiable: { type: 'array', items: { type: 'string' } }, slop: { type: 'number' },
    verdict: { type: 'string', enum: ['clean', 'fix', 'hold'] },
  },
  required: ['path', 'claims_checked', 'refuted', 'verdict'],
}

phase('Core')
const core = await agent(`Create ${CORE} if it does not exist, else refresh it. It becomes the ONLY fact source for every Auctus application, the way os/altego/vc-playbook/APPLICATION-CORE.md is for Alt. Ego (copy that file's rules and shape, not its facts).
Sources, disk only: the top of os/auctus/MEMORY.md; decisions/*auctus* and decisions/2026-11-18* (tiers, pricing, offers); os/auctus/ offer, portal and client files; every os/career/applications/*auctus* draft (YC W27 answers, speedrun / TigerLaunch).
Rules: every fact carries its date and source path; every number carries its window; revenue is split into signed / invoiced / collected and says "none on record" when the disk shows none; no hype words, no em dashes; one line, a 300-character version, problem, customer, offer and price tiers, traction, founder (solo, full-time student, stated plainly), why now, competitors. ${CLIENT_RULE}
On refresh: change only lines a newer source contradicts, and add one dated line per change under "Changes".
Also return: what Auctus applications are already submitted, drafted or declined (with source), and the newest os/career/*-startup-programs-board.md (path, date, its Auctus rows).`,
  { agentType: 'worker', model: 'sonnet', effort: 'medium', label: 'core', phase: 'Core', schema: CORE_OUT })
if (!core) throw new Error('core build failed; nothing else can be trusted, stop before spending')
if (core.action !== 'unchanged') {
  const v = await agent(`Try to refute the ${core.action === 'created' ? 'whole file' : 'changed lines'} of ${CORE} against the source paths each line cites. ${core.action === 'created' ? '' : 'Changed: ' + JSON.stringify(core.changed_lines)} REFUTED = the cited source does not say it, a number lacks a window, a revenue figure is not first-party on disk, or a client is named against this rule: ${CLIENT_RULE} Write nothing.`,
    { agentType: 'checker', model: 'opus', effort: 'high', label: 'core:check', phase: 'Core', schema: VERDICTS })
  if (v && v.refuted.length) {
    log(`core: ${v.refuted.length} line(s) refuted, fixing before any draft reads it`)
    await agent(`Fix these lines in place in ${CORE}; cut a line rather than invent support: ${JSON.stringify(v.refuted)}`,
      { agentType: 'worker', model: 'sonnet', effort: 'low', label: 'core:fix', phase: 'Core' })
  }
}
const FACTS = `Auctus: ${core.one_line} Stage: ${core.stage}. Revenue: ${core.revenue}. Founder: ${core.founder}. Entity: ${core.entity}. Constraints: ${core.constraints.join('; ') || 'none on disk'}. It is a services business: weigh every program's stance on services. Term runs late Jan-mid May and late Aug-mid Dec; summers free; parallel path is a Summer 2028 S&T SA.`
const FILED = core.filed.map(f => `${f.program} (${f.status}${f.date ? ' ' + f.date : ''})`).join('; ') || 'none'

const age = core.board && day(core.board.date) != null ? day(TODAY) - day(core.board.date) : null
const runSweep = SWEEP === 'full' || (SWEEP === 'auto' && (age == null || age > MAX_AGE))
log(`OUTCRY board ${core.board && core.board.path ? core.board.path + ', ' + age + ' days old' : 'not found'}: sweep ${runSweep ? 'ON' : 'skipped'}`)

let cands = core.board_programs.map(p => ({ name: p.name, url: p.url || '', type: 'other', deadline: p.by_date || 'unknown', note: `OUTCRY board: ${p.decision || ''} ${p.missing || ''}`.trim() }))
if (runSweep) {
  phase('Sweep')
  const finder = (lane, targets) => `Find funding programs Auctus can apply to now or before 2027-06-30.
Lane: ${lane}. Check: ${targets}.
${FACTS}
Already filed or drafted, report only if status or deadline changed: ${FILED}.
Method: the program's own site first (apply page, FAQ, terms); aggregators are leads only (first_party false). Eligibility verbatim, including any line on services or agency businesses. Deadline as YYYY-MM-DD, rolling or unknown. Terms = equity %, $, prize, fees, or in-kind. Skip closed programs. Return programs only, write nothing, terse fields. 6 real programs beat 15 thin ones.`
  const swept = await par(LANES.map(([lane, t]) => () =>
    agent(finder(lane, t), { agentType: 'scout', model: 'sonnet', effort: 'medium', label: `sweep:${lane.split(' ')[0]}`, phase: 'Sweep', schema: PROGS })))
  if (swept.some(x => !x)) log(`${swept.filter(x => !x).length} sweep lane(s) returned nothing`)
  cands = cands.concat(swept.filter(Boolean).flatMap(r => r.programs))
}

const seen = new Map()
let closed = 0
for (const p of cands) {
  if (/^\d{4}-\d{2}-\d{2}$/.test(p.deadline) && p.deadline < TODAY) { closed++; continue }
  const k = norm(p.name).split(' ').slice(0, 4).join(' ')
  const prev = seen.get(k)
  if (!prev || (!prev.first_party && p.first_party)) seen.set(k, { ...prev, ...p })
}
const progs = [...seen.values()]
log(`${progs.length} unique programs; ${closed} dropped as closed`)
if (!progs.length) return { board: null, core: CORE, note: 'no candidate programs: nothing to verify' }

phase('Verify')
const batches = []
for (let i = 0; i < progs.length; i += 6) batches.push(progs.slice(i, i + 6))
const verified = await par(batches.map((b, i) => () =>
  agent(`Verify these ${b.length} programs first-party for Auctus: status (open / rolling / opens_later / closed; unverified when you cannot confirm, never a guess), exact deadline, verbatim eligibility (undergrads? legal entity? revenue floor? services businesses accepted?), terms (equity %, $, prize, fees; cash false for credits, perks and partner programs), format and dates, and the application form URL. semester_conflict = in-person time away from South Orange NJ between late Jan-mid May or late Aug-mid Dec.
${FACTS}
Programs: ${JSON.stringify(b)}
Write nothing.`,
    { agentType: 'checker', model: 'opus', effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: ROWS })))
if (verified.some(v => !v)) log(`${verified.filter(v => !v).length} verify batch(es) failed; those programs are not judged`)
const rows = verified.filter(Boolean).flatMap(v => v.rows)
const live = rows.filter(r => r.status !== 'closed' && r.services_ok !== 'no')
const refused = rows.filter(r => r.services_ok === 'no').map(r => r.name)
if (refused.length) log(`${refused.length} program(s) refuse services businesses: ${refused.join(', ')}`)
if (!live.length) return { board: null, core: CORE, note: 'every candidate verified closed or refuses services', rows }

phase('Fit')
const fit = await agent(`Fit judge for Auctus. ${FACTS}
Numbers the core carries: ${core.numbers.join('; ') || 'none'}.
Filed already: ${FILED}. Never re-pick a submitted program.
Programs (verified first-party): ${JSON.stringify(live)}
For each: apply_now / apply_later (with by_date) / skip. Give why it fits at this real stage, what the application needs that does not exist yet (entity, a paid client, a metric, deck, demo, video), and a bear case: a services business pitched against product startups, equity or time cost, odds at this revenue, conflict with school or the S&T path. Rank cash programs above credits and partner programs at equal odds. draftable = false when a missing item blocks the form itself. Rank apply_now first by deadline. Opinions rest on the facts given; "unknown" beats invented traction. Write nothing.`,
  { model: 'opus', effort: 'high', label: 'fit', phase: 'Fit', schema: FIT })
const picks = (fit && fit.picks) || []
// Daily runs (wfloop; Kenneth 11-21 "I want these to run every day"): never redraft a program already filed.
// A draft older than redraft_after_days (default 21) is refreshed; submitted / declined / killed never are.
const REDRAFT = A.redraft_after_days == null ? 21 : A.redraft_after_days
const sameProg = (a, b) => { const x = norm(a), y = norm(b); return !!x && !!y && (x === y || x.startsWith(y) || y.startsWith(x) || x.split(' ').slice(0, 2).join(' ') === y.split(' ').slice(0, 2).join(' ')) }
const filedHit = p => (core.filed || []).find(f => sameProg(f.program, p.program) && (f.status !== 'drafted' || day(f.date) == null || day(TODAY) - day(f.date) < REDRAFT))
const ready = picks.filter(p => p.decision === 'apply_now' && p.draftable)
const fresh = ready.filter(p => !filedHit(p))
if (ready.length > fresh.length) log(`${ready.length - fresh.length} apply_now pick(s) already filed (drafted inside ${REDRAFT} days, submitted, declined or killed): kept on the board, no new draft`)
const toDraft = fresh.slice(0, MAX_DRAFTS)
const overflow = fresh.length - toDraft.length
if (overflow > 0) log(`${overflow} draftable apply_now pick(s) beyond max_drafts=${MAX_DRAFTS}: on the board, no draft this run`)

const rowOf = name => live.find(r => norm(r.name) === norm(name)) || live.find(r => norm(r.name).startsWith(norm(name).split(' ')[0])) || {}
const draftOne = p => {
  const r = rowOf(p.program)
  const path = `${DIR}/${slug(p.program)}.md`
  return agent(`Draft the complete application for ${p.program} (${r.form_url || r.url || 'find the apply page'}) for Auctus. Write it to ${path} (new file).
1. Read the real question list first-party (apply page, FAQ, published prompts). If the questions are not public, use the program's published prompts and mark the file "QUESTIONS INFERRED".
2. Answer every question from ${CORE} only. Shorter than the core is fine; more than the core is not; never a number the core lacks. ${CLIENT_RULE} Reuse the closest prior Auctus draft in os/career/applications/ where a question matches, re-adapted to the core's current facts.
3. Respect each character or word limit; show the count per answer.
4. File header: program, deadline (${r.deadline || p.by_date || 'unknown'}), link, terms, cash or in-kind, minutes to submit, attachments (deck: ${core.deck_path || 'none on disk: list it under Only Kenneth can supply'}), "Only Kenneth can supply" (video, login, references, entity), and every [DECIDE] call.
Fit notes to honour: ${p.why} Missing: ${p.missing.join('; ') || 'none'}.
${FILE_RULE}`,
    { agentType: 'worker', model: 'sonnet', effort: 'high', label: `draft:${slug(p.program)}`, phase: 'Draft', schema: DRAFT })
}
const checkOne = d => agent(`Try to refute ${d.path}. For every claim and number about Auctus or Kenneth, quote the line in ${CORE} that supports it: VERIFIED / REFUTED / UNVERIFIABLE. Also REFUTED: any number the core lacks; revenue stated past what the core shows; a named client against this rule: ${CLIENT_RULE} anything on this banned list: ${core.banned.join('; ') || 'see the core'}; an answer over its limit; "first-party questions" when the file says inferred. Run \`python bin/slop/score.py ${d.path} --json\` and report the score. verdict hold = a fix needs Kenneth. Write nothing.`,
  { agentType: 'checker', model: 'opus', effort: 'high', label: `check:${slug(d.program)}`, phase: 'Check', schema: CHECK })
const fixOne = (d, c) => agent(`Apply these fixes in place to ${d.path}, then stop. Cut a claim rather than invent support for it. Fixes: ${JSON.stringify(c.refuted)}. Write a line "Checked ${TODAY}: ${c.claims_checked} claims, ${c.refuted.length} fixed" at the end of the header.`,
  { agentType: 'worker', model: 'sonnet', effort: 'medium', label: `fix:${slug(d.program)}`, phase: 'Check' })

phase('Draft')
const drafts = await par(toDraft.map(p => async () => {
  const d = await draftOne(p)
  if (!d) return null
  const c = await checkOne(d)
  if (c && c.verdict === 'fix' && c.refuted.length) await fixOne(d, c)
  return { ...d, check: c }
}))
const done = drafts.filter(Boolean)

phase('Board')
await agent(`Write the Auctus funding board to ${BOARD} (new file). Open with three lines: apply_now count (cash vs in-kind), the nearest deadline, the one application to submit first.
Sections: (1) ready to submit: program, deadline, days left, cash or in-kind, draft path, check verdict, minutes to submit, what only Kenneth supplies; (2) apply_now not drafted (blocked or over the cap) with the blocker; (3) apply_later with by_date; (4) skipped, one line each, including programs that refuse services businesses: ${refused.join(', ') || 'none'}; (5) cross-cutting blockers (entity, first paid client).
Close with: drafted by TORQUE from ${CORE}; Kenneth submits every application himself; log a submission by adding "submitted: YYYY-MM-DD" to the draft header.
Rows: ${JSON.stringify(live)}
Fit: ${JSON.stringify(fit)}
Drafts: ${JSON.stringify(done.map(d => ({ program: d.program, path: d.path, q: d.questions_source, min: d.minutes_to_submit, needs: d.needs_from_kenneth, decide: d.decide, verdict: d.check && d.check.verdict, slop: d.check && d.check.slop })))}
Terse tables, no narration.`,
  { agentType: 'worker', model: 'sonnet', effort: 'low', label: 'board', phase: 'Board' })

return {
  board: BOARD,
  core: CORE,
  core_action: core.action,
  swept: runSweep,
  counts: { programs: progs.length, live: live.length, apply_now: picks.filter(p => p.decision === 'apply_now').length, drafted: done.length },
  ready: done.map(d => ({ program: d.program, path: d.path, verdict: d.check ? d.check.verdict : 'unchecked' })),
  blockers: (fit && fit.blockers) || [],
}

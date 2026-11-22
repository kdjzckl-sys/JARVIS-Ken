export const meta = {
  name: 'torque-sales-school',
  description: 'Auctus sales school: one researched card per sales skill (sources read with WebFetch or the polite headless-browser reader), written for the Auctus motion, every claim refuted against its source and graded; a fix pass with an immediate re-check; failed cards rebuild next run, passed cards refresh after 30 days; then the compiled sales playbook and a maverick drill. Drafts only, nothing sends',
  whenToUse: 'wfloop daily, or the TORQUE seat (Kenneth 2026-11-21: "I want the agents to learn sales ... in 24 hrs so we can close deals and get cash flow in")',
  phases: [
    { title: 'Plan', detail: 'read CURRICULUM.json + INDEX.json: what is missing, failed, fixed-unchecked or stale' },
    { title: 'Learn', detail: 'one researcher per topic (sonnet): 5+ sources read, 2+ with data, card written to RUBRIC.md' },
    { title: 'Check', detail: 'refute every claim against its source and grade the rubric (opus); one fix pass, re-checked at once' },
    { title: 'Compile', detail: 'PLAYBOOK.md in call order + the maverick drill, from passed cards only' },
    { title: 'Index', detail: 'INDEX.json + the run report' },
  ],
}

// args: { today: 'YYYY-MM-DD', max_topics?: 19, refresh_days?: 30, max_parallel?: 3 }
// Kenneth 2026-11-21: "this is for cold emails and their system so we don't sound salesy and are able to close
// deals". Priority 1 = cold email and the email system, 2 = closing, 3 = phone prospecting (built on the next run).
// Token plan: researchers and writers on sonnet, the checker on opus/high (routing law: verify = opus), clerks on haiku.
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const MAX_TOPICS = A.max_topics == null ? 19 : A.max_topics
const REFRESH = A.refresh_days == null ? 30 : A.refresh_days
const MAXP = A.max_parallel || 3
const DIR = 'os/auctus/sales-school'
const CURR = `${DIR}/CURRICULUM.json`
const OFFER = `${DIR}/OFFER.md`
const RUBRIC = `${DIR}/RUBRIC.md`
const INDEX = `${DIR}/INDEX.json`
const PLAYBOOK = `${DIR}/PLAYBOOK.md`
const REPORT = `${DIR}/runs/${TODAY}.md`
const DRILL = 'areas/sales-trainer/library/drills/sales-school.json'
const EMAIL_SYSTEM = `${DIR}/EMAIL-SYSTEM.md`
const SEQ_LIVE = 'os/auctus/outreach/sequence.json'
const SEQ_PROPOSED = 'os/auctus/outreach/sequence.proposed.json'
const FETCH = `py -3 -I ${DIR}/fetch.py`
const HOLD_AFTER = 3
// cards that carry example emails: each also writes cards/<id>.emails.json and must pass the outbound voice gate
const EMAIL_TOPICS = ['cold-email-first-touch', 'not-salesy-voice', 'subject-lines', 'personal-signal', 'email-follow-up',
  'reply-handling', 'email-us', 'trust-without-proof', 'book-the-meeting', 'close-diagnostic', 'referrals', 'objections']
const SEQ_TOPICS = ['email-follow-up', 'not-salesy-voice', 'cold-email-first-touch', 'reply-handling', 'personal-signal']
const emailsOf = id => `${DIR}/cards/${id}.emails.json`

async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const day = s => { const m = String(s || '').match(/(\d{4})-(\d{2})-(\d{2})/); return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / 864e5 : null }
const cardOf = id => `${DIR}/cards/${id}.md`

const READ_RULE = `How to read a page: WebFetch first. If WebFetch fails or the page renders its text with JavaScript, run \`${FETCH} "<url>"\` (a polite reader: honest user agent, obeys robots.txt, headless Chromium only for JavaScript pages). If either says the site refuses automated reading (401/403/429, a bot or login wall, robots.txt), that source is unreadable: pick another one, never try to get around the block. Never open linkedin.com.`
const TRUTH_RULE = `Cite only what you read on the page yourself: never a search snippet, never memory. A quote is verbatim; a number carries the source's own sample and date. Anything about Auctus must be supported by ${OFFER}; its hard lines bind every talk track. Drills are cohort-level: no real person, firm, number or place.`

const PLAN = {
  type: 'object',
  properties: {
    topics: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' }, priority: { type: 'number' },
      status: { type: 'string', enum: ['missing', 'passed', 'fixed', 'retry', 'held'] },
      date: { type: 'string', description: 'YYYY-MM-DD of the last status change, or empty' },
      fails: { type: 'number' }, score: { type: 'number' }, note: { type: 'string' },
    }, required: ['id', 'priority', 'status', 'fails'] } },
  },
  required: ['topics'],
}
const LEARN = {
  type: 'object',
  properties: {
    path: { type: 'string' },
    sources: { type: 'array', items: { type: 'object', properties: {
      url: { type: 'string' }, kind: { type: 'string', enum: ['data', 'practitioner', 'book', 'regulator', 'other'] },
      read_via: { type: 'string', enum: ['webfetch', 'fetch_http', 'fetch_browser'] }, finding: { type: 'string' },
    }, required: ['url', 'kind', 'read_via'] } },
    unreadable: { type: 'array', items: { type: 'string' } },
    talk_tracks: { type: 'number' }, drills: { type: 'number' }, slop: { type: 'number' },
  },
  required: ['path', 'sources', 'unreadable', 'talk_tracks', 'drills'],
}
const CHECK = {
  type: 'object',
  properties: {
    path: { type: 'string' }, claims_checked: { type: 'number' },
    refuted: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, why: { type: 'string' }, fix: { type: 'string' } }, required: ['claim', 'why', 'fix'] } },
    unverifiable: { type: 'array', items: { type: 'string' } },
    scores: { type: 'object', properties: {
      evidence: { type: 'number' }, auctus_fit: { type: 'number' }, talk_tracks: { type: 'number' },
      honesty: { type: 'number' }, drills: { type: 'number' }, clarity: { type: 'number' },
    }, required: ['evidence', 'auctus_fit', 'talk_tracks', 'honesty', 'drills', 'clarity'] },
    verdict: { type: 'string', enum: ['pass', 'fix', 'fail'] },
    note: { type: 'string', description: 'one line: what a rebuild must change (fail) or what the fix covers' },
  },
  required: ['path', 'claims_checked', 'refuted', 'scores', 'verdict', 'note'],
}

// ---------------------------------------------------------------- plan
phase('Plan')
const plan = await agent(`Read ${CURR} and ${INDEX} (INDEX may not exist yet: then every topic is "missing"). Return one row per curriculum topic, in curriculum order: id and priority from ${CURR}; status, date, fails, score and note from ${INDEX}.topics[id] when present, else status "missing", fails 0. Copy values exactly; write nothing.`,
  { agentType: 'worker', model: 'haiku', effort: 'low', label: 'plan', phase: 'Plan', schema: PLAN })
if (!plan || !plan.topics || !plan.topics.length) throw new Error('could not read the curriculum: stop before any spend')

const prior = {}
for (const t of plan.topics) prior[t.id] = t
const age = t => (day(t.date) == null ? null : day(TODAY) - day(t.date))
const held = plan.topics.filter(t => t.status === 'held' || (t.fails || 0) >= HOLD_AFTER)
const recheck = plan.topics.filter(t => t.status === 'fixed' && (t.fails || 0) < HOLD_AFTER)
const stale = t => t.status === 'passed' && age(t) != null && age(t) >= REFRESH
const toBuild = plan.topics
  .filter(t => (t.fails || 0) < HOLD_AFTER && (t.status === 'missing' || t.status === 'retry' || stale(t)))
  .sort((a, b) => (a.priority - b.priority) || ((a.status === 'missing' ? 0 : 1) - (b.status === 'missing' ? 0 : 1)))
const build = toBuild.slice(0, MAX_TOPICS)
log(`plan: build ${build.length} (${toBuild.length - build.length} over max_topics=${MAX_TOPICS}), re-check ${recheck.length}, held ${held.length}`)

// ---------------------------------------------------------------- learn + check + heal
const learnPrompt = t => {
  const p = prior[t.id] || {}
  const why = t.status === 'retry' ? `The last build failed its check: ${p.note || 'no note'}. Fix exactly that; keep what held.`
    : stale(t) ? `A card exists at ${cardOf(t.id)} from ${t.date}. Re-read its sources, replace anything stale, add newer evidence; keep what still holds.`
      : 'No card exists yet.'
  return `Build one card of the Auctus sales school. Topic id: ${t.id}.
Read first: the "${t.id}" entry in ${CURR} (title, the question the card must answer, the tape line that makes it matter, seed sources), then ${OFFER} (the only facts about Auctus, and the hard lines), then ${RUBRIC} (the card's shape and how it is graded). ${why}
Research: at least 5 sources you actually read, at least 2 of them data (a study, a dataset, a measured benchmark) and at least 2 from people who sell services or B2B to small and mid-sized businesses. Seeds are leads, not requirements; find the best evidence for THIS question. WebSearch to find them.
${READ_RULE}
${TRUTH_RULE}
Write the card to ${cardOf(t.id)} (overwrite) in RUBRIC.md's shape, dated ${TODAY}. Talk tracks are for Kenneth on the phone or by email: short, plain, conversational, ending on a next step. Then run \`py -3 -I bin/slop/score.py ${cardOf(t.id)} --json\` and rewrite any line that pushes the score over 0.3.${EMAIL_TOPICS.includes(t.id) ? `
This is an email topic: the goal is cold email that doesn't sound salesy and still moves a deal. Also write ${emailsOf(t.id)} as {"topic": "${t.id}", "messages": [{"to": "<when to use it>", "subject": "...", "body": "..."}]} holding every example email in the card (placeholders like {first_name} and {company} allowed, no real names). Run \`py -3 -I bin/outbound/human_voice.py ${emailsOf(t.id)}\` and rewrite until every message passes; the card's emails and the JSON must match. Cold emails carry no link, no price and no meeting ask in a first touch (OFFER.md and ${SEQ_LIVE} _rules).` : ''} Return the schema.`
}
const checkPrompt = path => `Grade ${path} against ${RUBRIC} and try to refute it. Read ${OFFER} first.${EMAIL_TOPICS.some(id => path === cardOf(id)) ? ` It is an email card: also run \`py -3 -I bin/outbound/human_voice.py ${path.replace(/\.md$/, '.emails.json')}\`; a missing file or any FAIL line is a refuted claim, and an email that reads as a pitch (a link, a price or a meeting ask in a first touch, flattery, "we help companies like yours") caps talk_tracks at 4.` : ''}
For every claim that cites a source, re-read that source (WebFetch, or \`${FETCH} "<url>"\` when WebFetch fails or the page needs JavaScript; a source that refuses automated reading counts as UNVERIFIABLE, never try to get around it) and mark it VERIFIED, REFUTED or UNVERIFIABLE. A number must match the source's own number, sample and date; a quote must be verbatim.
Also REFUTED: any statement about Auctus that ${OFFER} doesn't support; a talk track that misrepresents (a pretended prior contact or referral, implied clients or results, false urgency, invented scarcity); anything that crosses a hard line in ${OFFER}; a drill that names a real person, firm, number or place.
Score each rubric dimension 0-10. verdict: pass = nothing refuted, every dimension at least 6, mean at least 7. fix = refuted claims or weak dimensions a line-level rewrite can repair. fail = fewer than 5 readable sources, no data source, or wrong at the core. note = one line on what a rebuild must change (fail) or what the fixes cover. Write nothing.`
const fixPrompt = (path, c) => `Apply these fixes in place to ${path}, then stop. Cut a claim rather than invent support for it; a replacement source must be one you read yourself (${READ_RULE}). Fixes: ${JSON.stringify(c.refuted)}. Weak dimensions to lift: ${JSON.stringify(c.scores)}. Checker's note: ${c.note}. Re-run \`py -3 -I bin/slop/score.py ${path} --json\` and keep it at or under 0.3.`
const mean = s => { const v = Object.values(s || {}).map(Number).filter(x => !isNaN(x)); return v.length ? Math.round(10 * v.reduce((a, b) => a + b, 0) / v.length) / 10 : 0 }

async function checkHeal(id, path, label) {
  const c1 = await agent(checkPrompt(path), { agentType: 'checker', model: 'opus', effort: 'high', label: `check:${label}`, phase: 'Check', schema: CHECK })
  if (!c1) return { id, status: 'fixed', note: 'check returned nothing; re-check next run' }
  if (c1.verdict === 'pass') return { id, status: 'passed', score: mean(c1.scores), note: `${c1.claims_checked} claims checked` }
  if (c1.verdict === 'fail') return { id, status: 'retry', score: mean(c1.scores), note: c1.note, failed: true }
  await agent(fixPrompt(path, c1), { agentType: 'worker', model: 'sonnet', effort: 'medium', label: `fix:${label}`, phase: 'Check' })
  const c2 = await agent(checkPrompt(path), { agentType: 'checker', model: 'opus', effort: 'high', label: `recheck:${label}`, phase: 'Check', schema: CHECK })
  if (c2 && c2.verdict === 'pass') return { id, status: 'passed', score: mean(c2.scores), note: `passed after fixing ${c1.refuted.length} claim(s)` }
  if (c2 && c2.verdict === 'fail') return { id, status: 'retry', score: mean(c2.scores), note: c2.note, failed: true }
  return { id, status: 'fixed', score: mean((c2 || c1).scores), note: `${(c2 || c1).refuted.length} claim(s) still open after one fix; re-check next run` }
}

phase('Learn')
const built = await par(build.map(t => async () => {
  const L = await agent(learnPrompt(t), { agentType: 'worker', model: 'sonnet', effort: 'high', label: `learn:${t.id}`, phase: 'Learn', schema: LEARN })
  if (!L) return { id: t.id, status: 'retry', note: 'researcher returned nothing', failed: true }
  const data = (L.sources || []).filter(s => s.kind === 'data').length
  const r = await checkHeal(t.id, cardOf(t.id), t.id)
  return { ...r, sources: (L.sources || []).length, data, unreadable: (L.unreadable || []).length,
    browser: (L.sources || []).filter(s => s.read_via === 'fetch_browser').length }
}))
phase('Check')
const rechecked = await par(recheck.map(t => () => checkHeal(t.id, cardOf(t.id), `${t.id}:again`)))

// ---------------------------------------------------------------- state
const results = {}
for (const r of [...built, ...rechecked].filter(Boolean)) results[r.id] = r
for (const t of build.concat(recheck)) if (!results[t.id]) results[t.id] = { id: t.id, status: 'retry', note: 'agent error', failed: true }
const index = { updated: TODAY, hold_after_fails: HOLD_AFTER, refresh_days: REFRESH, topics: {} }
for (const t of plan.topics) {
  const r = results[t.id]
  if (!r) { index.topics[t.id] = { status: t.status, date: t.date || '', fails: t.fails || 0, score: t.score || 0, note: t.note || '', path: cardOf(t.id) }; continue }
  const fails = r.failed ? (t.fails || 0) + 1 : (r.status === 'passed' ? 0 : (t.fails || 0))
  const status = fails >= HOLD_AFTER ? 'held' : r.status
  index.topics[t.id] = { status, date: TODAY, fails, score: r.score || 0, note: status === 'held' ? `held after ${fails} failed builds: ${r.note || ''}` : (r.note || ''), path: cardOf(t.id) }
}
const passed = Object.entries(index.topics).filter(([, v]) => v.status === 'passed').map(([k]) => k)
const changed = Object.values(results).some(r => r.status === 'passed')

// ---------------------------------------------------------------- compile
if (changed && passed.length) {
  phase('Compile')
  await agent(`Compile the Auctus sales playbook from the passed sales-school cards ONLY: ${passed.map(cardOf).join(', ')}. Read each one, and ${OFFER}.
Write ${PLAYBOOK} (overwrite), dated ${TODAY}:
1. "On the call": the 10 lines to have in front of Kenneth while dialing, each taken from a passed card's talk tracks.
2. The motion in call order (dial, gatekeeper, voicemail, the first 30 seconds, "email us", objections, booking, show rate, the free call, qualification, price, closing the diagnostic, proposal to build, follow-up, referrals). Each step gives the rules, the talk track, the trap, the metric to log, and a link to its card. A step without a passed card says "not learned yet" and nothing else.
3. "What changed today": one line per card passed in this run: ${Object.values(results).filter(r => r.status === 'passed').map(r => r.id).join(', ')}.
No new claims: everything comes from the cards and OFFER.md. Plain voice, no em dashes. Run \`py -3 -I bin/slop/score.py ${PLAYBOOK} --json\` and keep it at or under 0.3.
Then write ${DRILL} (overwrite) for maverick, in the shape of areas/sales-trainer/library/drills/opener-round.json (read it first): id "sales-school", generated ${TODAY}, class "B-eligible" with its class_reason, a "why" taken from the cards' tape lines, and rounds built from the cards' drill variants, each with the prospect line and the scored behavior. Cohort-level only: no real person, firm, number or place.`,
    { agentType: 'worker', model: 'sonnet', effort: 'high', label: 'compile', phase: 'Compile' })
}

// the email system: rules from every passed email card, and a proposed follow-up sequence that must pass the same
// test as the live one. The live sequence.json is never written; Kenneth or the TORQUE seat promotes the proposal.
const emailPassed = passed.filter(id => EMAIL_TOPICS.includes(id))
const seqChanged = Object.values(results).some(r => r.status === 'passed' && SEQ_TOPICS.includes(r.id))
let seqProposed = false
if (changed && emailPassed.length) {
  phase('Compile')
  const em = await agent(`Compile the Auctus email system from the passed email cards ONLY: ${emailPassed.map(id => cardOf(id) + ' + ' + emailsOf(id)).join(', ')}. Read them, ${OFFER}, and the live sequence ${SEQ_LIVE} with its _rules.
1. Write ${EMAIL_SYSTEM} (overwrite), dated ${TODAY}: the rules every Auctus email follows, in this order: the first touch, subject lines, the personal line, voice (what reads as salesy and what doesn't, with the thresholds human_voice.py and the slop score should hold), the follow-up sequence (each of the 7 jobs, kept or changed, with the card's evidence), replies (one short answer per reply type), the "email us" email, the call-recap email after a free call, deliverability (what must be true before the KILLSWITCH comes down). Each rule links its card. Rules only from the cards; plain voice, no em dashes; slop at or under 0.3.
2. ${seqChanged ? `Write ${SEQ_PROPOSED} (new file, NEVER touch ${SEQ_LIVE}): a copy of ${SEQ_LIVE} with the same keys and schema, where the step layouts, parts and _rules change ONLY where a passed card's evidence says the live text reads as a pitch or won't earn a reply. Keep footer, ask_times, ask_skip_days, history_days and sectors as they are. Add "_proposed": {"date": "${TODAY}", "why": [one line per change, naming its card]}. Then run \`SEQUENCE=${SEQ_PROPOSED} py -3 -I os/auctus/outreach/test_followup.py\` and fix the proposal until it prints "followup tests: ok". If it can't pass, delete ${SEQ_PROPOSED} and say so.` : `Do not write a sequence proposal this run (no sequence card changed).`}
Return what you wrote.`,
    { agentType: 'worker', model: 'sonnet', effort: 'high', label: 'compile:email', phase: 'Compile',
      schema: { type: 'object', properties: { email_system: { type: 'string' }, sequence_proposed: { type: 'boolean' },
        test: { type: 'string', description: 'the last line test_followup.py printed, or "not run"' }, changes: { type: 'array', items: { type: 'string' } } },
      required: ['email_system', 'sequence_proposed', 'test'] } })
  seqProposed = !!(em && em.sequence_proposed && /followup tests: ok/.test(em.test || ''))
  if (em && em.sequence_proposed && !seqProposed) log(`sequence proposal did not pass test_followup.py: ${em.test}`)
}

// ---------------------------------------------------------------- index + report
phase('Index')
const rows = plan.topics.map(t => { const v = index.topics[t.id]; const r = results[t.id] || {}
  return `| ${t.id} | ${t.priority} | ${v.status} | ${v.score || ''} | ${r.sources == null ? '' : r.sources + ' (' + r.data + ' data, ' + r.browser + ' via browser)'} | ${String(v.note || '').replace(/\|/g, '/').slice(0, 140)} |` })
const report = [`# Sales school run, ${TODAY}`, '',
  `Built ${build.length}, re-checked ${recheck.length}. Passed now: ${passed.length} of ${plan.topics.length}. Held for Kenneth: ${Object.values(index.topics).filter(v => v.status === 'held').length}.`,
  `Playbook: ${changed && passed.length ? PLAYBOOK + ' (recompiled)' : 'unchanged'}. Drill: ${changed && passed.length ? DRILL : 'unchanged'}.`,
  `Email system: ${changed && emailPassed.length ? EMAIL_SYSTEM + ' (recompiled from ' + emailPassed.length + ' email card(s))' : 'unchanged'}. Sequence proposal: ${seqProposed ? SEQ_PROPOSED + ' passed test_followup.py; review it and promote it over ' + SEQ_LIVE + ' only by hand' : 'none this run'}.`, '',
  '| Topic | Priority | Status | Score | Sources read | Note |', '|---|---|---|---|---|---|', ...rows, '',
  'Self-healing: retry = rebuilt next run with the checker\'s note; fixed = re-checked next run; passed = refreshed after ' + REFRESH + ' days; held = ' + HOLD_AFTER + ' failed builds, needs Kenneth. Drafts only: nothing here sends.'].join('\n')
await agent(`Write two files exactly as given, byte for byte, creating folders as needed, then stop.
FILE 1: ${INDEX}
${JSON.stringify(index, null, 2)}
FILE 2: ${REPORT}
${report}`,
  { agentType: 'worker', model: 'haiku', effort: 'low', label: 'index', phase: 'Index' })

return {
  report: REPORT, playbook: changed && passed.length ? PLAYBOOK : null,
  email_system: changed && emailPassed.length ? EMAIL_SYSTEM : null, sequence_proposed: seqProposed ? SEQ_PROPOSED : null,
  counts: { topics: plan.topics.length, built: build.length, rechecked: recheck.length, passed: passed.length,
    held: Object.values(index.topics).filter(v => v.status === 'held').length },
  summary: `Sales school ${TODAY}: ${passed.length} of ${plan.topics.length} cards passed; built ${build.length}, re-checked ${recheck.length}`,
}

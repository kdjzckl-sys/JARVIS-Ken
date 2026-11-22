export const meta = {
  name: 'outcry-st-open-programs',
  description: 'Sweep S&T/Markets programs Kenneth can still apply to (insights, Summer 2027, Summer 2028 SA, desk competitions), verify first-party, gate, board, packet the closest',
  whenToUse: 'OUTCRY seat, weekly or on demand: what S&T programs are still open to a class-of-2029 student',
  phases: [
    { title: 'Sweep', detail: '7 lane finders (sonnet)' },
    { title: 'Critic', detail: 'names firms the sweep missed (opus)' },
    { title: 'Gap sweep', detail: 'finders on the critic gaps' },
    { title: 'Verify', detail: 'first-party + gates, writes role files' },
    { title: 'Board', detail: 'ranked apply board' },
    { title: 'Packets', detail: 'build + adversarial claims review' },
  ],
}

// args: { today: 'YYYY-MM-DD', horizon: 'YYYY-MM-DD' (packet window end), max_packets?: 4, max_parallel?: 3 }
const A = args || {}
const MAXP = A.max_parallel || 3 // hunter agents are heavy and the box runs near its memory floor
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const TODAY = A.today
const HORIZON = A.horizon
const MAX_PACKETS = A.max_packets == null ? 4 : A.max_packets
if (!TODAY || !HORIZON) throw new Error('pass args.today and args.horizon as YYYY-MM-DD')
const BOARD = `os/career/${TODAY}-open-programs-board.md`
const H = { agentType: 'hunter' }

const RULES = `Binding rules: insight programs S&T/Markets only (bank-wide only via its Markets track; IB/M&A-only = kill). Internships and SA roles paid >= $20/hr; insights exempt. NYC metro (incl. Jersey City/Hoboken) or remote; CT/Long Island = ask; S&T outside NY only with housing provided or a stipend. No M&A/IB-coverage seats. Apply regardless of class year: record eligible: no with the verbatim grad/class text, never alter a grad date. Kenneth = Seton Hall BS Math Finance, class of 2029 (sophomore), resume GPA "Expected 3.8". Never submit, never create an account, never automate a portal.`

const LANES = [
  ['Bulge-bracket Markets', 'JPMorgan (Markets and JPMorgan Asset Management), Goldman Sachs, Morgan Stanley, Bank of America, Citi, Wells Fargo, Barclays, Deutsche Bank, UBS, HSBC'],
  ['International and mid-market dealers', 'RBC, TD Securities, BMO, Scotiabank, CIBC, Mizuho, MUFG, SMBC Nikko, Nomura, BNP Paribas, Societe Generale, Natixis, Santander CIB (Markets desk only), Macquarie, Jefferies, Stifel, Piper Sandler, Raymond James, Cantor Fitzgerald, BTIG, StoneX, Truist, KeyBanc, Citizens, Evercore ISI'],
  ['Asset management and buy-side markets', 'JPMorgan AM, BlackRock, Fidelity, Vanguard, PGIM, State Street/SSGA, Neuberger Berman, AllianceBernstein, Nuveen/TIAA, T. Rowe Price, Invesco, MetLife IM, MacKay Shields, Goldman Sachs AM, Morgan Stanley IM, AQR, Two Sigma, Citadel, D. E. Shaw, Millennium, Balyasny, Bridgewater'],
  ['Prop trading and market makers', 'Citadel Securities, Jane Street, Susquehanna (SIG), Hudson River Trading, Optiver, IMC, DRW, Virtu, Flow Traders, Akuna, Jump, Tower Research, Five Rings, Old Mission, Wolverine, PEAK6, XTX, Squarepoint, Maven: discovery/insight days, sophomore programs, 2027 trader internships'],
  ['Pipeline and access organizations', 'SEO Career, MLT Career Prep, Toigo, Forte, ALPFA, Prospanica, NAAAP, Out for Undergrad, Girls Who Invest, Bloomberg, and bank community/diversity Markets tracks (JPM, GS Possibilities Summits, MS, Citi Early ID, BofA). Quote each eligibility line verbatim; never infer Kenneth\'s identity, he decides fit'],
  ['Competitions and recruiter-facing events', 'trading competitions (RITC, CME Group University Trading Challenge, prop-firm student events, school trading comps open to outside students), stock-pitch and markets case competitions, bank Markets Days and NYC campus events, exchange programs (NYSE, Nasdaq, Cboe, ICE)'],
  ['Small firms and AI trading, Summer 2027', 'paid Summer 2027 trading internships at firms of 500 or fewer and at AI/systematic trading startups, NYC metro or remote. Start from os/career/small-firm-2027/firms-ranked.json (skip firms marked killed), then new firms'],
]

const CAND = {
  type: 'object',
  properties: {
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          employer: { type: 'string' }, program: { type: 'string' },
          kind: { type: 'string', enum: ['insight', 'internship_2027', 'sa_2028', 'competition', 'event', 'fellowship', 'other'] },
          url: { type: 'string' }, first_party: { type: 'boolean' },
          opens: { type: 'string' },
          deadline: { type: 'string', description: 'YYYY-MM-DD, rolling, or unknown' },
          class_text: { type: 'string', description: 'verbatim eligibility / grad window' },
          location: { type: 'string' }, pay: { type: 'string' },
          existing_slug: { type: 'string' }, note: { type: 'string' },
        },
        required: ['employer', 'program', 'kind', 'url', 'deadline'],
      },
    },
    checked_no_open: { type: 'array', items: { type: 'string' } },
  },
  required: ['candidates', 'checked_no_open'],
}
const GAPS = {
  type: 'object',
  properties: { gaps: { type: 'array', items: { type: 'object', properties: { lane: { type: 'string' }, firms: { type: 'string' }, reason: { type: 'string' } }, required: ['lane', 'firms', 'reason'] } } },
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
          slug: { type: 'string' }, employer: { type: 'string' }, program: { type: 'string' }, url: { type: 'string' },
          status: { type: 'string', enum: ['open', 'opens_later', 'closed', 'unverified'] },
          deadline: { type: 'string' }, eligible: { type: 'string', enum: ['yes', 'no', 'unclear'] },
          class_text: { type: 'string' },
          gate: { type: 'string', enum: ['pass', 'kill', 'ask'] }, gate_reason: { type: 'string' },
          has_packet: { type: 'boolean' }, file_action: { type: 'string', enum: ['created', 'updated', 'none'] },
        },
        required: ['slug', 'employer', 'program', 'status', 'deadline', 'eligible', 'gate', 'has_packet', 'file_action'],
      },
    },
  },
  required: ['rows'],
}
const PACKET = {
  type: 'object',
  properties: { slug: { type: 'string' }, packet_path: { type: 'string' }, resume_pdf: { type: 'string' }, claims: { type: 'array', items: { type: 'string' } } },
  required: ['slug', 'packet_path', 'resume_pdf', 'claims'],
}
const REVIEW = {
  type: 'object',
  properties: { slug: { type: 'string' }, claims_checked: { type: 'number' }, fixed: { type: 'array', items: { type: 'string' } }, verdict: { type: 'string', enum: ['clean', 'fixed', 'hold'] } },
  required: ['slug', 'claims_checked', 'fixed', 'verdict'],
}

const finder = (lane, firms) => `Find every program in this lane that Kenneth can still apply to as of ${TODAY}, or that opens before 2027-03-31: S&T/Markets insight and early-ID programs, Summer 2027 sophomore internships, Summer 2028 SA reqs, markets competitions/events with a recruiting link.
Lane: ${lane}. Check: ${firms}.
Method: the firm's own careers site/ATS first (Workday CXS, tal.net, Oracle, Greenhouse/Lever JSON, JSON-LD JobPosting). Aggregators and LinkedIn posts are leads only: first_party false. Check tracking with \`ls areas/career/roles | grep -i <firm>\` and set existing_slug; still report a tracked item if its status or deadline changed.
${RULES}
Return candidates only, write nothing. Skip anything already closed. Put firms checked with nothing open in checked_no_open. Terse fields.`

phase('Sweep')
const swept = await par(LANES.map(([lane, firms]) => () =>
  agent(finder(lane, firms), { ...H, model: 'sonnet', effort: 'medium', label: `sweep:${lane}`, phase: 'Sweep', schema: CAND })))
let results = swept.filter(Boolean)
if (results.length < LANES.length) log(`${LANES.length - results.length} sweep lane(s) returned nothing (agent died or was skipped)`)

const covered = [...new Set(results.flatMap(r => [...r.candidates.map(c => c.employer), ...r.checked_no_open]))]
phase('Critic')
const crit = await agent(`A sweep for S&T/Markets programs open to a class-of-2029 student (as of ${TODAY}) checked these employers: ${covered.join('; ')}.
Name up to 4 gap groups: firms or program types with a real chance of an open or soon-opening program that nobody checked (a bank community Markets track, an exchange, a regional dealer, a pipeline org). Each needs a reason. Return an empty list if coverage is complete. Do not search; reason from what you know and what is on disk in areas/career/roles.`,
  { ...H, model: 'opus', effort: 'medium', label: 'critic', phase: 'Critic', schema: GAPS })
const gaps = ((crit && crit.gaps) || []).slice(0, 4)
if (gaps.length) {
  phase('Gap sweep')
  const g = await par(gaps.map(x => () =>
    agent(finder(`Gap: ${x.lane} (${x.reason})`, x.firms), { ...H, model: 'sonnet', effort: 'medium', label: `gap:${x.lane}`, phase: 'Gap sweep', schema: CAND })))
  results = results.concat(g.filter(Boolean))
}

// dedupe across all lanes (barrier is deliberate: verify is the expensive step)
const STOP = new Set(['the', 'and', 'of', 'for', 'program', 'programme', 'summer', 'internship', 'intern', 'analyst', '2026', '2027', '2028', 'us', 'na', 'new', 'york'])
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const key = c => norm(c.employer).split(' ')[0] + '|' + norm(c.program).split(' ').filter(w => !STOP.has(w)).slice(0, 3).join(' ')
const seen = new Map()
let closed = 0
for (const c of results.flatMap(r => r.candidates)) {
  if (/^\d{4}-\d{2}-\d{2}$/.test(c.deadline) && c.deadline < TODAY) { closed++; continue }
  const k = key(c)
  const prev = seen.get(k)
  if (!prev || (!prev.first_party && c.first_party)) seen.set(k, c)
}
const cands = [...seen.values()].sort((a, b) => norm(a.employer) < norm(b.employer) ? -1 : 1)
log(`${cands.length} unique candidates; ${closed} dropped as already closed`)

// Kenneth 2026-11-21 ("yes" to re-verifying only what is stale): a candidate whose role file was verified within
// recent_days and that does not close within 14 days is CARRIED from its role file, not re-verified on Opus.
// wfloop computes args.recent from role-file frontmatter (last_verified, closes, apply_url, source_urls).
const nurl = u => String(u || '').toLowerCase().replace(/^https?:\/\/(www\.)?/, '').replace(/[?#].*$/, '').replace(/\/+$/, '')
const RECENT = A.recent || []
const recentByUrl = new Map(RECENT.flatMap(r => (r.urls || []).map(u => [nurl(u), r])))
const recentByKey = new Map(RECENT.map(r => [key({ employer: r.employer, program: r.program, role: r.program }), r]))
const carried = []
const toVerify = cands.filter(c => { const r = recentByUrl.get(nurl(c.url)) || recentByKey.get(key(c)); if (r && !carried.includes(r)) carried.push(r); return !r })
if (carried.length) log(`${carried.length} candidate(s) verified within ${A.recent_days || 3} days and not closing within 14: carried from their role files, not re-verified`)

const batches = []
for (let i = 0; i < toVerify.length; i += 5) batches.push(toVerify.slice(i, i + 5))

phase('Verify')
const verified = await par(batches.map((b, i) => () =>
  agent(`Verify these ${b.length} candidate programs first-party, then file them.
For each: open the first-party page or ATS; confirm open (or the stated open date), deadline, verbatim eligibility text, location, pay. Set gate pass, kill or ask (ask = Kenneth's call) with a reason.
Then write or update its role file per areas/career/ROLE-SPEC.md. Match an existing slug first (\`ls areas/career/roles | grep -i <employer>\`) and update it with a dated log line instead of duplicating. Set last_verified: ${TODAY} in its frontmatter. A killed item gets a file only if one already exists.
Do NOT edit apply-queue.md, any apply board or any shared index: C: is near full and a rewrite of a big file can truncate it.
${RULES}
Candidates: ${JSON.stringify(b)}`,
    { ...H, model: 'opus', effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: ROWS }))) // routing law: verify on opus
const rows = verified.filter(Boolean).flatMap(v => v.rows)
if (verified.some(v => !v)) log(`${verified.filter(v => !v).length} verify batch(es) failed; their candidates are not on the board`)

// verifiers word open-ended deadlines freely ("none stated", "rolling (no close)"); 11-08 run built 0 packets because only the exact string 'rolling' counted
const dkey = r => { const d = String(r.deadline || ''); const m = d.match(/\d{4}-\d{2}-\d{2}/); return m ? m[0] : (/rolling|none|no close|not stated|unknown|tbd|open until/i.test(d) ? HORIZON : '9999') }
const targets = rows
  .filter(r => r.status === 'open' && r.gate === 'pass' && r.eligible === 'yes' && !r.has_packet && dkey(r) <= HORIZON)
  .sort((a, b) => dkey(a) < dkey(b) ? -1 : 1)
const packetSet = targets.slice(0, MAX_PACKETS)
if (targets.length > MAX_PACKETS) log(`${targets.length - MAX_PACKETS} packet-ready item(s) beyond the cap of ${MAX_PACKETS}: listed on the board, no packet this run`)

phase('Board')
const board = await agent(`Write the apply board to ${BOARD} (new file; do not touch older boards or apply-queue.md).
Order: (1) closes within 14 days of ${TODAY}, (2) open later, (3) opens later (watch, with expected window), (4) ask (Kenneth's call, one line each), (5) killed/ineligible (one line each, verbatim class text for eligible: no).
Per row: days left, program, kind, eligible, gate, packet status, next action, role-file link. Mark these as "packet: building this run": ${packetSet.map(t => t.slug).join(', ') || 'none'}.
Open with three lines: open count, closing within 14 days, the single next submission. Terse table, no narration.
Carried rows (verified within ${A.recent_days || 3} days and not closing within 14, so not re-checked today): read each role file in areas/career/roles/ for status, deadline, eligibility, gate and packet, place it in its section, and mark it "carried, verified <its last_verified>": ${carried.map(r => r.slug).join(', ') || 'none'}
Rows: ${JSON.stringify(rows)}`,
  { ...H, model: 'sonnet', effort: 'medium', label: 'board', phase: 'Board' })

phase('Packets')
const packets = await par(packetSet.map(t => async () => { const p = await agent(`Build a complete, ready-to-submit packet for role file areas/career/roles/${t.slug}.md per areas/career/ROLE-SPEC.md: resume variant, tailored bullets, short-answer bank, cover letter if the program asks.
Every claim about Kenneth must appear in the TEXT of the resume PDF you attach (read it with pypdf; variants drop entries). Never round a number or scope past it. Kenneth submits; you never touch the portal.`,
    { ...H, model: 'sonnet', effort: 'high', label: `packet:${t.slug}`, phase: 'Packets', schema: PACKET })
  return p && agent(`Adversarial claims review of the packet at ${p.packet_path} (role ${t.slug}). Extract every claim about Kenneth, trace each to the text of ${p.resume_pdf} (pypdf). Any claim not literally supported: fix it in place (cut it or restate it in the PDF's words) and list it. Packets have rounded claims past the resume on six sweeps running; assume this one does until shown otherwise. Verdict hold if a fix needs Kenneth's input.`,
    { ...H, model: 'opus', effort: 'high', label: `review:${t.slug}`, phase: 'Packets', schema: REVIEW }) }))

return {
  board: BOARD,
  board_note: typeof board === 'string' ? board.slice(0, 600) : null,
  counts: { candidates: cands.length, carried: carried.length, rows: rows.length, open: rows.filter(r => r.status === 'open').length, pass: rows.filter(r => r.gate === 'pass').length },
  next_deadlines: rows.filter(r => r.status === 'open' && r.gate !== 'kill').sort((a, b) => dkey(a) < dkey(b) ? -1 : 1).slice(0, 10),
  packets: packets.filter(Boolean),
  gaps,
}

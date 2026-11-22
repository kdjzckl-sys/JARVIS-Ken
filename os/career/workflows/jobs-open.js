export const meta = {
  name: 'outcry-jobs-open',
  description: 'Sweep paid internships and part-time/full-time roles Kenneth can apply to now across hunter role families (beyond S&T), verify first-party, gate, board, packet the best by remote-first split plus owed packets',
  whenToUse: 'OUTCRY seat when Kenneth wants job and internship applications (Kenneth 11-10: "applications" = internships, full-time jobs etc). S&T insights and SA programs stay in st-open-programs.js',
  phases: [
    { title: 'Taste', detail: 'what Kenneth actually applied to, from disk (sonnet, low)' },
    { title: 'Sweep', detail: '8 lane finders (sonnet)' },
    { title: 'Critic', detail: 'names role families or firms the sweep missed' },
    { title: 'Gap sweep' },
    { title: 'Verify', detail: 'first-party + gates, writes role files' },
    { title: 'Board' },
    { title: 'Packets', detail: 'build + adversarial claims review' },
  ],
}

// args: { today, horizon (packet window end), max_packets?: 6, owed?: [role slugs], max_parallel?: 3 }
const A = args || {}
const TODAY = A.today
const HORIZON = A.horizon
const MAX_PACKETS = A.max_packets == null ? 6 : A.max_packets
const OWED = Array.isArray(A.owed) ? A.owed : []
if (!TODAY || !HORIZON) throw new Error('pass args.today and args.horizon as YYYY-MM-DD')
const BOARD = `os/career/${TODAY}-jobs-board.md`
const H = { agentType: 'hunter', model: 'opus' }
// the box runs near its memory floor: at most max_parallel agents at once; a failed thunk resolves to null like parallel()
const MAXP = A.max_parallel || 3
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}

const RULES = `Binding rules: PAID roles only (internships >= $20/hr; unknown pay = status unverified, never packeted). Work arrangement priority for packets: remote 50%, hybrid 25%, in-person 25%. Location: remote, or NYC metro incl. Jersey City/Hoboken/northern NJ; CT/Long Island = ask. Insight programs count only if S&T/Markets (those live in st-open-programs, skip them here). No IB/M&A-coverage analyst seats. Apply regardless of class year: record eligible: no with the verbatim grad/class text and keep it open with a packet; never alter a grad date. FULL-TIME roles count, with no limits (Kenneth 11-10: "I want full time jobs as well don't limit me"): include full-time roles he could be hired into, record the eligibility text verbatim, and never drop a role because he is a student (note schedule conflicts in the role file instead). Kenneth's own signal: read os/career/2026-11-10-linkedin-saved-p1.md (his newest LinkedIn saves) and areas/career/linkedin-saved-triage.md, favour role types like those, and skip anything he already applied to (areas/career/applied-214-forensics.md, the role files). Kenneth = Seton Hall BS Mathematical Finance, class of 2029 (sophomore), resume GPA "Expected 3.8"; claims about him come only from bin/resume/content.py and the resume PDFs. Never submit, never create an account, never automate a portal.`

const LANES = [
  ['AI and tech-forward internships', 'paid Summer 2027 and spring 2027 internships in AI operations, AI product, strategy/biz-ops, solutions/implementation, data analyst at AI startups and AI-forward companies (NYC or remote); start with companies building AI agents/automation for SMBs, fintech AI, and large AI labs\' university programs'],
  ['Finance beyond S&T', 'paid Summer 2027 sophomore and spring internships in asset/wealth management, equity research, credit, fintech, quant/data analyst, risk, treasury, Fed/regulators (FRBNY), exchanges and market-structure firms; skip roles that are pure S&T SA programs already in areas/career/roles'],
  ['PE, VC and growth investing', 'paid VC/PE analyst internships open to undergrads (school-year part-time or summer), venture fellowships that pay, growth-equity and search-fund analyst roles, family offices in NYC/NJ; no unpaid scout roles'],
  ['Sales, BizDev and Corp Dev', 'paid sales/SDR/BDR internships (SaaS, fintech, data vendors such as Bloomberg/FactSet/S&P/Moody\'s/ICE/LSEG/PitchBook), partnerships and corporate development internships, client-service roles at financial-data firms'],
  ['Founder-edge and startup roles', 'paid founder\'s associate, chief-of-staff intern, operations/growth intern roles at seed-to-Series-B startups (NYC or remote); startup internship programs and fellowships that place students in paid startup roles; roles where running two companies is an asset'],
  ['Part-time and remote roles open now', 'paid part-time or flexible remote roles Kenneth can hold during the semester: research analyst (remote), AI/automation contractor, financial modeling contractor, paid research assistantships at Seton Hall (Stillman, math, economics), campus jobs tied to finance or tech, paid ambassador programs at finance/tech firms'],
  ['Full-time roles, no limits', 'full-time analyst and associate roles open now in NYC metro or remote at any level he could be hired into: markets/S&T, asset management, research, fintech, exchanges and market infrastructure, AI implementation/operations, sales and account executive (including founding AE), business operations, corporate development; plus early-pipeline programs into 2029 full-time offers outside S&T. Do not filter on whether a sophomore could do it; record eligibility verbatim'],
  ['His LinkedIn saves and look-alikes', 'first verify each role in os/career/2026-11-10-linkedin-saved-p1.md on the employer\'s own site (still open? deadline? pay?), then find open look-alike roles: the same role types at peer employers (Japanese and European bank Markets desks in NYC, exchanges and market-infrastructure firms, systematic credit and multi-strategy funds, independent research shops, AI-native startups hiring founding sales and biz-ops)'],
]

const CAND = {
  type: 'object',
  properties: {
    candidates: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          employer: { type: 'string' }, role: { type: 'string' },
          family: { type: 'string', enum: ['ai', 'finance', 'pe_vc', 'sales_bizdev', 'founder_edge', 'part_time', 'full_time', 'other'] },
          url: { type: 'string' }, first_party: { type: 'boolean' },
          deadline: { type: 'string', description: 'YYYY-MM-DD, rolling, or unknown' },
          class_text: { type: 'string', description: 'verbatim eligibility / grad window' },
          arrangement: { type: 'string', enum: ['remote', 'hybrid', 'in_person', 'unknown'] },
          location: { type: 'string' }, pay: { type: 'string', description: 'as posted, else unknown' },
          existing_slug: { type: 'string' }, note: { type: 'string' },
        },
        required: ['employer', 'role', 'family', 'url', 'deadline', 'arrangement', 'pay'],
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
          slug: { type: 'string' }, employer: { type: 'string' }, role: { type: 'string' }, url: { type: 'string' },
          family: { type: 'string' }, arrangement: { type: 'string', enum: ['remote', 'hybrid', 'in_person', 'unknown'] },
          status: { type: 'string', enum: ['open', 'opens_later', 'closed', 'unverified'] },
          deadline: { type: 'string' }, pay: { type: 'string' }, paid: { type: 'string', enum: ['yes', 'no', 'unknown'] },
          eligible: { type: 'string', enum: ['yes', 'no', 'unclear'] }, class_text: { type: 'string' },
          gate: { type: 'string', enum: ['pass', 'kill', 'ask'] }, gate_reason: { type: 'string' },
          has_packet: { type: 'boolean' }, file_action: { type: 'string', enum: ['created', 'updated', 'none'] },
          taste: { type: 'number', description: '0-100 match to the revealed pattern in the prompt' },
        },
        required: ['slug', 'employer', 'role', 'arrangement', 'status', 'deadline', 'paid', 'eligible', 'gate', 'has_packet', 'file_action'],
      },
    },
  },
  required: ['rows'],
}
const PACKET = {
  type: 'object',
  properties: { slug: { type: 'string' }, packet_path: { type: 'string' }, resume_pdf: { type: 'string' }, claims: { type: 'array', items: { type: 'string' } }, needs_from_kenneth: { type: 'array', items: { type: 'string' } } },
  required: ['slug', 'packet_path', 'resume_pdf', 'claims'],
}
const REVIEW = {
  type: 'object',
  properties: { slug: { type: 'string' }, claims_checked: { type: 'number' }, fixed: { type: 'array', items: { type: 'string' } }, verdict: { type: 'string', enum: ['clean', 'fixed', 'hold'] } },
  required: ['slug', 'claims_checked', 'fixed', 'verdict'],
}

// 11-20 (Kenneth: "use your judgement based on the ones I have been applying to"): learn the revealed pattern
// from what he actually applied to, feed it to every finder, score each verified row against it, and rank packets by it.
// One sonnet read of files already on disk; the 50/25/25 split and every gate above still bind.
const TASTE_S = {
  type: 'object',
  properties: {
    sample: { type: 'string', description: 'what was read and how many applications it covers' },
    families: { type: 'array', items: { type: 'string' }, description: 'role families ranked by how often he applied, with counts' },
    employer_types: { type: 'array', items: { type: 'string' } }, title_patterns: { type: 'array', items: { type: 'string' } },
    arrangement_mix: { type: 'string' }, locations: { type: 'array', items: { type: 'string' } },
    avoids: { type: 'array', items: { type: 'string' }, description: 'what he saved or saw but did not apply to, or dropped' },
    exemplars: { type: 'array', items: { type: 'string' }, description: 'up to 8 employer + role pairs that best show the pattern' },
  },
  required: ['sample', 'families', 'employer_types', 'title_patterns', 'arrangement_mix', 'avoids', 'exemplars'],
}
phase('Taste')
const taste = await agent(`Disk only, read-only, write nothing. Derive the pattern in the roles Kenneth has actually applied to.
Read: areas/career/applied-214-forensics.md (his LinkedIn Easy Apply history), role files in areas/career/roles/ with an applied: date (\`grep -l "^applied: *[0-9]" areas/career/roles/*.md\`), areas/career/apply-board/board.json, os/career/applications/, os/career/2026-11-10-linkedin-saved-p1.md and areas/career/linkedin-saved-triage.md (saved = interest, not applied; keep them apart).
Return counts, not adjectives. Revealed preference beats stated preference; where they disagree, say so in avoids.`,
  { agentType: 'worker', model: 'sonnet', effort: 'low', label: 'taste', phase: 'Taste', schema: TASTE_S })
const TASTE_LINE = taste
  ? `Kenneth's revealed pattern (${taste.sample}): families ${taste.families.join('; ')}; employers ${taste.employer_types.join('; ')}; titles ${taste.title_patterns.join('; ')}; arrangement ${taste.arrangement_mix}; examples ${taste.exemplars.join('; ')}; he passes on ${taste.avoids.join('; ') || 'nothing on record'}. Use it to choose WHERE to look first and to rank, never to drop a role the rules above keep.`
  : 'No applied-history pattern this run (taste step failed): rank by the rules above only.'
if (!taste) log('taste step failed: finders run without the applied-history pattern')

const finder = (lane, firms) => `Find every paid role in this lane Kenneth can apply to as of ${TODAY} (open now, or opening before 2027-03-31).
Lane: ${lane}. Look at: ${firms}.
Method: the employer's own careers page/ATS first (Greenhouse/Lever/Ashby JSON, Workday CXS, JSON-LD JobPosting). Aggregators, Handshake and LinkedIn are leads only: first_party false. Check tracking with \`ls areas/career/roles | grep -i <employer>\` and set existing_slug; report a tracked role only if its status or deadline changed.
${RULES}
${TASTE_LINE}
Return candidates only, write nothing, skip closed roles, terse fields. Quality over count: 8 real roles beat 20 thin ones.`

phase('Sweep')
const swept = await par(LANES.map(([lane, firms]) => () =>
  agent(finder(lane, firms), { ...H, model: 'sonnet', effort: 'medium', label: `sweep:${lane}`, phase: 'Sweep', schema: CAND })))
let results = swept.filter(Boolean)
if (results.length < LANES.length) log(`${LANES.length - results.length} sweep lane(s) returned nothing`)

const covered = [...new Set(results.flatMap(r => [...r.candidates.map(c => c.employer), ...r.checked_no_open]))]
phase('Critic')
const crit = await agent(`A sweep for paid internships and part-time/full-time roles for a class-of-2029 Math Finance student who founded an AI-ops consultancy and an identity app (as of ${TODAY}) checked: ${covered.join('; ')}.
Name up to 3 gap groups (role families, employer types or named employers) with a real chance of an open paid role that nobody checked. Each needs a reason. Empty list if coverage is complete. Reason from knowledge and areas/career/roles; no search.`,
  { ...H, effort: 'medium', label: 'critic', phase: 'Critic', schema: GAPS })
const gaps = ((crit && crit.gaps) || []).slice(0, 3)
if (gaps.length) {
  phase('Gap sweep')
  const g = await par(gaps.map(x => () =>
    agent(finder(`Gap: ${x.lane} (${x.reason})`, x.firms), { ...H, model: 'sonnet', effort: 'medium', label: `gap:${x.lane}`, phase: 'Gap sweep', schema: CAND })))
  results = results.concat(g.filter(Boolean))
}

const STOP = new Set(['the', 'and', 'of', 'for', 'program', 'summer', 'internship', 'intern', 'analyst', '2026', '2027', '2028', 'us', 'new', 'york', 'remote', 'part', 'time'])
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const key = c => norm(c.employer).split(' ')[0] + '|' + norm(c.role).split(' ').filter(w => !STOP.has(w)).slice(0, 3).join(' ')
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
for (let i = 0; i < toVerify.length; i += 6) batches.push(toVerify.slice(i, i + 6))

phase('Verify')
const verified = await par(batches.map((b, i) => () =>
  agent(`Verify these ${b.length} roles first-party, then file them.
For each: open the employer's page or ATS; confirm open, deadline, verbatim eligibility, arrangement (remote/hybrid/in-person), location and pay. paid = yes only when a figure or "paid" is stated first-party. Gate pass, kill or ask (ask = Kenneth's call) with a reason.
Then write or update its role file per areas/career/ROLE-SPEC.md. Match an existing slug first (\`ls areas/career/roles | grep -i <employer>\`) and add a dated log line instead of duplicating. Set last_verified: ${TODAY} in its frontmatter. A killed role gets a file only if one already exists.
Do NOT edit apply-queue.md, any apply board or any shared index: C: runs near full and a rewrite of a big file can truncate it.
${RULES}
Score taste 0-100 against this pattern; it ranks packets and never kills a role. ${TASTE_LINE}
Roles: ${JSON.stringify(b)}`,
    { ...H, effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: ROWS })))
const rows = verified.filter(Boolean).flatMap(v => v.rows)
if (verified.some(v => !v)) log(`${verified.filter(v => !v).length} verify batch(es) failed; their roles are not on the board`)

// packet picks: open + pass + paid, eligible yes before no, then taste (his applied pattern, in 20-point bands so a
// near-tie still goes to the earlier deadline), then the 50/25/25 remote/hybrid/in-person split, then deadline
const dkey = r => { const d = String(r.deadline || ''); const m = d.match(/\d{4}-\d{2}-\d{2}/); return m ? m[0] : (/rolling|none|no close|not stated|unknown|tbd|open until/i.test(d) ? HORIZON : '9999') }
const band = r => Math.floor((typeof r.taste === 'number' ? r.taste : 50) / 20)
const ok = rows.filter(r => r.status === 'open' && r.gate === 'pass' && r.paid === 'yes' && r.eligible !== 'unclear' && !r.has_packet && dkey(r) <= HORIZON)
  .sort((a, b) => (a.eligible === b.eligible ? 0 : a.eligible === 'yes' ? -1 : 1) || (band(b) - band(a)) || (dkey(a) < dkey(b) ? -1 : dkey(a) > dkey(b) ? 1 : 0))
const quota = { remote: Math.ceil(MAX_PACKETS * 0.5), hybrid: Math.round(MAX_PACKETS * 0.25), in_person: Math.round(MAX_PACKETS * 0.25) }
const picked = []
for (const arr of ['remote', 'hybrid', 'in_person']) picked.push(...ok.filter(r => r.arrangement === arr).slice(0, quota[arr]))
for (const r of ok) if (picked.length < MAX_PACKETS && !picked.includes(r)) picked.push(r) // fill unused quota by priority
const packetSet = [...OWED.map(slug => ({ slug, owed: true })), ...picked.slice(0, MAX_PACKETS)]
if (ok.length > picked.length) log(`${ok.length - Math.min(picked.length, MAX_PACKETS)} packet-ready role(s) beyond the cap of ${MAX_PACKETS}: on the board, no packet this run`)

phase('Board')
const board = await agent(`Write the jobs board to ${BOARD} (new file; do not touch other boards or apply-queue.md).
Sections: (1) closes within 14 days of ${TODAY}; (2) open, by arrangement: remote, hybrid, in-person; (3) opens later (watch); (4) ask (Kenneth's call, one line each); (5) killed and unpaid/unknown-pay (one line each, verbatim class text for eligible: no).
Per row: days left, employer, role, family, arrangement, pay, eligible, gate, taste, packet status, role-file link. Add one line under the header naming the applied-history pattern used: ${taste ? taste.sample : 'none (taste step failed)'}. Mark these as "packet: building this run": ${packetSet.map(t => t.slug).join(', ') || 'none'}.
Open with three lines: open paid count (remote/hybrid/in-person), closing within 14 days, the single next submission. Kenneth submits every application himself. Terse tables, no narration.
Carried rows (verified within ${A.recent_days || 3} days and not closing within 14, so not re-checked today): read each role file in areas/career/roles/ for status, pay, arrangement, deadline, eligibility, gate and packet, place it in its section, and mark it "carried, verified <its last_verified>": ${carried.map(r => r.slug).join(', ') || 'none'}
Rows: ${JSON.stringify(rows)}`,
  { ...H, model: 'sonnet', effort: 'low', label: 'board', phase: 'Board' })

phase('Packets')
// build then review per role, max_parallel roles at a time (pipeline() would run every role at once)
const buildPacket = t => agent(`Build a complete, ready-to-submit packet for role file areas/career/roles/${t.slug}.md per areas/career/ROLE-SPEC.md: resume variant, tailored bullets, short-answer bank, cover letter if the role asks.${t.owed ? ' This packet is owed from an earlier sweep: read the role file log first and finish what is missing; list anything only Kenneth can supply (transcript, test score, exact GPA) in needs_from_kenneth instead of inventing it.' : ''}
Every claim about Kenneth must appear in the TEXT of the resume PDF you attach (read it with pypdf; variants drop entries). Never round a number or scope past it. Kenneth submits; you never touch the portal.`,
    { ...H, model: 'opus', effort: 'high', label: `packet:${t.slug}`, phase: 'Packets', schema: PACKET })
const reviewPacket = (p, t) => agent(`Adversarial claims review of the packet at ${p.packet_path} (role ${t.slug}). Extract every claim about Kenneth, trace each to the text of ${p.resume_pdf} (pypdf). Any claim not literally supported: fix it in place (cut it or restate it in the PDF's words) and list it. Packets have rounded claims past the resume on six sweeps running; assume this one does until shown otherwise. Verdict hold if a fix needs Kenneth's input.`,
    { ...H, model: 'opus', effort: 'high', label: `review:${t.slug}`, phase: 'Packets', schema: REVIEW })
const packets = await par(packetSet.map(t => async () => {
  const p = await buildPacket(t)
  if (!p) return null
  const r = await reviewPacket(p, t)
  return { ...p, review: r }
}))

return {
  board: BOARD,
  counts: { candidates: cands.length, carried: carried.length, rows: rows.length, open_paid: rows.filter(r => r.status === 'open' && r.paid === 'yes').length, pass: rows.filter(r => r.gate === 'pass').length },
  by_arrangement: ['remote', 'hybrid', 'in_person', 'unknown'].map(a => [a, rows.filter(r => r.status === 'open' && r.arrangement === a).length]),
  next_deadlines: rows.filter(r => r.status === 'open' && r.gate !== 'kill').sort((a, b) => dkey(a) < dkey(b) ? -1 : 1).slice(0, 10),
  packets: packets.filter(Boolean),
  gaps,
  taste,
}

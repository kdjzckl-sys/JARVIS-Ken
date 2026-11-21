export const meta = {
  name: 'outcry-events',
  description: 'Find free in-person events in NYC / North Jersey where Kenneth can meet people (Eventbrite, Luma, Meetup, Partiful, garysguide, org calendars) across S&T desks, S&T campus rooms, markets talks, founders/VC, AI builders, campus, Auctus-buyer rooms and his own interests; rank cheap, verify only the shortlist first-party, check class and calendar conflicts, write prep cards for the best, board',
  whenToUse: 'OUTCRY seat, weekly (Kenneth 2026-11-20: "look for events I can attend in the city on eventbrite, luma etc to connect & network with people"). Founder and Auctus-buyer rooms are tagged for PRISM / TORQUE on the board. Kenneth registers for every event himself',
  phases: [
    { title: 'Sweep', detail: '8 lanes (3 S&T) across the event platforms (sonnet)' },
    { title: 'Rank', detail: 'dedupe in code, one cheap ranking pass picks the shortlist (sonnet, low)' },
    { title: 'Verify', detail: 'first-party date, venue, price, registration, conflicts (opus)' },
    { title: 'Prep', detail: 'who to meet, the opener, the ask, getting there (extro, sonnet)' },
    { title: 'Board' },
  ],
}

// args: { today: 'YYYY-MM-DD', to?: 'YYYY-MM-DD' (default today+30), max_verify?: 24, max_prep?: 8, max_parallel?: 3,
//         lanes?: [lane ids] (default all), skip_board?: path of an earlier board whose events finders skip, tag?: suffix for a second same-day board }
// Token plan (docs/token-optimization.md): sonnet finders, one low-effort ranking call, opus verify ONLY on the
// shortlist (never on events he will not attend), prep cards only for the top picks.
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const day = s => { const m = String(s || '').match(/(\d{4})-(\d{2})-(\d{2})/); return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / 864e5 : null }
const ymd = n => new Date(n * 864e5).toISOString().slice(0, 10)
const TO = A.to || ymd(day(TODAY) + 30)
const MAX_VERIFY = A.max_verify || 24
const MAX_PREP = A.max_prep == null ? 8 : A.max_prep
const MAXP = A.max_parallel || 3 // the box runs near its memory floor
const TAG = A.tag ? `-${String(A.tag).replace(/[^a-z0-9-]/gi, '')}` : ''
const DIR = `os/career/events/${TODAY}${TAG}`
const BOARD = `os/career/events/${TODAY}-events-board${TAG}.md`
const SKIP = A.skip_board ? `Read ${A.skip_board} first and skip every event already on it; report only new rooms.` : ''
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const slug = s => norm(s).split(' ').slice(0, 6).join('-')

const WHO = `Kenneth: Seton Hall sophomore (South Orange NJ, no car assumed: NJ Transit Morris & Essex to Penn Station / Hoboken, PATH), BS Mathematical Finance, targeting S&T (Summer 2028 SA). Founder of Alt. Ego (consumer identity app) and Auctus (AI-operations consulting for small and mid-market firms). Interests: chess (2x HS champion), basketball, lacrosse, sprinting and lifting, Tamil community, Indian film and music, philosophy and psychology. Window: ${TODAY} to ${TO}. Region: Manhattan, Brooklyn, Jersey City, Hoboken, Newark, South Orange, Princeton. In person, except S&T lanes, where live online events also count.`
// Kenneth 2026-11-20: "only in person and virtual is allowed" - live online counts for S&T lanes only
const VIRTUAL_OK = new Set(['st-desks', 'st-campus', 'st-talks'])
// Kenneth 2026-11-20: "for events it should be free". Paid events never reach verify, prep or the go list.
const FREE = 'Free events only: he goes only when a $0 ticket exists for him (free, a $0 tier, or free with approval). Skip anything paid, donation-required or with a mandatory fee.'
const paid = e => /\$\s*[1-9]/.test(String(e.price || '')) && !/free|\$\s*0(?![.\d])|no cost|complimentary/i.test(String(e.price || ''))
const PLATFORMS = 'Search Eventbrite, Luma (luma.com/nyc and community calendars), Meetup, public Partiful pages, garysguide.com (NYC tech events), and the organizers\' own calendars.'

const LANES = [
  // S&T is the career OS north star, so it gets three lanes (11-20 first run: one markets lane found nothing attendable)
  ['st-desks', 'S&T desks and market-structure rooms', 'bank-hosted public or campus-recruiting events open to underclassmen (Goldman Sachs, Morgan Stanley, JPMorgan, Citi, BofA, Barclays, Jefferies, Mizuho, BNP, Wells Fargo event and diversity pages), Security Traders Association of New York (STANY), FIA and Women in Listed Derivatives NYC, SIFMA public events, Nasdaq / NYSE / Cboe / ICE public talks and open houses, prop and market-making firm campus nights (Jane Street, SIG, Optiver, Hudson River Trading, Citadel Securities)', 'career'],
  ['st-campus', 'Finance clubs and student markets events open to outside students', 'NYU Stern, Columbia, Baruch (Weissman / Zicklin, Wasserman trading floor), Fordham Gabelli, Rutgers Business School, Stevens Hanlon Lab, Princeton Bendheim and NJIT finance club speaker nights and trading or stock-pitch competitions open to visitors; Seton Hall Stillman and Hall Street Fund; SEO, MLT, Girls Who Invest and other open pipeline-program info sessions held in person', 'career'],
  ['st-talks', 'Markets talks and public finance rooms', 'Museum of American Finance, Economic Club of New York student tickets, Federal Reserve Bank of New York public events, CFA Society New York and NYSSA student events, Bloomberg / 92NY / NYPL markets talks, quant and trading meetups, Fintech NYC and NY Fintech Week meetups, Princeton Club and alumni finance nights', 'career'],
  ['founders', 'Founders, VC and startup', 'NYC founder meetups and pitch nights on Luma, Tech:NYC, Startup Grind NYC, 1 Million Cups Newark, TechUnited:NJ, Newark Venture Partners, VC office hours and demo days, consumer-startup and creator meetups', 'altego'],
  ['ai', 'AI builders and tech', 'AI Tinkerers NYC, AI Engineer and LLM meetups, Anthropic / OpenAI / LangChain community events, NYC hackathons, Cerebral Valley NYC, product and growth meetups', 'forge'],
  ['campus', 'Campus and student (outside students allowed)', 'Seton Hall (Stillman, CIE, E-Club, HSF), open events at Columbia, NYU Stern, Baruch, Fordham Gabelli, Princeton, Rutgers, Stevens, NJIT: speaker series, career fairs, case and stock-pitch competitions open to visitors', 'career'],
  ['buyers', 'Auctus-buyer rooms (small and mid-market owners)', 'NJ and NY chambers of commerce mixers, BNI chapters, real-estate broker and property-manager association events, small-business expos, SCORE and SBDC workshops, industry association breakfasts in North Jersey and NYC', 'auctus'],
  ['interests', 'Kenneth\'s own interests (common ground)', 'Marshall Chess Club and NYC open chess events, pickup and league basketball open to adults, Tamil and South Asian community events in NJ / NYC, philosophy and psychology talks (92NY, NYPL, Strand, university public lectures); read os/career/common-ground/events.md first and report only new or re-dated rooms', 'career'],
]

const FOUND = {
  type: 'object',
  properties: {
    events: { type: 'array', items: { type: 'object', properties: {
      title: { type: 'string' }, organizer: { type: 'string' }, date: { type: 'string', description: 'YYYY-MM-DD' }, time: { type: 'string' },
      venue: { type: 'string' }, url: { type: 'string' }, platform: { type: 'string' }, price: { type: 'string' },
      audience: { type: 'string', description: 'who attends, as the page says' }, why: { type: 'string' },
      format: { type: 'string', enum: ['in_person', 'online', 'hybrid'] },
    }, required: ['title', 'date', 'url', 'platform', 'price', 'why'] } },
    checked_none: { type: 'array', items: { type: 'string' } },
  },
  required: ['events', 'checked_none'],
}
const RANK = {
  type: 'object',
  properties: { picks: { type: 'array', items: { type: 'object', properties: { i: { type: 'number' }, score: { type: 'number' }, why: { type: 'string' } }, required: ['i', 'score', 'why'] } } },
  required: ['picks'],
}
const VER = {
  type: 'object',
  properties: {
    rows: { type: 'array', items: { type: 'object', properties: {
      i: { type: 'number' }, title: { type: 'string' }, url: { type: 'string' },
      status: { type: 'string', enum: ['open', 'waitlist', 'approval_needed', 'sold_out', 'cancelled', 'unverified'] },
      date: { type: 'string' }, start: { type: 'string' }, end: { type: 'string' }, venue: { type: 'string' }, price: { type: 'string' },
      student_ok: { type: 'string', enum: ['yes', 'no', 'unclear'] }, speakers: { type: 'array', items: { type: 'string' } },
      conflict: { type: 'string', description: 'class meeting, exam or calendar event it collides with, "none", or "unknown"' },
      transit: { type: 'string', description: 'from South Orange, one line' },
      free: { type: 'string', enum: ['yes', 'no', 'unknown'], description: 'yes = a $0 ticket exists for him (free, $0 tier, free with approval); no = any required payment; unknown = page does not say' },
    }, required: ['i', 'title', 'url', 'status', 'date', 'price', 'student_ok', 'conflict', 'free'] } },
  },
  required: ['rows'],
}
const PREP = {
  type: 'object',
  properties: { i: { type: 'number' }, path: { type: 'string' }, people: { type: 'array', items: { type: 'string' } }, ask: { type: 'string' } },
  required: ['i', 'path', 'people', 'ask'],
}

phase('Sweep')
const RUN = A.lanes ? LANES.filter(l => A.lanes.includes(l[0])) : LANES
if (!RUN.length) throw new Error(`no lanes match ${JSON.stringify(A.lanes)}; ids: ${LANES.map(l => l[0]).join(', ')}`)
const swept = await par(RUN.map(([id, lane, targets]) => () =>
  agent(`Find in-person events Kenneth can attend to meet people. Lane: ${lane}. Look at: ${targets}.
${PLATFORMS} ${SKIP}
${WHO}
Keep events in the window and region that a student can attend. ${FREE} Price as listed; "unknown" when the page does not say. audience = who the page says attends. why = who he could meet there, one line. ${VIRTUAL_OK.has(id) ? 'Live online events count in this lane (a bank or firm info session, a markets talk with Q&A); skip recorded webinars. Set format.' : 'In person only: skip online-only events.'} Skip sold-out and cancelled events. Return events only, write nothing, terse fields. 10 good rooms beat 30 thin ones.`,
    { agentType: 'scout', model: 'sonnet', effort: 'medium', label: `sweep:${id}`, phase: 'Sweep', schema: FOUND })
    .then(r => r ? { ...r, events: r.events.map(e => ({ ...e, lane: id, os: LANES.find(l => l[0] === id)[3] })) } : null)))
if (swept.some(x => !x)) log(`${swept.filter(x => !x).length} sweep lane(s) returned nothing`)

const seen = new Map()
let outside = 0
for (const e of swept.filter(Boolean).flatMap(r => r.events)) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(e.date) || e.date < TODAY || e.date > TO) { outside++; continue }
  const k = e.date + '|' + norm(e.title).split(' ').slice(0, 4).join(' ')
  if (!seen.has(k)) seen.set(k, e)
}
const paidOut = [...seen.values()].filter(paid)
const evs = [...seen.values()].filter(e => !paid(e)).sort((a, b) => a.date < b.date ? -1 : 1)
log(`${evs.length} unique events in the window; ${outside} dropped (undated or outside ${TODAY}..${TO}); ${paidOut.length} dropped as paid`)
if (!evs.length) return { board: null, note: 'no events found in the window' }

phase('Rank')
const ranked = await agent(`Rank these events for Kenneth by networking value. ${WHO}
Value = the chance he leaves with a real conversation that moves an S&T seat, a venture, or a friendship, per hour spent. ${FREE} Drop any event the list shows as paid. Weigh: who attends, size (smaller rooms convert), whether he can talk to speakers, travel time, a school tie or shared interest. Return the best ${MAX_VERIFY} by index i with a 0-100 score and one-line why. Cover at least two lanes. S&T is the career goal: when st-* lanes have candidates, at least a third of the picks come from them. Write nothing.
Online events stand only in st-* lanes.
Events: ${JSON.stringify(evs.map((e, i) => ({ i, t: e.title, d: e.date, v: e.venue, p: e.price, a: e.audience, w: e.why, lane: e.lane, f: e.format || 'in_person' })))}`,
  { model: 'sonnet', effort: 'low', label: 'rank', phase: 'Rank', schema: RANK })
const picks = ((ranked && ranked.picks) || []).filter(p => evs[p.i]).sort((a, b) => b.score - a.score).slice(0, MAX_VERIFY)
if (evs.length > picks.length) log(`${evs.length - picks.length} lower-ranked event(s) not verified; listed on the board as unverified leads`)
const short = picks.map(p => ({ i: p.i, score: p.score, rank_why: p.why, ...evs[p.i] }))

phase('Verify')
const batches = []
for (let k = 0; k < short.length; k += 8) batches.push(short.slice(k, k + 8))
const verified = await par(batches.map((b, n) => () =>
  agent(`Verify these ${b.length} events on their own pages: status (open / waitlist / approval_needed / sold_out / cancelled; unverified when you cannot confirm), exact date and start/end time, venue, price, free (yes only when a $0 ticket exists for him), whether students or the public can register, and named speakers or hosts.
conflict: check his class meetings in areas/school/fall-2026/courses.json (meeting field) and finals, then his calendar through whichever calendar tool is connected (Microsoft 365 Outlook calendar for SHU, Google Calendar); "unknown" when no calendar is readable. transit = how he gets there from South Orange in one line.
Events: ${JSON.stringify(b.map(e => ({ i: e.i, title: e.title, url: e.url, date: e.date, time: e.time, venue: e.venue, price: e.price })))}
Write nothing. Never register, RSVP or join a waitlist.`,
    { agentType: 'checker', model: 'opus', effort: 'high', label: `verify:${n + 1}/${batches.length}`, phase: 'Verify', schema: VER })))
if (verified.some(v => !v)) log(`${verified.filter(v => !v).length} verify batch(es) failed; their events show as unverified`)
const byI = new Map(short.map(e => [e.i, e]))
// re-key each verified row to its shortlist entry: by index, else by URL, else by title (a verifier can renumber)
const vrows = verified.filter(Boolean).flatMap(v => v.rows).map(r => {
  if (byI.has(r.i)) return r
  const e = short.find(s => s.url === r.url || norm(s.title) === norm(r.title))
  return e ? { ...r, i: e.i } : r
})
const attendable = r => ['open', 'waitlist', 'approval_needed'].includes(r.status) && r.student_ok !== 'no' && r.free === 'yes' && /^(none|unknown)/i.test(String(r.conflict || 'none'))
const go = vrows.filter(r => byI.has(r.i) && attendable(r)).sort((a, b) => byI.get(b.i).score - byI.get(a.i).score)
const prepFor = go.slice(0, MAX_PREP)

phase('Prep')
const preps = await par(prepFor.map(r => () => {
  const e = byI.get(r.i)
  return agent(`Write a one-page prep card for "${r.title}" (${r.date} ${r.start || ''}, ${r.venue || e.venue || ''}, ${r.url}) to ${DIR}/${slug(r.title)}.md (new file).
Contents: why go (one line); 2-4 named people to meet (speakers, hosts, or attendees the organizer lists publicly), each with one sourced fact and a one-line opener; check areas/network/contacts/ and areas/network/alumni/ for anyone already in his CRM and say so; the one ask for the night; a 20-second intro; getting there (${r.transit || 'from South Orange'}); what to bring. Lane: ${e.lane}. ${e.lane === 'buyers' ? 'This is an Auctus room: he goes as the Auctus founder.' : 'Career and networking rooms: the intro is the student line, never Auctus.'}
Public sources only; never invent a person or a fact. Never register or RSVP for him.`,
    { agentType: 'extro', model: 'sonnet', effort: 'medium', label: `prep:${slug(r.title)}`, phase: 'Prep', schema: PREP })
}))

phase('Board')
await agent(`Write the events board to ${BOARD} (new file). Open with three lines: the next event worth going to, how many are open this week, how many of the picks need approval. Every event is free: rows with free = yes go in sections 1-3; free = unknown go in a "Price not stated (confirm $0 before registering)" section after section 4; free = no are left off.
Sections: (1) This week, (2) Next two weeks, (3) Later in the window; per row: date, time, event, lane, owner OS (career = OUTCRY, altego = PRISM, auctus = TORQUE, forge = ANVIL), format (in person / online), price, registration status, conflict, prep card link, register link. (4) Blocked by a conflict or not student-eligible, one line each. (5) Unverified leads (ranked below the cut), one line each. (6) New common-ground rooms worth adding to os/career/common-ground/events.md (list them; do not edit that file).
Close with: Kenneth registers for every event himself; tell OUTCRY which ones so the follow-ups get drafted the next morning.
Verified: ${JSON.stringify(vrows.map(r => { const e = byI.get(r.i) || {}; return { ...r, lane: e.lane, os: e.os, format: e.format || 'in_person', score: e.score, why: e.rank_why } }))}
Prep: ${JSON.stringify(preps.filter(Boolean))}
Unverified: ${JSON.stringify(evs.filter((e, i) => !byI.has(i)).map(e => ({ t: e.title, d: e.date, u: e.url, lane: e.lane, p: e.price })))}
Terse tables, no narration.`,
  { agentType: 'worker', model: 'sonnet', effort: 'low', label: 'board', phase: 'Board' })

return {
  board: BOARD,
  window: [TODAY, TO],
  counts: { found: evs.length, dropped_paid: paidOut.length, verified: vrows.length, go: go.length, prepped: preps.filter(Boolean).length },
  next: go.slice().sort((a, b) => a.date < b.date ? -1 : 1).slice(0, 5).map(r => ({ date: r.date, title: r.title, status: r.status, price: r.price })),
}

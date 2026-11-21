export const meta = {
  name: 'outcry-events',
  description: 'Find in-person events in NYC / North Jersey where Kenneth can meet people (Eventbrite, Luma, Meetup, Partiful, garysguide, org calendars) across markets, founders/VC, AI builders, campus, Auctus-buyer rooms and his own interests; rank cheap, verify only the shortlist first-party, check class and calendar conflicts, write prep cards for the best, board',
  whenToUse: 'OUTCRY seat, weekly (Kenneth 2026-11-20: "look for events I can attend in the city on eventbrite, luma etc to connect & network with people"). Founder and Auctus-buyer rooms are tagged for PRISM / TORQUE on the board. Kenneth registers for every event himself',
  phases: [
    { title: 'Sweep', detail: '6 lanes across the event platforms (sonnet)' },
    { title: 'Rank', detail: 'dedupe in code, one cheap ranking pass picks the shortlist (sonnet, low)' },
    { title: 'Verify', detail: 'first-party date, venue, price, registration, conflicts (opus)' },
    { title: 'Prep', detail: 'who to meet, the opener, the ask, getting there (extro, sonnet)' },
    { title: 'Board' },
  ],
}

// args: { today: 'YYYY-MM-DD', to?: 'YYYY-MM-DD' (default today+30), max_verify?: 24, max_prep?: 8, max_parallel?: 3 }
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
const DIR = `os/career/events/${TODAY}`
const BOARD = `os/career/events/${TODAY}-events-board.md`
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const norm = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim()
const slug = s => norm(s).split(' ').slice(0, 6).join('-')

const WHO = `Kenneth: Seton Hall sophomore (South Orange NJ, no car assumed: NJ Transit Morris & Essex to Penn Station / Hoboken, PATH), BS Mathematical Finance, targeting S&T (Summer 2028 SA). Founder of Alt. Ego (consumer identity app) and Auctus (AI-operations consulting for small and mid-market firms). Interests: chess (2x HS champion), basketball, lacrosse, sprinting and lifting, Tamil community, Indian film and music, philosophy and psychology. Window: ${TODAY} to ${TO}. Region: Manhattan, Brooklyn, Jersey City, Hoboken, Newark, South Orange, Princeton. In-person only.`
// Kenneth 2026-11-20: "for events it should be free". Paid events never reach verify, prep or the go list.
const FREE = 'Free events only: he goes only when a $0 ticket exists for him (free, a $0 tier, or free with approval). Skip anything paid, donation-required or with a mandatory fee.'
const paid = e => /\$\s*[1-9]/.test(String(e.price || '')) && !/free|\$\s*0(?![.\d])|no cost|complimentary/i.test(String(e.price || ''))
const PLATFORMS = 'Search Eventbrite, Luma (luma.com/nyc and community calendars), Meetup, public Partiful pages, garysguide.com (NYC tech events), and the organizers\' own calendars.'

const LANES = [
  ['markets', 'Markets and finance (S&T, asset management, fintech, quant)', 'CFA Society New York, NYSSA, Fintech NYC / NY Fintech Week meetups, quant and trading meetups, exchange and data-vendor public events (Nasdaq, NYSE, Bloomberg, ICE), women / diversity-in-finance open events, Princeton Club and alumni finance nights, Seton Hall Stillman and Hall Street Fund events', 'career'],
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
const swept = await par(LANES.map(([id, lane, targets]) => () =>
  agent(`Find in-person events Kenneth can attend to meet people. Lane: ${lane}. Look at: ${targets}.
${PLATFORMS}
${WHO}
Keep events in the window and region that a student can attend. ${FREE} Price as listed; "unknown" when the page does not say. audience = who the page says attends. why = who he could meet there, one line. Skip online-only, sold-out and cancelled events. Return events only, write nothing, terse fields. 10 good rooms beat 30 thin ones.`,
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
Value = the chance he leaves with a real conversation that moves an S&T seat, a venture, or a friendship, per hour spent. ${FREE} Drop any event the list shows as paid. Weigh: who attends, size (smaller rooms convert), whether he can talk to speakers, travel time, a school tie or shared interest. Return the best ${MAX_VERIFY} by index i with a 0-100 score and one-line why. Cover at least two lanes. Write nothing.
Events: ${JSON.stringify(evs.map((e, i) => ({ i, t: e.title, d: e.date, v: e.venue, p: e.price, a: e.audience, w: e.why, lane: e.lane })))}`,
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
Sections: (1) This week, (2) Next two weeks, (3) Later in the window; per row: date, time, event, lane, owner OS (career = OUTCRY, altego = PRISM, auctus = TORQUE, forge = ANVIL), price, registration status, conflict, prep card link, register link. (4) Blocked by a conflict or not student-eligible, one line each. (5) Unverified leads (ranked below the cut), one line each. (6) New common-ground rooms worth adding to os/career/common-ground/events.md (list them; do not edit that file).
Close with: Kenneth registers for every event himself; tell OUTCRY which ones so the follow-ups get drafted the next morning.
Verified: ${JSON.stringify(vrows.map(r => { const e = byI.get(r.i) || {}; return { ...r, lane: e.lane, os: e.os, score: e.score, why: e.rank_why } }))}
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

export const meta = {
  name: 'ig-competitors-torque',
  description: 'TORQUE copy of OUTCRY ig-competitors (lane auctus): 3 research agents, a 4-seat challenge board, one directed round, a verdict ranked business model > brand/marketing > product. Adds owning-seat context + no-browser rule',
  whenToUse: 'Run by TORQUE with lane auctus. Copied 2026-11-08 from os/career/workflows/ig-competitors.js (OUTCRY, on Kenneth\'s ask). Not a kernel Decision Board',
  phases: [
    { title: 'Research', detail: '3 agents: landscape, content decode, business model' },
    { title: 'Challenge', detail: '4 isolated seats attack the research' },
    { title: 'Directed research', detail: 'one round on the gaps the seats named' },
    { title: 'Verdict' },
  ],
}

// TORQUE diff vs the OUTCRY original (2026-11-08), nothing else changed:
//  1. args.context: dated internal facts about Auctus + what spotter already covered, appended to every prompt.
//     Without it the seats are asked what "our business model" should copy while knowing nothing about it.
//  2. NOBROWSER: WebSearch/WebFetch only. Box had ~1.5 GB free RAM at launch; a headless Chromium per agent would trip the reaper.
//  3. Stream labels are attached before filtering, so a failed stream can't shift the labels of the others.
// args: { lane: 'auctus', today: 'YYYY-MM-DD', out: 'os/auctus/', context?: '<text>', agents?: {research, decode, board} }
const A = args || {}
const TODAY = A.today
const LANES = {
  altego: {
    what: 'self-development, identity, personal-growth and consumer-AI-coach accounts on Instagram (creators, apps, communities) that compete with Alt. Ego, an identity-intelligence platform: Astra (know yourself), Higher-Self (build yourself), Brotherhood (prove yourself)',
    agents: { research: 'bugatti', decode: 'ferrari', board: 'maybach' },
  },
  auctus: {
    what: 'AI implementation, AI automation and AI-ops agencies and consultants on Instagram that sell to small and mid-market businesses, competing with Auctus Systems & Ops',
    agents: { research: 'spotter', decode: 'aston', board: 'rolls' },
  },
  other: { what: A.other_what, agents: { research: 'claude', decode: 'claude', board: 'claude' } },
}
const L = LANES[A.lane]
if (!L || !L.what || !TODAY || !A.out) throw new Error('pass args.lane (altego|auctus|other), args.today, args.out (and args.other_what for lane other)')
const AG = { ...L.agents, ...(A.agents || {}) }
// Kenneth 2026-11-08: "high quality so use the best models" -> every stage pinned to Opus; 'fable' only on his explicit word (routing law: Fable needs a named eval)
const M = { model: A.model || 'opus' }
const OUT = `${A.out}${TODAY}-ig-competitors-${A.lane}.md`

const NOBROWSER = `Tools: WebSearch and WebFetch only. Do NOT launch Playwright, Chrome or any browser automation (the box is low on RAM). If instagram.com shows a login wall, use Google-indexed captions, public third-party trackers (e.g. Social Blade), the account's own site and press, and say which.`
const IG = `Instagram ONLY: no TikTok, YouTube or X except to explain an IG funnel. Public pages and public third-party trackers only; never log in, follow, like or DM; nothing is posted. Metrics: give the number, where it was read and the date; unread = "unverified". Never invent a follower count, price or quote. ${NOBROWSER}`
const PRIORITY = `Kenneth's priority order: (1) business model, (2) brand and marketing to win the audience and the sale, (3) product. Product and brand go hand in hand.`
const CTX = A.context ? `\nInternal context from the owning seat (TORQUE memory, dated; treat as fact about Auctus, do not re-research it, cite it as "TORQUE memory <date>"):\n${A.context}\n` : ''

const RESEARCH = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          account: { type: 'string' }, url: { type: 'string' },
          claim: { type: 'string' }, evidence: { type: 'string', description: 'source + date read' },
          confidence: { type: 'string', enum: ['verified', 'third_party', 'unverified'] },
          area: { type: 'string', enum: ['business_model', 'brand_marketing', 'product'] },
        },
        required: ['account', 'claim', 'evidence', 'confidence', 'area'],
      },
    },
    summary: { type: 'string' },
  },
  required: ['findings', 'summary'],
}
const SEAT = {
  type: 'object',
  properties: {
    challenges: { type: 'array', items: { type: 'object', properties: { target: { type: 'string' }, problem: { type: 'string' }, severity: { type: 'string', enum: ['fatal', 'major', 'minor'] } }, required: ['target', 'problem', 'severity'] } },
    moves: { type: 'array', items: { type: 'object', properties: { area: { type: 'string', enum: ['business_model', 'brand_marketing', 'product'] }, move: { type: 'string' }, evidence: { type: 'string' }, falsifier: { type: 'string' }, test_14d: { type: 'string' } }, required: ['area', 'move', 'evidence', 'falsifier', 'test_14d'] } },
    research_gap: { type: 'object', properties: { question: { type: 'string' }, why: { type: 'string' }, where_to_look: { type: 'string' } }, required: ['question', 'why', 'where_to_look'] },
  },
  required: ['challenges', 'moves', 'research_gap'],
}

const R = [
  ['landscape', AG.research, `Map the competitor set: 12-20 IG accounts in three rings (direct, adjacent, aspirational). Per account: handle, followers (dated), positioning line, who it is for, link-in-bio destination, the offer behind it, posting cadence.`],
  ['content', AG.decode, `Decode what works on IG for the top 10 accounts in this space: hook patterns, formats (reels, carousels, stories, lives), recurring series, comment ops, collabs, the CTA and where it leads. Tie each pattern to a visible signal (views, comments, follower growth), dated.`],
  ['model', AG.research, `How each competitor makes money from IG: offer ladder and prices (free to high ticket), funnel from post to sale (lead magnet, DM keyword, link, call), proof used (testimonials, case studies, numbers), retention or community play. Prices only as published.`],
]

phase('Research')
const research = await parallel(R.map(([key, type, task]) => () =>
  agent(`Research for ${L.what}.
${task}
${IG}
${PRIORITY}
${CTX}
Tag every finding with the area it informs. Write nothing; return findings.`,
    { ...M, effort: 'high', agentType: type, label: `research:${key}`, phase: 'Research', schema: RESEARCH })))
const pack = research.map((r, i) => r && { stream: R[i][0], ...r }).filter(Boolean)
if (pack.length < 3) log(`${3 - pack.length} research stream(s) failed; the board sees partial research`)

const SEATS = [
  ['skeptic', 'Attack the evidence: unverified numbers, vanity metrics, survivorship bias, accounts that look big but sell nothing, conclusions the findings do not support. Moves only where the evidence survives you.'],
  ['business_model', 'What the research says our business model should copy, avoid or undercut: offer, price, funnel, unit economics a follower implies. Challenge findings that do not bear on revenue.'],
  ['brand_marketing', 'What the research says about positioning, voice, content and the path from audience to sale on IG. Challenge anything that wins attention but not buyers.'],
  ['product', 'What product moves the research implies, paired with the brand moves (they go hand in hand). Challenge findings that ask the product to fix a marketing problem.'],
]

phase('Challenge')
// isolated: no seat sees another seat's output
const seats = await parallel(SEATS.map(([key, lens]) => () =>
  agent(`You are the ${key} seat on a challenge board. ${lens}
${PRIORITY}
${CTX}
Research: ${JSON.stringify(pack)}
Return challenges, at most 4 moves (each with evidence, a falsifier and a 14-day test), and the ONE research gap that most limits your conclusions. Write nothing.`,
    { ...M, effort: 'xhigh', agentType: AG.board, label: `seat:${key}`, phase: 'Challenge', schema: SEAT })))
const seatOut = seats.map((s, i) => s && { seat: SEATS[i][0], ...s }).filter(Boolean)

const gapQs = seatOut.filter(s => s.seat !== 'skeptic').map(s => ({ seat: s.seat, ...s.research_gap }))
phase('Directed research')
const directed = await parallel(gapQs.map(g => () =>
  agent(`Directed research for ${L.what}. Answer this one question raised by the ${g.seat} seat: ${g.question}
Why it matters: ${g.why}. Start here: ${g.where_to_look}.
${IG}
${CTX}
Answer it or say plainly that public IG data cannot answer it. Write nothing.`,
    { ...M, effort: 'high', agentType: AG.research, label: `directed:${g.seat}`, phase: 'Directed research', schema: RESEARCH })))

phase('Verdict')
await agent(`Write the verdict to ${OUT} (new file).
Open with what the board could NOT resolve. Then moves ranked under (1) business model, (2) brand and marketing, (3) product, pairing each product move with its brand move. Each move: evidence (account + dated source), falsifier, 14-day test. A move survives only if the skeptic's challenges against its evidence were answered by the directed research; otherwise list it as unproven. Protected dissent: quote verbatim any fatal or major challenge left unanswered, attributed to its seat. End with the competitor table (account, followers dated, offer, price, funnel) and an evidence-quality line (share verified vs unverified). Nothing posts or sends; Kenneth decides.
${CTX}
Research: ${JSON.stringify(pack)}
Seats: ${JSON.stringify(seatOut)}
Directed: ${JSON.stringify(directed.filter(Boolean))}`,
  { ...M, effort: 'xhigh', agentType: AG.board, label: 'verdict', phase: 'Verdict' })

return { verdict: OUT, lane: A.lane, research_streams: pack.length, seats: seatOut.length, directed: directed.filter(Boolean).length }

export const meta = {
  name: 'ig-competitors-altego',
  description: 'PRISM fork of OUTCRY ig-competitors (lane altego): 3 IG research agents seeded with prior PRISM labs, 4 isolated challenge seats, directed research on the 3 non-skeptic gaps, verdict ranked business model > brand/marketing > product. Returns markdown; nothing posts or sends.',
  whenToUse: 'PRISM only. Forked 2026-11-08 from os/career/workflows/ig-competitors.js (OUTCRY, on Kenneth\'s ask) so the agents build on prior Alt. Ego competitor work and know how Instagram walls this box.',
  phases: [
    { title: 'Research', detail: '3 agents: landscape, content decode, business model' },
    { title: 'Challenge', detail: '4 isolated seats attack the research' },
    { title: 'Directed research', detail: 'one answer per non-skeptic seat gap, pipelined behind its seat' },
    { title: 'Verdict' },
  ],
}

// Deltas vs os/career/workflows/ig-competitors.js (same shape, same 11 agents, same Opus pins and efforts):
//  1. PRIOR: research + directed agents read PRISM's prior competitor work first (10-28 reel lab, watchlist, tiers, SVRN).
//  2. ACCESS: Instagram is walled logged-out from this box; agents get the read order, a tool budget, and the no-scraper rule
//     (ferrari 11-05 burned 25 of 31 turns on throwaway scrapers and shipped nothing).
//  3. STATE: board + verdict see Alt. Ego's live state and hard constraints, so moves don't propose what Kenneth already ruled out.
//  4. Seat -> directed is a pipeline (no barrier); seats stay isolated from each other.
//  5. Verdict RETURNS the markdown; PRISM writes the file (keeps every write inside PRISM's walls).
// args: { today: 'YYYY-MM-DD', model?: 'opus'|'fable', agents?: {research, decode, board} }
const A = args || {}
const TODAY = A.today
if (!TODAY) throw new Error('pass args.today (YYYY-MM-DD)')
const AG = { research: 'bugatti', decode: 'ferrari', board: 'maybach', ...(A.agents || {}) }
// Kenneth 2026-11-08: "high quality so use the best models" -> every stage pinned to Opus; 'fable' only on his explicit word
const M = { model: A.model || 'opus' }

const WHAT = `self-development, identity, personal-growth and consumer-AI-coach accounts on Instagram (creators, apps, communities) that compete with Alt. Ego: a platform that reveals who you are (Astra: archetype test + reveal, "know yourself"), then builds your life around it (Higher-Self: plans, courses, training, "build yourself") and proves it with others (Brotherhood: houses, inner circle, "prove yourself")`

const IG = `Instagram ONLY: no TikTok, YouTube or X except to explain an IG funnel. Public pages and public third-party trackers only; never log in, follow, like or DM; nothing is posted. Metrics: give the number, where it was read and the date read (${TODAY}); unread = "unverified". Never invent a follower count, price or quote.`

const ACCESS = `How to read Instagram from this box (it is WALLED when logged out: on 2026-10-28 profiles returned "Profile isn't available" and HTTP 429 on the public profile API). Read in this order, one try per source per account, move on at the first wall:
(a) WebSearch for the handle: search-result snippets often carry "N Followers, N Following, N Posts" with an unknown crawl date, so mark them third_party, never verified;
(b) WebFetch https://www.instagram.com/<handle>/ once (a login wall = record it and move on);
(c) the public Meta Ad Library (facebook.com/ads/library) for the brand's active IG ads, start dates and creative;
(d) the brand's own website, link-in-bio page (linktr.ee, stan.store, beacons etc.), App Store / Google Play listing, pricing page, and press;
(e) public trackers (Social Blade, HypeAuditor, Modash, etc.): one try each, a 403 means move on.
Never drive Chrome or any logged-in browser session on instagram.com (account risk). Do NOT write new scraper scripts. Wrap any yt-dlp call in "timeout 120"; never run a whole-disk find. Budget: about 25 tool calls, then return what you have. Partial and honest beats complete and invented.`

const PRIOR = `Prior PRISM work: read these FIRST, build on them, never re-measure what they already settled, and say plainly where your read contradicts them:
- os/altego/competitor-reels-lab/ACCOUNTS.md and BRAND-FROM-GROUND.md (2026-10-28: 158 reels / 8 accounts: Imprint, Status, Archetype, Dimensional, Co-Star, The Pattern, Finch, Umax). Almost all of it is TikTok + Meta Ad Library because Instagram was walled. The Instagram gap is the point of this run: do not re-decode their TikToks; find what they do ON INSTAGRAM.
- areas/alt-ego/bugatti/watchlist.md (tracked threats, incl. Wishew @itswishew, Mark Manson's Purpose, Rosebud, Finch, Co-Star).
- os/altego/pricing/2026-11-02-subscription-tiers.md (Alt. Ego's PROPOSED ladder: Free / Core $19.99/mo / Circle $49.99/mo; nothing is charged yet; comps listed there are third-party).
- os/altego/competitor-svrn/2026-11-04-svrn-tribe-teardown.md (SVRN Tribe: no IG handle found).
Wider than those: the IG self-development field also includes creator-led businesses (coaches, "become your best self" pages, men's self-improvement, journaling/manifestation, personality/astrology) and app brands. Cover both.`

const PRIORITY = `Kenneth's priority order: (1) business model, (2) brand and marketing to win the audience and the sale, (3) product. Product and brand go hand in hand.`

const STATE = `Alt. Ego state on ${TODAY} (context for judging moves, NOT evidence about competitors):
- Instagram: brand account @altdotego has 0 reels posted. Founder reels post on Kenneth's PERSONAL Instagram; brand/meme reels on @altdotego.
- Product: web beta live at www.alt-ego.org (birth details -> written prompts + quick choices -> archetype reveal with secondary + shadow -> worlds). Pricing is a proposed tier tap only (Core $19.99 / Circle $49.99); nothing is charged. The AI mentor runs scripted.
- Hard constraints every move must respect: Kenneth films the reels himself (agents support, never replace him on camera). Nothing auto-posts; every export is published by hand. No usage or traction numbers in public copy (reels, captions, decks). "Identity intelligence" is a live US trademark owned by someone else (Reg. 4551031): never in public copy. Kenneth already rejected stock-footage drama cuts and free AI-generated video. Alt. Ego stays on Anthropic models for user data. Age floor 16 (anything mixing minors and adult strangers is a security call). Instagram DMs are never cold-opened. An automated comment-keyword-to-DM tool would be new outward automation: list it as needing Kenneth's decision, never as a default.`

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
    walls: { type: 'array', items: { type: 'string' }, description: 'sources tried that were walled/403/empty, so the board knows what was NOT read' },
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
  ['landscape', AG.research, `Map the competitor set ON INSTAGRAM: 12-20 IG accounts in three rings (direct = identity/personality/self-discovery apps; adjacent = self-improvement apps, coaches and creator-led growth businesses; aspirational = the biggest self-development brands on IG). Per account: handle, followers (dated, with source), positioning line, who it is for, link-in-bio destination, the offer behind it, posting cadence. Include the 8 lab accounts' Instagram handles where they exist, plus the accounts the lab never covered.`],
  ['content', AG.decode, `Decode what works ON INSTAGRAM for the top 10 accounts in this space: hook patterns, formats (reels, carousels, stories, lives, broadcast channels), recurring series, comment ops, collabs, the CTA and where it leads. Tie each pattern to a visible signal (views, likes, comments, follower growth, ad run length in the Meta Ad Library), dated. Compare against the 10-28 lab's TikTok-derived rules in BRAND-FROM-GROUND.md: which hold on IG, which you could not test.`],
  ['model', AG.research, `How each competitor makes money from Instagram: offer ladder and prices (free to high ticket), funnel from post to sale (lead magnet, DM keyword, link-in-bio, quiz, app install, call), proof used (testimonials, case studies, numbers), retention or community play. Prices only as published on a first-party page (pricing page, App Store in-app purchases list, checkout page); anything else is third_party or unverified.`],
]

phase('Research')
const research = await parallel(R.map(([key, type, task]) => () =>
  agent(`Research for ${WHAT}.
${task}
${IG}
${ACCESS}
${PRIOR}
${PRIORITY}
Tag every finding with the area it informs. List every walled source in "walls". Write no files; return findings.`,
    { ...M, effort: 'high', agentType: type, label: `research:${key}`, phase: 'Research', schema: RESEARCH })))
const pack = research.map((r, i) => r && ({ stream: R[i][0], ...r })).filter(Boolean)
if (pack.length === 0) throw new Error('all 3 research streams failed; stopping before the board spends anything')
if (pack.length < 3) log(`${3 - pack.length} research stream(s) failed; the board sees partial research`)

const SEATS = [
  ['skeptic', 'Attack the evidence: unverified numbers, vanity metrics, survivorship bias, accounts that look big but sell nothing, conclusions the findings do not support, and what the walled sources mean the research could not see. Moves only where the evidence survives you.'],
  ['business_model', 'What the research says our business model should copy, avoid or undercut: offer, price, funnel, unit economics a follower implies. Challenge findings that do not bear on revenue.'],
  ['brand_marketing', 'What the research says about positioning, voice, content and the path from audience to sale on IG. Challenge anything that wins attention but not buyers.'],
  ['product', 'What product moves the research implies, paired with the brand moves (they go hand in hand). Challenge findings that ask the product to fix a marketing problem.'],
]

// isolated: no seat sees another seat's output; each non-skeptic seat's gap goes straight to one directed-research agent
const runs = await pipeline(SEATS,
  ([key, lens]) => agent(`You are the ${key} seat on a challenge board. ${lens}
${PRIORITY}
${STATE}
Research: ${JSON.stringify(pack)}
Return challenges, at most 4 moves (each with evidence, a falsifier and a 14-day test that fits the hard constraints), and the ONE research gap that most limits your conclusions (answerable from public Instagram or first-party pages). Write no files.`,
    { ...M, effort: 'xhigh', agentType: AG.board, label: `seat:${key}`, phase: 'Challenge', schema: SEAT }),
  (s, [key]) => {
    if (!s) return null
    const seat = { seat: key, ...s }
    if (key === 'skeptic') return { seat, directed: null }
    const g = s.research_gap
    return agent(`Directed research for ${WHAT}. Answer this one question raised by the ${key} seat: ${g.question}
Why it matters: ${g.why}. Start here: ${g.where_to_look}.
${IG}
${ACCESS}
${PRIOR}
Answer it or say plainly that public IG data cannot answer it. Write no files.`,
      { ...M, effort: 'high', agentType: AG.research, label: `directed:${key}`, phase: 'Directed research', schema: RESEARCH })
      .then(d => ({ seat, directed: d && { seat: key, question: g.question, ...d } }))
  })
const seatOut = runs.filter(Boolean).map(r => r.seat)
const directed = runs.filter(Boolean).map(r => r.directed).filter(Boolean)
if (seatOut.length < 4) log(`${4 - seatOut.length} seat(s) failed`)

phase('Verdict')
const md = await agent(`Write the verdict as one complete markdown document titled "Instagram competitors: Alt. Ego (${TODAY})". Return the full markdown as your final text. Do NOT write any file: PRISM saves it.
Open with what the board could NOT resolve. Then moves ranked under (1) business model, (2) brand and marketing, (3) product, pairing each product move with its brand move. Each move: evidence (account + dated source), falsifier, 14-day test. A move survives only if the skeptic's challenges against its evidence were answered by the directed research; otherwise list it as unproven. Drop or flag any move that breaks a hard constraint below. Protected dissent: quote verbatim any fatal or major challenge left unanswered, attributed to its seat. End with the competitor table (account, followers dated + source, offer, price, funnel), a "walled sources" line (what could not be read), and an evidence-quality line (share of findings verified / third_party / unverified, counted from the research below). Nothing posts or sends; Kenneth decides.
${STATE}
Research: ${JSON.stringify(pack)}
Seats: ${JSON.stringify(seatOut)}
Directed: ${JSON.stringify(directed)}`,
  { ...M, effort: 'xhigh', agentType: AG.board, label: 'verdict', phase: 'Verdict' })

const conf = { verified: 0, third_party: 0, unverified: 0 }
for (const r of [...pack, ...directed]) for (const f of (r.findings || [])) conf[f.confidence] = (conf[f.confidence] || 0) + 1
return { verdict_md: md, research_streams: pack.length, seats: seatOut.length, directed: directed.length, confidence: conf }

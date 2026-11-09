export const meta = {
  name: 'outcry-coffee-people',
  description: 'Find people in the NYC/NJ metro Kenneth can genuinely connect with over coffee: mine the CRM for warm ones, search four lanes for new ones by real shared ground, verify each adversarially, draft a short ask (never sent), board',
  whenToUse: 'OUTCRY seat when Kenneth wants real 1:1 connections, not a send batch',
  phases: [
    { title: 'Mine', detail: 'warm people already in the CRM' },
    { title: 'Search', detail: '4 lane finders, public sources (sonnet)' },
    { title: 'Verify', detail: 'try to refute each person (opus)' },
    { title: 'Draft', detail: 'contact file + one short ask each' },
    { title: 'Board' },
  ],
}

// args: { today: 'YYYY-MM-DD', max_people?: 25 }
const A = args || {}
const TODAY = A.today
const MAX = A.max_people == null ? 25 : A.max_people
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const OUTBOX = `areas/network/outbox/${TODAY}-coffee/`
const BOARD = `os/career/${TODAY}-coffee-list.md`
const X = { agentType: 'extro' }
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

const WHO = `Kenneth: sophomore at Seton Hall (South Orange NJ), BS Mathematical Finance, class of 2029; co-VP of the Hall Street Fund (SHU student fund); founder of Auctus Systems & Ops (AI ops consulting) and Alt. Ego (identity app); M&A sourcing intern at Acquisition Network. Interests, his words: basketball (UHouston/Timberwolves fan), Indian filmography/music, philosophy/psychology, sprint/strength training, competitive chess. Career target: S&T at a bank or asset manager. Claims about him come only from bin/resume/content.py; nothing else gets stated.`
const GENUINE = `Genuine = a specific shared thing you can source (same school or program, same path from math/finance into markets, same sport or chess at a real level, writes publicly on philosophy/psychology and markets, builds in AI ops or self-development), plus a reason the person would enjoy the coffee too. Within reach: works or lives in NYC, Jersey City/Hoboken or northern NJ. Junior to mid-level people say yes to coffee most; bank MDs get flagged (the MD call-ask gate holds them).`
const NO = `Public sources only: firm bios, school and news pages, FINRA BrokerCheck (api.brokercheck.finra.org/search/individual?query=<name>&wt=json), podcasts, Substack/X, event pages. Never log in to or automate LinkedIn; a LinkedIn URL from search is a lead that needs a second public source. Dedupe: \`grep -ril "<last name>" areas/network/contacts areas/network/alumni\` and set in_crm_slug. Never fabricate a person, role or email.`

const PEOPLE = {
  type: 'object',
  properties: {
    people: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, role: { type: 'string' }, org: { type: 'string' }, city: { type: 'string' },
          level: { type: 'string', enum: ['peer', 'junior', 'mid', 'senior', 'md'] },
          overlap: { type: 'string', description: 'the specific shared thing, with its source' },
          why_coffee: { type: 'string', description: 'what Kenneth learns and what he can give' },
          sources: { type: 'array', items: { type: 'string' } },
          channel_hint: { type: 'string' }, in_crm_slug: { type: 'string' },
        },
        required: ['name', 'role', 'org', 'city', 'level', 'overlap', 'why_coffee', 'sources'],
      },
    },
  },
  required: ['people'],
}
const VERDICTS = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, keep: { type: 'boolean' }, reason: { type: 'string' },
          role_confirmed: { type: 'string', description: 'current role + the source that proves it, dated' },
          overlap_true: { type: 'boolean' }, held: { type: 'string', description: 'gate that holds the ask, or empty' },
        },
        required: ['name', 'keep', 'reason', 'overlap_true'],
      },
    },
  },
  required: ['verdicts'],
}
const DRAFTS = {
  type: 'object',
  properties: {
    drafts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, contact_file: { type: 'string' }, draft_file: { type: 'string' },
          channel: { type: 'string', enum: ['shu_email', 'linkedin_note', 'in_person_event', 'held'] },
          words: { type: 'number' }, slop_ok: { type: 'boolean' },
        },
        required: ['name', 'contact_file', 'channel', 'slop_ok'],
      },
    },
  },
  required: ['drafts'],
}

const LANES = [
  ['Seton Hall / Stillman people in NYC markets seats', 'SHU and Stillman alumni in S&T, asset management, trading or markets research, ideally graduated 2015-2025. Sources: SHU and Stillman news, Hall Street Fund / SMIF pages, SHU athletics alumni, firm bios, FINRA. Read areas/network/alumni/ first so you add people, not duplicates'],
  ['Same path, different school', 'traders, salespeople and PMs in NYC who came up through math/applied math/financial math, who played a sport seriously (sprinting, basketball, lacrosse) or play rated chess, or who write publicly on philosophy/psychology and markets'],
  ['Builders Kenneth would trade notes with', 'NYC/NJ founders and operators in AI implementation for small and mid-sized firms (peers, never Auctus prospects) and in self-development / identity / consumer AI (Alt. Ego peers or would-be advisors), plus student founders at Columbia, NYU, Stevens, Princeton, Rutgers, NJIT'],
  ['Rooms where coffee happens', `NYC/NJ events between ${TODAY} and the end of January 2027: markets and finance-club mixers, SHU NYC alumni events, SEO/MLT events, founder breakfasts on Luma, AI and fintech meetups. Return the named hosts or speakers as people, with the event in channel_hint`],
]

phase('Mine')
const mined = await agent(`Mine the CRM for people Kenneth should have coffee with first. Scan areas/network/contacts/ and areas/network/alumni/ (grep, don't read every file): people who replied, took a call, or share real ground, located in NYC/NJ, not cut, dead or blocked, and with no unsent first-touch draft already queued (those belong to their pack). Return the best ${Math.min(10, MAX)} with the overlap and why_coffee filled from the file; set in_crm_slug. Write nothing.
${WHO}
${GENUINE}`,
  { ...X, model: 'opus', effort: 'medium', label: 'mine-crm', phase: 'Mine', schema: PEOPLE })

phase('Search')
const found = await par(LANES.map(([lane, brief]) => () =>
  agent(`Find up to 8 people Kenneth could genuinely connect with over coffee. Quality over count: 3 real ones beat 8 thin ones.
Lane: ${lane}. ${brief}.
${WHO}
${GENUINE}
${NO}
Return people only, write nothing.`,
    { ...X, model: 'opus', effort: 'medium', label: `search:${lane}`, phase: 'Search', schema: PEOPLE })))

// one owner per person across lanes (barrier is deliberate: verify is the expensive step)
const norm = s => String(s || '').toLowerCase().replace(/[^a-z ]+/g, '').trim()
const byName = new Map()
for (const p of [...((mined && mined.people) || []).map(p => ({ ...p, warm: true })), ...found.filter(Boolean).flatMap(r => r.people)]) {
  const k = norm(p.name)
  if (k && !byName.has(k)) byName.set(k, p)
}
const pool = [...byName.values()].slice(0, MAX + 10)
if (byName.size > pool.length) log(`${byName.size - pool.length} people beyond the verify cap were dropped`)
const batches = []
for (let i = 0; i < pool.length; i += 5) batches.push(pool.slice(i, i + 5))

phase('Verify')
const verdicts = await par(batches.map((b, i) => () =>
  agent(`Try to refute each person below. Default to keep:false when unsure. Check: the person exists; the current role is proven by a source dated within ~12 months; they are in NYC/NJ reach; the stated overlap is true and specific (not a stretch like "both like finance"); they are not a duplicate or cut/dead in the CRM. Set held for a bank MD (MD call-ask gate) or any other gate. CRM people (warm) still need the role check.
${NO}
People: ${JSON.stringify(b)}
Write nothing.`,
    { ...X, model: 'opus', effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: VERDICTS })))
const vmap = new Map(verdicts.filter(Boolean).flatMap(v => v.verdicts).map(v => [norm(v.name), v]))
const kept = pool.filter(p => { const v = vmap.get(norm(p.name)); return v && v.keep && v.overlap_true }).slice(0, MAX)
  .map(p => ({ ...p, verdict: vmap.get(norm(p.name)) }))
log(`${kept.length} of ${pool.length} people survived verification`)
const dbatches = []
for (let i = 0; i < kept.length; i += 5) dbatches.push(kept.slice(i, i + 5))

phase('Draft')
const drafted = await par(dbatches.map((b, i) => () =>
  agent(`For each verified person: create or update the contact file per areas/network/CRM-SPEC.md (append to an existing file, never duplicate; frontmatter values bare, no inline # comments), then write one coffee ask into ${OUTBOX}<slug>.md. Nothing sends; Kenneth sends by hand.
Ask rules: about them first (their path or work, one sourced specific), then the shared thing, then Kenneth in one line ("I'm a sophomore at Seton Hall studying Mathematical Finance" plus at most one fact from bin/resume/content.py), then the ask: coffee near them or a short call, naming Monday, Wednesday or Friday, and "I can work around your schedule." Email <= 90 words; LinkedIn note <= 300 characters. S&T/markets people: email only from kenneth.lionel@student.shu.edu and only to a verified address, else a LinkedIn note. Lead with the school/academic path for markets people; a hobby can be the second line, never the hook. Avoid "quick call", "quick chat", "15-minute", "if you have time", "shift", lists of three. Held people get a contact file and channel held, no ask.
Score each draft once with the deterministic /slop scorer (see .claude/skills/slop) and fix any flag.
People: ${JSON.stringify(b)}`,
    { ...X, model: 'opus', effort: 'medium', label: `draft:${i + 1}/${dbatches.length}`, phase: 'Draft', schema: DRAFTS })))
const drafts = drafted.filter(Boolean).flatMap(d => d.drafts)

phase('Board')
await agent(`Write the coffee list to ${BOARD} (new file). Order: warm CRM people first, then new people by strength of overlap. Per row: name, role/org, city, the shared thing (one line, sourced), why coffee, channel, draft path, held reason if any. Then the event list (lane 4) with dates. Open with three lines: how many are ready to send, the best three to start with and why, and that nothing has been sent.
People: ${JSON.stringify(kept)}
Drafts: ${JSON.stringify(drafts)}`,
  { ...X, model: 'opus', effort: 'low', label: 'board', phase: 'Board' })

return {
  board: BOARD,
  outbox: OUTBOX,
  counts: { pool: pool.length, kept: kept.length, drafted: drafts.filter(d => d.channel !== 'held').length, held: drafts.filter(d => d.channel === 'held').length },
  top: kept.slice(0, 8).map(p => ({ name: p.name, org: p.org, overlap: p.overlap, warm: !!p.warm })),
}

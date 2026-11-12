export const meta = {
  name: 'outcry-common-ground',
  description: 'Find people at S&T firms who share Kenneth\'s hobbies and interests (chess, basketball, lacrosse, sprint/strength, Tamil, Indian film/music, philosophy/psychology, school ties), verify each against a source, dedupe vs the CRM, file contacts and draft openers. Drafts only.',
  whenToUse: 'OUTCRY seat when Kenneth wants shared-interest networking leads at banks and S&T firms (Kenneth 11-11/11-12: "find people that have common hobbies or interests as me in each of those companies and S&T companies", "create a workflow for this"). Public web only; LinkedIn logged-in searching stays with extro interactively.',
  phases: [
    { title: 'Sweep', detail: 'interest lanes x firms, public web only' },
    { title: 'Verify', detail: 'source shows the interest, current seat, CRM dedupe' },
    { title: 'Confirm', detail: 'current seat for stored leads (BrokerCheck + public pages)' },
    { title: 'File', detail: 'CRM contacts (crm: st) + leads store + board section + S&T workbook rebuild' },
  ],
}

// args: { today: 'YYYY-MM-DD', board: 'os/career/<date>-common-ground.md', max_parallel?: 3, extra_firms?: [],
//         pending?: [ {name, firm, interest, source_url, seat} ]  <- `py -3 bin/career/common_ground.py pending --max 48` }
// v2 2026-11-12 (Kenneth: "continue this workflow and add them to the S&T tracker ... integrated in the outcry crm"):
// the store os/career/common-ground/leads.json is the single list; the workbook's "Common Ground" tab renders it.
const A = args || {}
const TODAY = A.today
const BOARD = A.board || 'os/career/2026-11-11-common-ground.md'
if (!TODAY) throw new Error('pass args.today as YYYY-MM-DD')
const MAXP = A.max_parallel || 3
async function par(thunks) {
  const out = new Array(thunks.length).fill(null)
  let next = 0
  const worker = async () => { while (next < thunks.length) { const k = next++; try { out[k] = await thunks[k]() } catch (e) { out[k] = null } } }
  await Promise.all(Array.from({ length: Math.min(MAXP, thunks.length) }, worker))
  return out
}
const X = { agentType: 'extro', model: 'opus' }

const APPLIED = ['BBVA', 'BNP Paribas', 'RBC Capital Markets', 'Scotiabank', 'Trillium Trading', 'Bank of China (US)', 'Kalshi', 'Gemini']
const BANKS = ['JPMorgan (north star: JPM and JPM Asset Management S&T)', 'Goldman Sachs', 'Morgan Stanley', 'Citi', 'Bank of America', 'Barclays', 'Deutsche Bank', 'UBS', 'Wells Fargo', 'Jefferies', 'Mizuho', 'MUFG', 'SMBC', 'Nomura', 'HSBC', 'Societe Generale', 'Natixis', 'BMO', 'TD Securities', 'CIBC', 'BNY', 'State Street']
const PROP = ['Jane Street', 'SIG', 'Optiver', 'IMC', 'DRW', 'Citadel Securities', 'Hudson River Trading', 'Flow Traders', 'Virtu', 'Jump Trading', 'Two Sigma', 'BlackRock (trading)', 'Balyasny']
const FIRMS = [...APPLIED, ...BANKS, ...PROP, ...(A.extra_firms || [])]

const KENNETH = `Kenneth's interests, the ONLY ones to match on: competitive chess (2x high-school chess champion); basketball (plays; Houston Cougars and Minnesota Timberwolves fan); lacrosse (plays); sprint and strength training; Indian film and music; fluent Tamil; philosophy and psychology. School tie: Seton Hall / Stillman, BS Mathematical Finance (class of 2029).`

const RULES = `Rules: public web only (WebSearch/WebFetch, firm pages, league and athletics sites, press). Do NOT log in to or automate LinkedIn; a public LinkedIn URL found through search may be cited. Every person needs a URL that shows BOTH the firm and the shared interest (or two URLs, one each). NEVER infer an interest, a language or a heritage from a name, photo, school or ethnicity: no source, no row. Prefer New York seats in sales, trading, markets, or trading-adjacent roles; record the seat verbatim. Record the source year; anything older than 2023 is "old: confirm seat". Names already in os/career/common-ground/leads.json, on ${BOARD}, or in areas/network/contacts / areas/network/alumni are skipped (check with grep before returning them). Write nothing.`

const CAND = {
  type: 'object',
  properties: {
    people: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, firm: { type: 'string' }, seat: { type: 'string', description: 'verbatim title/desk, or "not stated"' },
          city: { type: 'string' },
          interest: { type: 'string', enum: ['chess', 'basketball', 'lacrosse', 'sprint_strength', 'tamil', 'indian_film_music', 'philosophy', 'psychology', 'houston_minnesota', 'seton_hall', 'other'] },
          evidence: { type: 'string', description: 'short quote or fact from the source showing the interest' },
          source_url: { type: 'string' }, firm_url: { type: 'string', description: 'second URL for the firm if the interest source does not show it' },
          source_year: { type: 'string' }, linkedin_url: { type: 'string' },
        },
        required: ['name', 'firm', 'seat', 'interest', 'evidence', 'source_url', 'source_year'],
      },
    },
    channels: { type: 'array', items: { type: 'string' }, description: 'recurring events/leagues/programs where Kenneth could meet these people (name, date, URL)' },
    zero_firms: { type: 'array', items: { type: 'string' }, description: 'firms searched with nothing found' },
  },
  required: ['people', 'channels', 'zero_firms'],
}

const LANES = [
  ['chess', `Corporate chess: North American Corporate Chess League recaps (chess.com Charlotte Chess Center blog, nacclnews.chess.stream), NYC Corporate Chess League write-ups (ChessBase India, chess.com, US Chess), FIDE World Corporate Chess Championship team pages (worldcorporate.fide.com), the IEX traders' tournament, firm chess clubs, US Chess/FIDE titled players whose bios name a firm. Find the players by firm, with board/team evidence.`],
  ['athletics', `Former college or pro athletes in basketball, lacrosse, and track (sprint) now at these firms: college athletics "where are they now" and alumni-career-day pages, Premier Lacrosse League / MLL day-job features, charity basketball tournaments (Net Gain at NYU, Fintech Takes 3v3), Business Insider "best X players on Wall Street" lists, firm careers profiles. University of Houston and University of Minnesota alumni in S&T count as the Cougars/Timberwolves tie.`],
  ['culture_mind', `Tamil / South Indian and Indian film or music, and philosophy or psychology: bank ERG and heritage-month events that NAME speakers (South Asian networks), Tamils in Finance and the Canadian Tamil Professionals Association panels (strong for RBC and Scotiabank), FeTNA and NJ/NY Tamil Sangam boards listing a finance employer, Carnatic or Indian-music performers whose bios name a bank, philosophy/psychology alumni spotlights at colleges naming a trading seat. A Tamil or Indian tie must be self-stated in the source.`],
  ['applied_firms', `Depth on the firms Kenneth has applied or is applying to: ${APPLIED.join(', ')}. Every interest above, every source type above, plus firm press releases, team pages and employee stories. For each of these firms, either return people or list it in zero_firms with what you searched.`],
]

phase('Sweep')
const swept = await par(LANES.map(([key, how]) => () =>
  agent(`Find people who share an interest with Kenneth at S&T firms.\n${KENNETH}\nFirms: ${FIRMS.join('; ')}.\nLane "${key}": ${how}\n${RULES}\nQuality over count: 10 sourced people beat 30 thin ones. Today is ${TODAY}.`,
    { ...X, effort: 'medium', label: `sweep:${key}`, phase: 'Sweep', schema: CAND })))
const ok = swept.filter(Boolean)
if (ok.length < LANES.length) log(`${LANES.length - ok.length} sweep lane(s) returned nothing`)

const norm = s => String(s || '').toLowerCase().replace(/[^a-z]+/g, ' ').trim()
const seen = new Map()
for (const p of ok.flatMap(r => r.people)) {
  const k = norm(p.name) + '|' + norm(p.firm).split(' ')[0]
  if (!seen.has(k)) seen.set(k, p)
}
const people = [...seen.values()]
const channels = [...new Set(ok.flatMap(r => r.channels))]
const zero = [...new Set(ok.flatMap(r => r.zero_firms))]
log(`${people.length} unique people, ${channels.length} channels, ${zero.length} zero-firm notes`)
const PENDING = Array.isArray(A.pending) ? A.pending : []

const VER = {
  type: 'object',
  properties: {
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, firm: { type: 'string' }, seat: { type: 'string' }, city: { type: 'string' }, interest: { type: 'string' },
          evidence: { type: 'string' }, source_url: { type: 'string' }, source_year: { type: 'string' }, linkedin_url: { type: 'string' },
          verdict: { type: 'string', enum: ['keep', 'keep_old', 'drop'] }, reason: { type: 'string' },
        },
        required: ['name', 'firm', 'interest', 'source_url', 'verdict', 'reason'],
      },
    },
  },
  required: ['rows'],
}
const batches = []
for (let i = 0; i < people.length; i += 12) batches.push(people.slice(i, i + 12))
phase('Verify')
const ver = !batches.length ? [] : await par(batches.map((b, i) => () =>
  agent(`Adversarially verify these ${b.length} shared-interest leads for Kenneth. For each: open source_url (and firm_url) and confirm the page names this person, the firm, and the interest. Drop it if the interest is inferred rather than stated, if the page doesn't name the person, or if grep finds the name already in ${BOARD}, areas/network/contacts or areas/network/alumni. keep_old = sourced but older than 2023 or seat unconfirmed. Correct the seat if the page says otherwise. Assume at least a quarter of these are wrong until shown otherwise.\n${KENNETH}\nRows: ${JSON.stringify(b)}`,
    { ...X, effort: 'high', label: `verify:${i + 1}/${batches.length}`, phase: 'Verify', schema: VER })))
const rows = ver.filter(Boolean).flatMap(v => v.rows)
const kept = rows.filter(r => r.verdict !== 'drop')
log(`${kept.length} kept of ${rows.length} checked (${rows.filter(r => r.verdict === 'drop').length} dropped)`)
if (ver.some(v => !v)) log(`${ver.filter(v => !v).length} verify batch(es) failed; their leads are not filed`)

const CONF = {
  type: 'object',
  properties: {
    rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' }, firm: { type: 'string', description: 'firm as given' }, firm_now: { type: 'string' },
          seat: { type: 'string', description: 'current title/desk verbatim, or ""' }, seat_source: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'moved', 'unconfirmed'] }, reason: { type: 'string' },
        },
        required: ['name', 'firm', 'verdict', 'reason'],
      },
    },
  },
  required: ['rows'],
}
const pbatches = []
for (let i = 0; i < PENDING.length; i += 12) pbatches.push(PENDING.slice(i, i + 12))
phase('Confirm')
const conf = !pbatches.length ? [] : await par(pbatches.map((b, i) => () =>
  agent(`Confirm the CURRENT employer and seat of these ${b.length} people (stored shared-interest leads; the interest itself is already sourced). For each:
1. FINRA BrokerCheck, public API, read-only: curl -s "https://api.brokercheck.finra.org/search/individual?query=<First%20Last>&hl=true&nrows=12&start=0&r=25&sort=score+desc&wt=json". Match on name AND firm; read the current employment and the registrations (Series 57 = trader, Series 7 = registered rep/sales, Series 24 = supervisor). Many quants and tech staff aren't registered: absence is not "moved".
2. Public pages: firm bios, team pages, press, conference speaker pages, a public LinkedIn result surfaced by web search (never log in to LinkedIn).
verdict: confirmed = a 2025-2026 page or BrokerCheck shows them at this firm (seat = the title/desk if stated, or the registration such as "registered: Series 57" if not). moved = a current source shows another employer (firm_now). unconfirmed = nothing current either way. Common names: require two matching facts (firm + city or firm + school), or call it unconfirmed.
Rows: ${JSON.stringify(b)}`,
    { ...X, effort: 'medium', label: `confirm:${i + 1}/${pbatches.length}`, phase: 'Confirm', schema: CONF })))
const confRows = conf.filter(Boolean).flatMap(c => c.rows)
log(`confirm: ${confRows.filter(r => r.verdict === 'confirmed').length} confirmed, ${confRows.filter(r => r.verdict === 'moved').length} moved, ${confRows.filter(r => r.verdict === 'unconfirmed').length} unconfirmed of ${PENDING.length} pending`)
if (!kept.length && !confRows.length) return { kept: 0, confirmed: 0, channels, zero }

phase('File')
const filed = await agent(`File this week's shared-interest results for Kenneth into the OUTCRY S&T CRM, the leads store and the S&T tracker. Drafts only; nothing sends.
0. FIXES FIRST: apply every item under "## Open" in os/career/common-ground/extro-fixes.md (status changes, cleared prerequisites, new contacts OUTCRY cleared), then mark each "DONE <today>" in place. Never delete an item.
1. CRM CONTACTS (areas/network/contacts/<slug>.md, format per areas/network/CRM-SPEC.md, crm: st, network: s-and-t, entry: sourced, status: cold, source: common-ground-workflow, personal_hook: "<interest>: <evidence> <url>"). Write one for every NEW row with verdict keep, for every CONFIRM row with verdict confirmed whose current seat is sales, trading, markets, or trading-adjacent at an S&T firm, AND for every row in os/career/common-ground/leads.json with status "confirmed" (already confirmed on FINRA BrokerCheck by bin/career/brokercheck_confirm.py: the seat field holds the registration type, firm and city, the note holds the CRD). Rows whose note says COMMON NAME need one more matching fact (school or city) before filing; otherwise leave them confirmed. Skip any slug that already exists (add a dated log line to it instead if it is the same person). One open contact per firm: if the firm already has a contact with an open first touch, set blocked_by to that file. Under each new contact, a draft first message in Kenneth's Oct 20 cold shape: who he is first (Seton Hall Mathematical Finance sophomore recruiting for S&T), ONE plain line on the shared interest from his side (2x high-school chess champion / plays basketball / plays lacrosse / ...), a 10-minute call ask, signed "Best, Kenneth". No em-dashes, no flattery. A LinkedIn connection note is 200 characters or fewer, counted with the sign-off, because Kenneth's LinkedIn is free and that caps invite notes at 200. Put any longer version under "## Long version" to send as a DM after they accept. Never claim a heritage or language tie the source doesn't state.
2. LEADS STORE: write every NEW row and every CONFIRM row to a temp JSON list (fields: name, title, firm, seat, interest, evidence, source_url, status, contact_slug, note) and run: py -3 bin/career/common_ground.py upsert <temp.json>. Status mapping: contact written = filed; new keep_old = confirm_seat; keep held by the gate = held; confirmed but not S&T = held; moved = moved (firm = firm_now, note the old firm); unconfirmed = confirm_seat. Then delete the temp file.
3. BOARD: APPEND "## Sweep ${TODAY} (workflow)" to ${BOARD} (never rewrite earlier sections): one table per interest for NEW rows (Firm | Person | Seat | Evidence | Source | Status), a "Seat checks" table for CONFIRM rows (Person | Firm | Verdict | Seat now | Source), then "Channels" and "Zero" (one line each).
4. TRACKER: run py -3 os/career/st-workbook/build.py (deterministic). It refreshes the Outreach Tracker from the CRM and the Common Ground tab from the store. If Excel holds the workbook it writes ST-Recruiting-Workbook.NEW.xlsx; say so.
Return: contacts created (slugs), store counts (py -3 bin/career/common_ground.py stats), workbook path written.
${KENNETH}
NEW rows: ${JSON.stringify(kept)}
CONFIRM rows: ${JSON.stringify(confRows)}
Channels: ${JSON.stringify(channels)}
Zero: ${JSON.stringify(zero)}`,
  { ...X, effort: 'medium', label: 'file', phase: 'File' })

return {
  board: BOARD,
  counts: { swept: people.length, checked: rows.length, kept: kept.length, keep_old: kept.filter(r => r.verdict === 'keep_old').length,
    pending: PENDING.length, confirmed: confRows.filter(r => r.verdict === 'confirmed').length, moved: confRows.filter(r => r.verdict === 'moved').length },
  by_interest: Object.entries(kept.reduce((m, r) => (m[r.interest] = (m[r.interest] || 0) + 1, m), {})),
  channels,
  zero,
  filed,
}

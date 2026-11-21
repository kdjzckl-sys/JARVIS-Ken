# -*- coding: utf-8 -*-
"""Content blocks. Every number traces to a file in the JARVIS repo or to
Kenneth's prior resume. Nothing invented.
# Pipeline floors re-counted 2026-09-02: deals.json 972 bmw-lane verified / 214 past `sourced`
# (67 `enterprise:` rows excluded); wow-brand/leads.csv 1,109. The page shows floors
# (970+ / 210+ / 1,100+). Re-count before every regeneration; these drift weekly.
# STANTON: won -> lost on 2026-09-01. Kenneth, 2026-09-02: "Stanton is lost, I didn't sign my first
# client yet." No client has ever been signed or charged. The closed-client line is OFF every
# AUCTUS_B list; see the note above AUCTUS_B for what replaced it and why."""

NAME = "Kenneth Lionel"
CONTACT = "Hoboken, NJ  |  917-703-1115  |  lionelke@shu.edu  |  linkedin.com/in/kenneth-lionel73"

EDU = dict(
    left="Seton Hall University, Stillman School of Business  |  South Orange, NJ",
    right="",   # was "Expected May 2029"; see the GRAD YEAR note below
    sub="Bachelor of Science in Mathematical Finance  |  GPA: 3.9 / 4.0",
    honors="Business and Service Leadership Scholarship; 2x High School Chess Champion",
)
# GRAD YEAR -- Kenneth, 2026-11-11 (JARVIS session): "remove my grad year from it all of the
# resumes for now". OFF on every page, MASTER included. "For now" = temporary: restore
# right="Expected May 2029" when he says so. Forms that ask the grad date still get the true
# answer (May 2029 / Spring 2029); the page simply omits it. Never write a different year.
# GPA -- Kenneth, 2026-11-04 (OUTCRY seat): "for my resumes all of them put expected gpa of 3.8".
# ALL variants, MASTER included. Supersedes 2026-11-03 "just for the master put 3.7" and the old
# 3.9 on every other variant. EDU_MASTER is kept as a name so make_all.py needs no change.
# 2026-11-12 (Kenneth, JARVIS session): "put the gpa on master as 3.9, remove expected", then
# asked whether the rest should match: "yes do that". ALL variants now read "GPA: 3.9 / 4.0"
# with no "Expected". Supersedes the 11-04 expected-3.8 rule above.
EDU_MASTER = dict(EDU)

AUCTUS = dict(left="Auctus Systems & Ops  |  Hoboken, NJ", right="Jan 2026 – Present", sub="Founder")
# 2026-09-02, Kenneth: "Stanton is lost, I didn't sign my first client yet." The closed-client
# line came OFF every list. What replaced it is the software portfolio, which is the stronger
# founder evidence anyway and is countable in the repos rather than in a stage field:
#   Alt. Ego (52 commits) · PropSignal (74+25) · Wall Street OS (56) · Auctus client portal (17,
#   live, Stripe live) · Rev Engine / saas-lead-gen-enterprise (35) · WOW cockpit + wow-sales (12)
#   · JARVIS (1,331 commits: cockpit, voice orchestrator, agent fleet) · Auctus site (live)
# = EIGHT shipped systems. Kenneth said "7-10"; eight is the count with a deployed surface or
# real commit history (keel at 2 commits and the un-committed OpalEnergy-Solar folder are NOT
# counted). "Embedding retrieval" is real in exactly one place -- jarvis_voice/hybrid_retriever.py
# (keyword + embeddings fused by RRF) -- so it is claimed once, on the tech list, and never as a
# "vector database." Industries named are the ones with software or research behind them (M&A:
# Wall Street OS + Acquisition Network; real estate: PropSignal + the Auctus pipeline; capital
# markets: the /markets terminal + Hall Street Fund; consumer: Alt. Ego). "Electric" was in
# Kenneth's list but the only trace is an un-committed solar repo, so it stays off the page.
# "10+ industries" = 10 Mercedes gap-analysis briefs + 42 BMW vertical briefs in the wiki.
# Discovery calls are real (Stanton, BHS, EFK reached proposal/meeting) but few, so they are
# named, never counted. No client is claimed anywhere -- "for operators across ..." describes
# who the work is built for, not who has paid.
AUCTUS_B = {
 "full": [
  "Founded an AI implementation consultancy building custom software, automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products, sold on a build fee plus a monthly retainer.",
  "Built the outbound engine end to end — sourcing, decision-maker verification, and multi-channel outreach — producing 970+ verified NJ/NY targets and advancing 210+ into active outreach.",
  "Shipped 8 working systems — an M&A deal-origination platform, a real-estate distress-scoring engine, a client portal with Stripe billing — on Node and Postgres backends, scoped from gap research across 10+ industries and discovery calls with owner-operators.",
 ],
 "short": [
  "Founded an AI implementation consultancy building custom software, automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products; built a 970+ target outbound pipeline in-house.",
  "Shipped 8 working systems — deal origination, distress scoring, a client portal with Stripe billing — on Node and Postgres backends, scoped from gap research across 10+ industries.",
 ],
 "sales": [
  "Founded an AI implementation consultancy building custom software, automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products, sold on a fixed build fee plus a monthly retainer.",
  "Built the outbound engine end to end — sourcing, decision-maker verification, and multi-channel outreach — producing 970+ verified NJ/NY targets and advancing 210+ into active outreach.",
  "Own every stage of the sale — positioning, pricing, cold email sequences and call scripts built off researched detail about the business, discovery calls, and proposals — and have carried self-sourced leads through to proposal.",
 ],
 "tech": [
  "Founded an AI implementation consultancy building custom software, automations, and agent systems for operators across M&A, real estate, capital markets, and consumer products, sold on a build fee plus a monthly retainer.",
  "Architected and shipped the outbound system on Next.js, Node, and Postgres — a multi-agent sourcing, verification, and routing pipeline that has produced 970+ verified targets and moved 210+ into active outreach.",
  "Built a deterministic evidence gate that scores and filters every lead before it can be contacted, plus an intent layer that ranks the pipeline on observed buying signals rather than static firmographics.",
  "Shipped 8 working systems to date — an M&A deal-origination platform, a real-estate distress-scoring engine, a client portal with Stripe billing, and an agent-orchestration layer with hybrid keyword and embedding retrieval — on Node, Python, and Postgres backends.",
 ],
}

ACQ = dict(left="Acquisition Network  |  Hoboken, NJ", right="Oct 2025 – Mar 2026",
           sub="Investment Banking Intern — Deal Sourcing")
# Role ENDED Mar 2026 (confirmed by Kenneth 2026-08-27) — every bullet is past tense.
# NUMBERS: 300+ screened / 100+ to pre-LOI, stated by Kenneth 2026-09-02 ("increase the ib intern
# numbers ... to 300+ & 70+ to 108", then "make it 100+ instead of 108"). They replace the
# 150+/70+ carried from his prior resume; same provenance class (his statement), no repo file.
ACQ_B = {
 "full": [
  "Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working through CIMs, P&Ls, and full financial statements to assess business quality, earnings durability, and acquisition fit.",
  "Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings, weighing downside and upside drivers, and prioritizing the pipeline against mandate criteria.",
 ],
 "deep": [
  "Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials, working through CIMs, P&Ls, and full financial statements to assess business quality, earnings durability, customer concentration, and acquisition fit.",
  "Advanced 100+ opportunities to the pre-LOI stage by synthesizing diligence findings, weighing downside and upside drivers, and prioritizing the pipeline against mandate criteria.",
  "Held the sector-level view behind sourcing decisions — where fragmentation, succession risk, and multiple spreads made a vertical worth working — and translated it into the week's target list.",
 ],
 # TWO BULLETS MINIMUM (Kenneth, 2026-09-21) -- this was one sentence with a semicolon
 # joining the two claims already in "full". Split back apart; no claim added.
 "short": [
  "Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials via CIMs, P&Ls, and full financial statements.",
  "Advanced 100+ opportunities to the pre-LOI stage, prioritizing the pipeline against mandate criteria.",
 ],
}

WOW = dict(left="WOW Brand  |  New York, NY", right="May 2026 – Aug 2026",  # Kenneth 2026-11-02: ended Aug, ran May-Aug
           sub="Business Development Intern — Outbound")
WOW_B = {
 "full": [
  "Rebuilt guest acquisition from manual prospecting into a systematic sourcing process, growing the verified pool of NY small-business owners from 61 to 1,100+ — every record carrying a named owner, a direct phone line, and a sourced hook.",
  "Built the packaging process behind 1,100+ individually researched outreach packets — invite email plus call script, each grounded in a specific detail about that owner's business — replacing the generic-template motion the team ran by hand.",
 ],
 # "closed" added 2026-11-02 (OUTCRY) for the STRATEGY page only. The $3M+ is Kenneth's own
 # statement, verbatim: "i closed 3M+ in payment processing for WOW" and "all of it is true",
 # both on 2026-11-02. Same provenance class as the Acquisition Network 300+/100+ figures. No
 # repo file backs it. Kept as its own key so no standing page picks it up silently.
 "closed": [
  "Closed $3M+ in payment processing.",
  "Rebuilt guest acquisition from manual prospecting into a systematic sourcing process, growing the verified pool of NY small-business owners from 61 to 1,100+ — every record carrying a named owner, a direct phone line, and a sourced hook.",
 ],
 "short": [
  "Rebuilt guest acquisition from manual prospecting into a systematic sourcing process, growing the verified pool of NY small-business owners from 61 to 1,100+.",
  "Built the packaging behind 1,100+ individually researched outreach packets — invite email plus call script, each grounded in a specific detail about that owner's business.",
 ],
}

# Name corrected 2026-11-04: Kenneth confirmed the org is John Gaiters' Unity Brands Management LLC
# (Unity Conference / Unity Summit, NW Arkansas; proceeds to Trendsetters Foundation). The old
# "Unity Management Co." was not its real name. Sources: os/career/linkedin/2026-11-04-*.md.
UNITY = dict(left="Unity Brands Management / Trendsetters Foundation  |  Fayetteville, AR (Remote)",
             right="Sep 2026 – Present",
             sub="Executive Assistant; Founding Father, Unity at Seton Hall")
# Written from EXACTLY what Kenneth stated (2026-09-01), verbatim: "All I'm doing is just
# optimize what tasks to worry about, what we can push off for later etc so we can expand to
# chartered clubs for university the first being Seton Hall university." Same discipline as
# SHU_FIN: his account is the only source. NOT claimed, because he has not said so: headcount
# supported, number of clubs, budget, calendar/travel ownership, any outcome of the expansion
# (it has not happened yet), or a city — he has not given a location, so the entry
# carries no city/state rather than an invented one.
# THE CLUB IS NOT CHARTERED YET. Kenneth 2026-09-01: "a club I'm trying to get chartered on
# campus." "Founding Father" is his real title and is accurate for a chapter in formation, but
# the bullet must stay in-progress ("carrying it through the university's chartering process")
# and must never read as an existing recognized organization. Do not upgrade it to "chartered",
# "founded", or "established" until Seton Hall actually grants the charter -- that is a
# checkable claim about a specific university, which makes it the worst kind to get wrong.
# Both organizations are UNVERIFIED in the wiki ([[unity-brands-management]],
# [[trendsetters-foundation]]) — no open source identifies them. Do not enrich these
# bullets from a same-named org's website; that is fabrication with extra steps.
UNITY_B = {
 "full": [
  "Triage the executive task list into what the team acts on now and what defers, concentrating leadership attention on the work gating the organization's expansion into university chartered clubs.",
  "Founding Father of the Seton Hall chapter, the program's first, and carrying it through the university's chartering process.",
 ],
 "short": [
  "Triage the executive task list into immediate versus deferred work, focusing leadership attention on the expansion into university chartered clubs.",
  "Founding Father of the Seton Hall chapter, the program's first, and carrying it through the university's chartering process.",
 ],
}

# ---- MASTER restructure, 2026-11-03 (Kenneth) ------------------------------------------
# Kenneth split the Unity entry in two: the job (Executive Assistant) stays under Professional
# Experience, and Founding Father moves to Leadership as its own entry.
# Partnership decks, stated by Kenneth 2026-11-03, verbatim: "2 partnership decks for Fortune
# 100/500 companies that got closed under Unity". Companies are NOT named (he did not name
# them). "Fortune 100 and Fortune 500" reads his "100/500" as one of each -- confirm if wrong.
UNITY_MASTER = dict(UNITY, sub="Executive Assistant")
UNITY_MASTER_B = [
  "Built 2 partnership decks for Fortune 100 and Fortune 500 companies; both partnerships closed.",
  UNITY_B["short"][0],
]
# Founding Father, now a Leadership entry. Same date range as the Unity role it came out of.
# Second bullet: the six-seat board is Kenneth's own 2026-09-17 decision (memory:
# project_unity_trendsetters, "Unity officer application"). STILL NOT CHARTERED -- keep the
# in-progress wording until Seton Hall grants it (see the UNITY note above).
UNITY_LEAD = dict(left="Unity Trendsetters at Seton Hall  |  South Orange, NJ",
                  right="Sep 2026 – Present", sub="Founding Father, President")  # title per Kenneth's LinkedIn, 2026-11-04
UNITY_LEAD_B = [
  "Founding Father of the Seton Hall chapter, the program's first, and carrying it through the university's chartering process.",
  "Designed the chapter's six-seat officer board, consolidating eight proposed roles and adding a Head of Communications to own outreach beyond social media.",
]
# Entrepreneurship Club. Title as on his LinkedIn headline ("Head of Partnerships &
# Sponsorship @ Entrepreneurship Club"); start Sep 2026 (Kenneth, 2026-11-03).
# Numbers trace to the E-Club campaign: 69 contacts with crm: entrepreneurship /
# campaign: eclub-ai-speakers-2026-10 in areas/network/contacts/, and 45 emails sent from SHU
# Outlook on 2026-10-20. The event was POSTPONED -- never claim it happened or name a turnout.
ECLUB = dict(left="SHU Entrepreneurship Club  |  South Orange, NJ", right="Sep 2026 – Present",  # name per Kenneth's LinkedIn, 2026-11-04
             sub="Head of Partnerships & Sponsorship")
ECLUB_B = [
  "Lead the club's partnerships and sponsorship, building a 69-contact pipeline of founders and operators for its AI-for-startups speaker event.",
  "Run that outreach end to end from a tracked CRM — 45 invitations, follow-ups, and first touches sent, each with a scheduled next touch.",
]
# WOW on MASTER leads with the close. $3M+ is Kenneth's statement (2026-11-02, restated
# 2026-11-03: "Add the 3M+ in payment processing fee closed"). The "by ..." clause is lifted
# from his own LinkedIn description of the role (identifying prospective clients, presenting
# WOW Brand's payment solutions, assessing business needs) -- no new claim.
WOW_B["master"] = [
  "Closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.",
  "Rebuilt guest acquisition into a systematic sourcing process, growing the verified pool of NY small-business owners from 61 to 1,100+.",
]
# MASTER-only TIGHT bullets, 2026-11-03. The restructure overflowed one page by 4 lines at the
# 8.75pt floor even with FOMC out. Each bullet below is the shared bullet compressed until its
# one-or-two-word orphan line goes away -- same claims, same numbers, nothing added or removed.
# Measured line savings: one each. Shared lists are untouched, so no other page moves.
AUCTUS_B["master"] = [
  AUCTUS_B["short"][0],
  "Shipped 8 working systems — deal origination, distress scoring, a Stripe-billed client portal — on Node and Postgres, scoped from research across 10+ industries.",
]
ACQ_B["master"] = [
  "Screened 300+ lower middle-market targets across manufacturing, automotive, transportation, and legacy industrials via CIMs and financials.",
  ACQ_B["short"][1],
]
# Stock pitches, Kenneth 2026-11-03: "2 stock pitches for SMIF and 2 for Hall Street Fund and 1
# for Point 72 & 1 for Balyasny"; SMIF = BlackRock + GE Vernova (his words).
#   Balyasny = the BAM Fall 2026 Stock Pitch: long STRL, model v7 target $645 (+20.8%) on 2027E
#     P/E, cross-checked by DCF and EV/EBITDA; Kenneth owned slides 9-12 (comps, 2027
#     estimates, valuation, probability-weighted return). os/career/strl-valuation/.
#   Point72 = Li Auto, Buy, $76.58 DCF target, peers BYD/NIO/XPeng -- from his LinkedIn project.
#   Hall Street Fund = Merck (the 200-share allocation) + Northrop Grumman (os/career/hsf, the
#     NOC first-review deck). SMIF and HSF are DIFFERENT programs per Kenneth.
PITCHES = dict(left="Equity Research & Stock Pitches  |  Seton Hall University",
               right="Oct 2025 – Present", sub="6 Pitches — Balyasny, Point72, SMIF, Hall Street Fund")
PITCHES_B = [
  "Balyasny Fall 2026 Stock Pitch: long Sterling Infrastructure (STRL), $645 target (+20.8%); built the comps, estimates, and valuation.",
  "Point72 case study: Buy on Li Auto (LI) with a $76.58 DCF target, built from a three-statement model and peer comps (BYD, NIO, XPeng).",
  "Pitched BlackRock (BLK) and GE Vernova (GEV) to the Seton Hall SMIF, and Merck & Co. (MRK) and Northrop Grumman (NOC) to the Hall Street Fund.",
]
# Ventures, Kenneth 2026-11-03: "Projects you can list all my venture ideas etc." Source:
# os/forge/ventures/registry.json. Auctus and Alt. Ego are already experience entries; FOMC
# and Trading Floor have their own entries; Interview Desk, Sales Trainer and the Rate
# Exposure Diagnostic are personal or Auctus-internal tools, so they are left off.
# Several are concept-only (Holdfast, the dating app) -- the sub line says "concept to
# working build" so nothing reads as shipped or as having users. No user or revenue claims.
VENTURES = dict(left="Venture Portfolio  |  Independent", right="Jan 2026 – Present",
                sub="Founder-Led Ventures, from Concept to Working Build")
VENTURES_B = [
  "Fintech and real estate: Wall Street OS (M&A deal origination), PropSignal (distressed-property signals), Rev Engine (lead-generation SaaS), Tempo (sales-cycle compression), ListingAI, re-lead-ai, and ReviveIQ (brokerage tools), and The Student as a Stock (human-capital valuation).",
  "AI and impact: Keel (approval-gated AI executive assistant), FRIDAY (live meeting copilot), WARRANT (EU Cyber Resilience Act compliance), Holdfast (first-year retention, Hult Prize 2027 entry), and an AI-matched dating app for autistic adults.",
]

SHU_FIN = dict(left="Seton Hall University, Accounts Payable  |  South Orange, NJ",
               right="Oct 2025 – Apr 2026",
               sub="Student Intern Worker, Finance Office")
SHU_FIN_B = {
 # Written from EXACTLY two things Kenneth stated (2026-08-27): (1) paperwork filing and
 # printing, (2) managed all vendor invoices going in and out. The public posting for this
 # role lists only "filing, sorting, collating documents, maintaining records, light office
 # duties, running errands" — the invoice ownership is his, not the posting's, so it leads.
 # NOT claimed, because he has not said so: Unimarket/Banner Finance system names, W-9/1099
 # handling, reconciliations, journal entries, budget reporting, or any volume figure.
 # Systems + department confirmed by Kenneth 2026-08-27: worked in Accounts Payable, used
 # both Banner Finance and Unimarket. Still NOT claimed: W-9/1099 handling, reconciliations,
 # journal entries, budget reporting, or any volume figure — he has not given those.
 # Volume (70–100 invoices/day) stated by Kenneth 2026-08-27.
 "full": [
  "Processed 70–100 vendor invoices per day through Accounts Payable, inbound and outbound, working in Unimarket and Banner Finance.",
  "Ran document control for the invoice cycle — filing, printing, and collating the paperwork supporting each payment.",
 ],
 "short": [
  "Processed 70–100 vendor invoices per day through Accounts Payable, inbound and outbound, in Unimarket and Banner Finance.",
  "Ran document control for the invoice cycle — filing, printing, and collating the paperwork behind each payment.",
 ],
}

# 2026-09-18, Kenneth: "remove primerica from all my finance resumes, etc." PRIM now ships
# on SALES ONLY -- off MASTER, FINANCE, S&T, IB, BUYSIDE-SELLSIDE and AI FOUNDER. Verified at the
# PDF text layer, not just in the composition calls.
# It paid for itself: FINANCE went 8.75 -> 9.25pt (off the floor), S&T 9.25 -> 9.75, IB
# 9.25 -> 9.75. The freed room was NOT spent putting other blocks back -- measured, adding
# the FOMC third bullet to S&T cost a size step AND left more white than leaving it out.
# It stays on SALES because it is the only real ACTIVITY evidence Kenneth has: the D2D log
# is empty and the speed-dial console has one logged call ever, so 10-15 appointments and
# 100+ contacts per week are the only volume figures on that page that exist as facts.
# The one seat this genuinely costs is Munich Re re/insurance underwriting, where life
# pre-licensing was the most on-point line he had; that packet now carries a note saying so.
PRIM = dict(left="Primerica  |  Hoboken, NJ", right="Aug 2026 – Present",
            sub="Financial Services Representative — Life Insurance Pre-Licensing")
# TITLE IS DELIBERATE. Kenneth is STUDYING for the state life insurance license (stated
# 2026-09-01); he is not licensed. "Financial Advisor" / "Financial Analyst" is not
# Primerica's term for a pre-licensed representative, and using it is a misrepresentation
# with a regulator attached, not a resume exaggeration. Do not "upgrade" this title until
# he says the license is issued -- then it becomes Representative, and only after Series 6
# does anything advisory apply.
# Numbers are HIS, stated 2026-09-01: 10-15 appointments/week in his warm market presenting
# financial education, 100+ outbound messages/week. NOT claimed: client count (his "one to
# clients" was ambiguous and a 1-2 client figure is weak on paper anyway), recruits (2-3 --
# deliberately omitted, see below), commissions, or assets touched.
# RECRUITS ARE OMITTED ON PURPOSE. Primerica pays override income on recruits' production,
# which is the exact feature that makes recruiters read the firm as MLM-adjacent. Putting
# "recruited 2-3" on a finance resume volunteers that read. The appointment and outbound
# numbers are the strong, non-loaded half of the same work. See [[primerica]].
PRIM_B = {
 "full": [
  "Present personal finance and financial-literacy education to households across a self-sourced warm market, running 10–15 appointments per week.",
  "Generate that appointment flow personally at 100+ outbound contacts per week, while completing state life insurance pre-licensing.",
 ],
 "short": [
  "Present personal finance and financial-literacy education across a self-sourced warm market — 10–15 appointments per week.",
  "Generate that appointment flow personally at 100+ outbound contacts per week, while completing state life insurance pre-licensing.",
 ],
}

ALTEGO = dict(left="Alt. Ego  |  Hoboken, NJ", right="Jan 2026 – Present", sub="Founder")
ALTEGO_B = {
 "full": [
  "Building a consumer identity-intelligence platform organized into three product worlds — self-assessment, structured development, and community — targeting a 2026 beta.",
  "Own product strategy, AI workflow design, and go-to-market; architected the Node and Postgres stack and shipped a V1 web app whose LLM mentor runs a tool-calling layer that schedules focus blocks and regenerates a user's weekly plan.",
 ],
 "short": [
  "Building a consumer identity-intelligence platform — self-assessment, structured development, and community — toward a 2026 beta.",
  "Own product strategy, AI workflow design, and go-to-market; architected the Node and Postgres stack behind the V1 web app.",
 ],
}

# Co-Vice President as of 2026-09-01 (Kenneth). It leads the title line: on every one of these
# pages it is the most senior thing he holds, and an elected officer seat in a student-managed
# fund is the single strongest line a sophomore can put in front of a markets reader.
# The title line is the officer seat ALONE (Kenneth, 2026-09-01). "Freshman Ambassador" went
# first -- he is a sophomore, and a freshman title beside a VP title downgrades the read -- then
# the analyst and PM seats followed: a three-role title line dilutes the one that matters, and
# the research and PM work is still fully described in the bullets, where the Merck evidence is.
# The org date range is unchanged on purpose: the promotion's effective date is not known, and
# inventing one to show progression would be a fabricated fact under areas/career/ROLE-SPEC.md.
# Officer scope stated by Kenneth 2026-09-01, verbatim: helps the Presidents with interviews for
# the analyst positions; oversees the pitches; chooses what to do for general meetings; organizes
# speaker events, office visits, networking events; oversees the fund along with other members.
# It LEADS every bullet list now -- an officer title with only IC bullets under it is the gap an
# interviewer walks straight into, and this closes it.
# Two words are load-bearing and must not drift up: "alongside the Presidents" (he assists on
# analyst interviews, he does not own hiring) and the Co- in the title (he governs WITH other
# members). "Runs recruiting" or "leads the fund" would both overstate what he said.
# NOT claimed, because he has not said so: capital or AUM figure, analyst headcount, number of
# events run, allocation/veto authority over positions.
HSF = dict(left="Hall Street Fund (Student-Managed Investment Fund)  |  South Orange, NJ",
           right="Aug 2025 – Present",
           sub="Co-Vice President")
# 2026-11-20 (Kenneth, OUTCRY seat): "Industrials is current". The research bullets below said
# "healthcare-sector" and now say "industrials", matching the MASTER title (11-03) and his LinkedIn
# headline. The Merck thesis is kept as written: it is the fund's real 200-share position.
HSF_B = {
 # The old "support portfolio management and drive improvements to the fund's research and pitch
 # process" bullet came out of every list: overseeing the pitch process is now stated outright in
 # the officer bullet, so keeping it read as the same claim twice, once weakly.
 # Holding the bullet COUNT flat did NOT hold the size -- the officer line wraps to three lines
 # where the line it replaced wrapped to two, and the fitter measures wrapped LINES, not bullets.
 # It cost MASTER and FINANCE a step each. There are two officer lines below for that reason:
 # MASTER runs the short one because it is the page with no headroom.
 "full": [
  "Oversee the fund's pitch process and general-meeting programming, interview incoming analysts alongside the Presidents, and run its speaker events, office visits, and networking nights.",
  "Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.",
  "Develop sector views from company filings, sell-side estimates, and macro data, and defend them against committee challenge.",
 ],
 "markets": [
  "Oversee the fund's pitch process and set the agenda for general meetings; interview incoming analysts alongside the Presidents; and run its external programming — speaker events, office visits, and networking nights.",
  "Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.",
  "Develop sector views from company filings, sell-side estimates, and macro data, and defend them against committee challenge.",
 ],
 # The officer bullet alone left this entry at ONE bullet on IB, SALES and AI FOUNDER.
 # The second bullet is "full"[1] verbatim -- the Merck evidence, which is the reason
 # the entry is on a finance page at all. Nothing new is claimed.
 "short": [
  "Oversee the fund's pitch process and general-meeting programming, interview incoming analysts alongside the Presidents, and run its speaker events, office visits, and networking nights.",
  "Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co.",
 ],
}

# HSF_B["buyside"] added 2026-09-18 (Kenneth: "I would want those words on there for
# buyside"). learn.py reported `portfolio` and `asset` as EVIDENCE gaps on the asset
# management / equity research niche -- the two words that NAME the audience appeared
# in no shipped bullet on any variant, including the buy-side page. They were only ever
# in comments here, left behind when "Portfolio Manager" came off the HSF title line on
# 2026-09-01.
#
# THE RULE THIS OBEYS: a keyword goes on the page only where it is the accurate word for
# work already claimed, never where it is the word a screener wants. Hall Street Fund is
# a student-managed investment FUND; a 200-share allocation to Merck is a position in
# that fund's portfolio. Naming the portfolio adds no claim -- it names the thing the
# allocation already went into. This bullet set is otherwise byte-identical to "markets".
#
# NOT DONE, and deliberately: no "portfolio management", no "position sizing", no
# "portfolio construction". He authored the thesis behind ONE allocation; he does not
# run the book. The distance between "authored the thesis behind an allocation" and
# "manages a portfolio" is exactly the distance a first follow-up question covers.
HSF_B["buyside"] = [
  HSF_B["markets"][0],
  "Produce industrials equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co. in the fund's portfolio.",
  HSF_B["markets"][2],
]
# HSF_B["master"] -- MASTER-only tight version (2026-11-03; see the AUCTUS_B["master"] note).
# Same claims as full[:2]; "allocation to Merck & Co." -> "Merck allocation" drops the orphan line.
HSF_B["master"] = [
  HSF_B["full"][0],
  "Produce industrials equity research and pitch ideas to the investment committee; authored the thesis behind a 200-share Merck allocation.",
]


# High Finance Club (Kenneth, 2026-09-02): "I was a mentee (my mentor taught me to network, how to
# build models, etc) & M&A Analyst for Oil (did the M&A analysis of ExxonMobil & Pioneer for 59.5
# billion dollars (65 billion including debt))." Deal figures are PUBLIC and checkable, so the
# page carries the record's numbers, not the recollection: $59.5B all-stock equity value,
# $64.5B enterprise value including net debt (announced 2023-10-11, closed 2024-05-03).
# NOT claimed, because he has not said so: what the analysis contained (synergies, premium,
# accretion), whether it was presented, who the mentor is, or any selection process.
# DATE: Kenneth, 2026-09-02: "I started to be active with them from Sept 2025 to present."
HFC = dict(left="High Finance Club  |  South Orange, NJ", right="Sep 2025 – Present",
           sub="M&A Analyst, Oil & Gas; Mentorship Program Mentee")
HFC_B = {
 "full": [
  "Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value) as the club's oil & gas analyst.",
  "Mentee in the club's mentorship program, coached by an assigned mentor on building financial models and networking.",
 ],
 "short": [
  "Produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources ($64.5 billion enterprise value).",
  "Coached as a mentee in the club's mentorship program on financial modeling and networking.",
 ],
}

# HFC_B["buyside"] added 2026-09-21 (Kenneth, direct instruction): on the buy-side /
# sell-side page the mentorship bullet "should be about build financial models, creating
# a pitch deck, presentation skills, equity research, etc."
#
# PROVENANCE. The original bullet carried only what he stated on 2026-09-02 -- "my mentor
# taught me to network, how to build models" -- and the note above this block records
# what was therefore NOT claimed. Pitch decks, presentation delivery and equity research
# are NEW facts, and they are sourced the same way every other number on these pages is:
# Kenneth stated them himself, 2026-09-21. Same provenance class as the Acquisition
# Network 300+/100+ figures. They are not inferred from what a mentorship program
# usually covers, and they must not be extended past the four he named.
#
# STILL NOT CLAIMED: whose deck, whether any of it was presented to an audience, who the
# mentor is, any selection process, or a coverage universe. "Coached on" is the verb --
# he was taught these, he is not claiming a delivered work product beyond the oil & gas
# analysis in the first bullet.
#
# Networking came off THIS list only, and deliberately: it is on the four other pages
# that run "short"/"full", and on a page read by an equity research or investment seat
# the four skills he named are the ones that read. Do not delete it from the other lists.
HFC_B["buyside"] = [
  HFC_B["full"][0],
  "Coached through the club's mentorship program on financial modeling, pitch-deck construction, presentation delivery, and equity research.",
]

STILLMAN = dict(left="Stillman Exchange  |  South Orange, NJ", right="Aug 2025 – Present",
                sub="Staff Writer")
# TWO BULLETS MINIMUM (Kenneth, 2026-09-21). Each list below is the SAME approved
# sentence split at its own hinge -- what is covered, then what is produced from it.
# Nothing was added: this entry has exactly two stated facts (a staff-writer beat in
# equity and macro, and a weekly thesis-driven output), and it now shows both. Do NOT
# pad it with a publication description, a readership, or an article count -- none of
# those are sourced anywhere, and this is the thinnest entry on any page.
STILLMAN_B = {
 "full": [
  "Publish equity and macro research on market-moving corporate and economic developments.",
  "Translate each into concise, thesis-driven analysis carrying an explicit view.",
 ],
 "markets": [
  "Publish equity and macro research on market-moving events — rate decisions, earnings, and policy.",
  "Translate each into concise, thesis-driven analysis on a weekly deadline.",
 ],
}

CYC = dict(left="Consult Your Community  |  South Orange, NJ", right="Aug 2025 – Present",
           sub="Business Analyst, ex-IMPACT team")
# 2026-09-02, Kenneth: "Put CYC as experience that caused me to start Auctus." Then, asked what
# the engagement showed him: "the thought process of having to do things in the best interest
# of the clients even if they don't agree with you at first; I understood the importance of
# branding most of all." The BRANDING word is on the page -- it says what the recommendations
# were about. The client's-interest-over-agreement lesson is NOT a resume claim (it is an
# interview answer; it lives in areas/career/profile.yml under blurbs.auctus_origin). Not
# claimed: that the client adopted the recommendation -- he has not said so.
CYC_B = {
 # TWO BULLETS MINIMUM (Kenneth, 2026-09-21): split at the em-dash that already joined
 # the analysis claim to the Auctus-origin claim. Same two facts, now two bullets.
 "full": [
  "Structure client analysis for the Cramer Connect engagement, turning qualitative findings into frameworks and data-informed decisions.",
  "Build the brand-strategy recommendations behind that engagement — the consulting work that led directly to founding Auctus.",
 ],
 "short": [
  "Structure client analysis for Cramer Connect, turning qualitative findings into data-informed recommendations.",
  "Build the brand-strategy recommendations behind the engagement — the consulting work that led directly to founding Auctus.",
 ],
}

# Point72 and Crowe used to exist in TWO shapes -- these full entries, and a one-line
# `PROJ` lead-bullet stub for variants with no room. PROJ was DELETED 2026-09-21 when the
# two-bullet minimum went in: a one-line project stub cannot carry two bullets, so the
# stub shape is unrepresentable under the rule. Every variant now uses the entry shape
# below. This also permanently resolves the drift risk the old comment here warned about,
# since there is only one shape left. Do not reintroduce a one-line project form.
P72 = dict(left="Point72 Equity Research Case Study  |  Seton Hall University",
           right="Oct 2025",
           sub="Team of Four — Li Auto Inc. (NASDAQ: LI)")
P72_B = {
 "short": [
  "Built a three-statement model, DCF, and comparable company analysis on Li Auto Inc. in a four-person team.",
  "Delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case.",
 ],
}

CROWE = dict(left="Crowe National Case Competition  |  Seton Hall University",
             right="Oct 2025",
             sub="Team of Four — AuraFlow")
CROWE_B = {
 "short": [
  "Developed AuraFlow's full business model and go-to-market strategy for the national case competition.",
  "Built and presented the $1.1 million budget plan behind it in a four-person team.",
 ],
}

# FOMC reaction-function engine. Added 2026-09-18 -- and it is the answer to a gap
# `bin/resume/learn.py` reported the same day: quant is the LARGEST niche on the career
# board (18 roles) and no page carried a single quantitative research artifact. The
# layer called that an EVIDENCE gap, meaning "nowhere in content.py." It was right about
# content.py and wrong about the world -- the work existed, in `Downloads/fomc-engine`
# (private, kdjzckl-sys/fomc-engine, extracted from JARVIS the same day per
# decisions/2026-09-18-fomc-extracted-standalone.md, whose stated reason is that it is
# "the portfolio artifact, and it was unshowable"). learn.py can only see content.py, so
# real-but-unwritten work reads to it as a missing fact. Kenneth caught that.
#
# EVERY NUMBER HERE IS THE ENGINE'S OWN SCORECARD (fomc-engine/README.md, generated from
# the backtest artifact, not hand-typed). Do not round them and do not re-state them from
# memory -- the same README records that `os/auctus/rates` hardcoded a stale 65.3/91.7/8.7
# into six files and it had to be found during the extraction.
#   233 scheduled meetings, 1997-08-19 -> 2026-09-16, walk-forward and out-of-sample
#   84.6% direction (all meetings) vs 68.7% always-hold / 79.0% repeat-last
#   82.4% 5-class · 0.494 log loss · 6.76 bp mean absolute error
#   on the 73 MOVES: 65.8% direction at a 6.9% false-alarm rate on holds
#   fed funds futures strip: 90.8% direction, 83.1% on moves at 5.3% false alarms
# DATES: os/career/fomc first appears 2026-09-17 and the extraction is 2026-09-18 (25
# commits). "Sep 2026" is the whole truth; do not imply a longer build.
#
# THE SECOND BULLET IS THE POINT AND MUST NOT BE SOFTENED. The model LOSES to the futures
# strip by 18.5 points of recall at equal false-alarm cost, and the page says so. A
# sophomore claiming he beat the market on rates gets one follow-up question and is done;
# a sophomore who benchmarked against what was actually priced, found he lost, and
# published it is describing how the desk itself works. Never edit this into a win.
# NOT claimed: that it is used by anyone, that it trades, any P&L, any publication.
FOMC = dict(left="FOMC Reaction-Function Engine  |  Independent Research",
            right="Sep 2026",
            sub="Ordered-Logit Model of Federal Reserve Policy Decisions")
FOMC_B = {
 "full": [
  "Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings — 84.6% directional accuracy against a 68.7% always-hold baseline, 0.494 log loss, and 6.76 bp mean absolute error.",
  "Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.",
  "Closed the three leaks that inflate published Fed-prediction accuracy — point-in-time ALFRED vintages filtered on publication date, walk-forward refitting at every step, and baselines fixed before the result.",
 ],
 "two": [
  "Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings — 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time ALFRED vintages filtered by publication date.",
  "Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.",
 ],
 "short": [
  "Built an ordered-logit model of the Fed's reaction function in dependency-free Python, scored walk-forward on 233 meetings — 84.6% directional accuracy against a 68.7% always-hold baseline — on point-in-time ALFRED vintages.",
  "Benchmarked it against the fed funds futures strip rather than a baseline it could beat, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost.",
 ],
}

# Trading Floor order-book simulator. Added 2026-09-18, and it is the SECOND artifact
# found the same way as FOMC on the same day -- learn.py reported `trading` as an
# EVIDENCE gap on the st and quant niches, meaning the word appears nowhere in this
# file. It was right about content.py and wrong about the world again: the simulator
# shipped 2026-09-05 and lives at `Downloads/trading-floor` (17 commits, outside the
# JARVIS tree, Next.js on :3043). Twice in one day is no longer a coincidence -- the
# EVIDENCE channel's default reading is "not yet written down", not "does not exist".
# Ask before concluding a gap is real. See [[project_trading_floor_sim]].
#
# EVERY NUMBER IS THE REPO'S OWN ARTIFACT, not memory and not a recollection:
#   docs/realism-report.md -- "59/60 checks pass across 6 names" (SPY AAPL NVDA JPM
#     TSLA XOM), 20-minute sessions, 5 seeds per name, generated 2026-09-05
#   data/benchmark.json   -- AAPL 2012-06-21, 400,391 events; GOOG 624,040;
#     INTC 147,916 = 1,172,347 messages. Source field, verbatim: "LOBSTER free
#     sample, reconstructed from the official NASDAQ Historical TotalView-ITCH sample"
#   cancelsPerTrade 4.98, mean touch spread 15.3 ticks -- measured, not assumed
# DATES: shipped 2026-09-05, last commit the same day. "Sep 2026" is the whole truth.
#
# THE SECOND BULLET IS THE POINT, exactly as on FOMC, and for the same reason. The
# real tape FALSIFIED five parameters and one missing mechanism in a model he had
# already written and already tested. A sophomore who says his simulator is realistic
# gets one follow-up and is done; a sophomore who says the real data proved his model
# wrong in six specific places, names them, and fixed them is describing research.
# Never edit this into "validated" or "matched real market data."
# NOT claimed: that anyone else uses it, that it trades, any P&L, any publication,
# any live venue connectivity. The BOOK is modelled -- no free feed carries queue
# position -- and the page never implies otherwise.
TFLOOR = dict(left="Trading Floor  |  Independent Research",
              right="Sep 2026",
              sub="Two-Sided Limit Order Book Simulator, Calibrated to NASDAQ ITCH Data")
TFLOOR_B = {
 "full": [
  "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book — self-trade prevention, Hawkes-process order arrivals, power-law quote placement, and a Nasdaq-style closing auction with pro-rata rationing.",
  "Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.",
  "Scored the execution seat against Almgren-Chriss implementation-shortfall benchmarks after finding the original market-impact rule superadditive under order splitting — 100 child orders cost 10 times one block, inverting the square-root law and teaching the seat backwards.",
 ],
 "two": [
  "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction; execution is scored against Almgren-Chriss implementation-shortfall benchmarks.",
  "Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions; the tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.",
 ],
 "short": [
  "Built a two-sided limit order book in TypeScript — market-making and execution seats on one shared price-time-priority book, Hawkes arrivals, Nasdaq-style closing auction, Almgren-Chriss execution benchmarks.",
  "Calibrated it against 1.2 million messages of real NASDAQ data, which falsified 5 parameters before the corrected model reached 59 of 60 stylized-fact checks.",
 ],
}



SKILLS_TECHNICAL = ("Technical: ", "Financial statement analysis; valuation (DCF, comps, precedent transactions); three-statement modeling; equity research; M&A accretion/dilution; accounts payable (Banner Finance, Unimarket); Excel; Python; AI prompt engineering and LLM workflow design.")
# NO MODELING TERMS ON THIS LINE, and it was measured, not assumed. Adding "ordered-logit
# modeling and walk-forward backtesting" -- true, and traceable to the FOMC engine -- cost
# a size step on MASTER, S&T, IB and BUYSIDE-SELLSIDE and made FINANCE OVERFLOW outright, because
# this paragraph sits on a wrap boundary and one more clause is a full line on every page.
# The minimal one-phrase version cost exactly the same. It is not worth it: the three pages
# that carry the FOMC entry already say "ordered-logit", "walk-forward" and "ALFRED" inside
# the bullets, where they have evidence under them, and on the pages that do not carry the
# entry the claim would be unevidenced AND expensive. Re-measure before trying again.
# Python added 2026-09-02: 140 commits touching .py authored by Kenneth in this repo (the evidence
# gate, the intent layer, the resume generator itself). Hunter flagged it MISSING against Quadrillion,
# whose first requirement names it; the claim traces to git history, so it is not padding.
# SKILLS_BUYSIDE -- the buy-side page's own technical line, added 2026-09-18. It exists
# as a SEPARATE constant for a measured reason: the 2026-09-02 note above records that
# editing SKILLS_TECHNICAL costs a size step on MASTER, S&T, IB and BUYSIDE-SELLSIDE at once and
# makes FINANCE overflow outright, because that paragraph sits on a wrap boundary. A
# buy-side-only line changes one page and cannot reach the other six.
#
# Two changes from SKILLS_TECHNICAL, both traceable:
#   + "equity and rates asset classes" -- equity from Hall Street Fund, Stillman Exchange
#     and the Li Auto case; rates from the FOMC reaction-function engine, which is on this
#     page. Two asset classes is the honest count. NOT "multi-asset", NOT "cross-asset".
#   - the accounts payable CLAUSE (Banner Finance, Unimarket) -- the most clerical item
#     on any skills line, and the weakest thing to lead a buy-side technical line with.
#     The clause survives on MASTER, FINANCE, IB and SALES.
#     THIS DOES NOT REMOVE THE ENTRY. Seton Hall Accounts Payable still renders on this
#     page under Professional Experience, which is deliberate: the entry is a real job
#     with a measured number behind it, and a skills line is a claim list, not evidence.
#     Whether a 3-line invoice-processing entry earns its space on a page read by an
#     equity research or investment associate seat is a separate content call and
#     Kenneth's -- the fitter already priced it (drop = 9.25pt / 0.74", no size gain
#     over the Crowe cut and more white), so nothing forces the decision either way.
#
# NOTE FOR THE HEDGE-FUND-PAGE ARGUMENT, which this touches: the README justifies one
# buy-side page rather than two with "he has equity evidence and zero credit or rates
# evidence." The rates half stopped being true the same day it was written -- the FOMC
# engine went on 2026-09-18. CREDIT is still absent, so one page still holds, but the
# stated reason is now half stale and should be re-read before the next split.
SKILLS_BUYSIDE = ("Technical: ", "Equity research and single-name thesis writing; valuation (DCF, comps, precedent transactions); three-statement modeling; sector and macro analysis across equity and rates asset classes; M&A accretion/dilution; Excel; Python; AI prompt engineering and LLM workflow design.")
# SKILLS_PE -- added 2026-10-29 (OUTCRY) for the BUYSIDE-SELLSIDE (PE) tailoring. NO NEW CLAIM:
# every item is lifted verbatim from SKILLS_TECHNICAL or SKILLS_BUYSIDE and only reordered so a
# private-equity reader meets statements, valuation and modeling first. Dropped for this reader:
# "sector and macro analysis across equity and rates asset classes" (S&T framing) and accounts
# payable. PowerPoint is NOT on any page and is not claimed here: add it only if Kenneth states it.
SKILLS_PE = ("Technical: ", "Financial statement analysis; valuation (DCF, comps, precedent transactions); three-statement modeling; M&A accretion/dilution; equity research and single-name thesis writing; Excel; Python; AI prompt engineering and LLM workflow design.")
# SKILLS_STRATEGY -- added 2026-11-02 (OUTCRY) for the STRATEGY tailoring (Advantage Solutions,
# Strategy Consulting Intern 2027). The first two items are new wording, and each has evidence on the page:
#   "market, industry, and competitive research" = Auctus gap research across 10+ industries
#     (AUCTUS_B full[2]) plus the CYC client analysis.
#   "business-model and go-to-market analysis" = CROWE_B short[0], verbatim nouns.
# Everything after them is lifted from SKILLS_PE / SKILLS_TECHNICAL. PowerPoint is still NOT
# claimed (see the SKILLS_PE note): add it only if Kenneth states it.
SKILLS_STRATEGY = ("Technical: ", "Market, industry, and competitive research; business-model and go-to-market analysis; financial statement analysis; valuation (DCF, comps); three-statement modeling; Excel; Python; AI prompt engineering and LLM workflow design.")
# SKILLS_FUNDING -- added 2026-11-02 (OUTCRY) for the RBC Conduit Finance tailoring. NO NEW CLAIM:
# a reselection of SKILLS_PE + SKILLS_BUYSIDE + SKILLS_BUILD ("TypeScript", evidenced on the same
# page by TFLOOR_B). It is reordered so the posting's nice-to-haves (interpreting financial
# statements, financial math, programming) read first. Accounts payable and M&A are dropped.
SKILLS_FUNDING = ("Technical: ", "Financial statement analysis; three-statement modeling; valuation (DCF, comps); sector and macro analysis across equity and rates asset classes; Excel; Python; TypeScript; AI prompt engineering and LLM workflow design.")
SKILLS_BUILD = ("Technical: ", "Next.js, React, TypeScript, Node, Python, Postgres/Supabase; multi-agent LLM system design; prompt engineering; API integration; Excel; financial statement analysis and valuation (DCF, comps).")
SKILLS_SALES = ("Sales: ", "Outbound prospecting and list building; decision-maker research and verification; cold email sequencing and call scripts; discovery and qualification; pipeline management and CRM hygiene; positioning, pricing, and proposal writing.")
SKILLS_SALES_TECH = ("Technical: ", "Excel; CRM and pipeline systems; AI prompt engineering and LLM workflow design; financial statement analysis; Next.js, Node, and Postgres.")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_DATA_AI -- added 2026-11-11 (OUTCRY) for the BBVA GTB Advisory Data & AI tailoring.
# NO NEW CLAIM: the exact token set of SKILLS_BUILD, reordered so Python, Postgres/Supabase and
# Excel read first (posting: "Python and SQL knowledge is preferred", "Advanced proficiency in Excel").
# SQL, Google Apps Script, Tableau/Data Studio, ML/NLP and cloud are NOT claimed anywhere in this
# file, so they are not here. Add them only if Kenneth states them and the evidence is written down.
SKILLS_DATA_AI = ("Technical: ", "Python, Postgres/Supabase, Excel; multi-agent LLM system design; prompt engineering; API integration; Next.js, React, TypeScript, Node; financial statement analysis and valuation (DCF, comps).")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_RBC_GM -- added 2026-11-11 (OUTCRY) for the RBC Global Markets Summer 2028 S&T tailoring.
# NO NEW CLAIM: every item is lifted verbatim from SKILLS_BUYSIDE / SKILLS_FUNDING / SKILLS_PE
# (sector and macro, equity research, valuation, modeling, statements, Excel, Python, TypeScript)
# and SKILLS_BUILD / SKILLS_SALES_TECH (Node, Postgres), reordered so market knowledge leads and
# programming (the posting's preferred qualification) closes. Dropped for this reader: accounts
# payable, M&A accretion/dilution, AI prompt engineering. Word, PowerPoint and Outlook are NOT
# claimed (the posting asks; Kenneth has not stated them): add only on his statement.
SKILLS_RBC_GM = ("Technical: ", "Sector and macro analysis across equity and rates asset classes; equity research and single-name thesis writing; valuation (DCF, comps); three-statement modeling; financial statement analysis; Excel; Python; TypeScript; Node; Postgres.")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_TRILLIUM -- added 2026-11-11 (OUTCRY) for the Trillium Trading Equity Trader Intern tailoring.
# NO NEW CLAIM and NO NEW TOKEN: a pure reorder of SKILLS_FUNDING (same eight items, same words), so
# it wraps exactly as that line does on the RBC page. Programming leads because Trillium builds its
# trading technology in-house; TypeScript is evidenced on the same page by TFLOOR_B, Python by FOMC_B.
# Options, Canadian/OTC equities and any trading-platform name are NOT claimed: none is evidenced.
SKILLS_TRILLIUM = ("Technical: ", "Python; TypeScript; Excel; sector and macro analysis across equity and rates asset classes; financial statement analysis; three-statement modeling; valuation (DCF, comps); AI prompt engineering and LLM workflow design.")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_MKD -- added 2026-11-11 (OUTCRY) for the Bank of China MKD Product Team tailoring. NO NEW
# CLAIM: every item is lifted verbatim from SKILLS_BUYSIDE, SKILLS_TECHNICAL or SKILLS_FUNDING and
# reordered so the posting's two musts, macro knowledge and writing, read first. Three-statement
# modeling and M&A accretion/dilution are dropped (no MKD reader weight). The accounts payable
# clause is kept because the Accounts Payable entry is on this page. Mandarin is NOT a skill here
# and NOT on LANGS: the posting says it is a must, and nothing on file says he speaks it.
SKILLS_MKD = ("Technical: ", "Sector and macro analysis across equity and rates asset classes; equity research and single-name thesis writing; financial statement analysis; valuation (DCF, comps); accounts payable (Banner Finance, Unimarket); Excel; Python; AI prompt engineering and LLM workflow design.")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_IB -- added 2026-11-11 (OUTCRY) for the Scotiabank IB tailoring (scotia_ib). NO NEW CLAIM:
# every item is lifted verbatim from SKILLS_TECHNICAL / SKILLS_PE and only reordered. Excel leads
# because it is the one tool the posting names ("Strong knowledge of Microsoft Office especially
# within MS Excel"); valuation and modeling follow, matching its valuation-model / comps asks.
# Dropped for this reader: accounts payable (AP is off the page) and equity research (sell-side
# IB, and the pitches entry already carries it). PowerPoint / MS Office is still NOT claimed (see
# the SKILLS_PE note): add it only if Kenneth states it. Shorter than SKILLS_PE, so it cannot
# cost a wrap line.
SKILLS_IB = ("Technical: ", "Excel; valuation (DCF, comps, precedent transactions); three-statement modeling; financial statement analysis; M&A accretion/dilution; Python; AI prompt engineering and LLM workflow design.")
# reselection only, Kenneth 11-11 tailoring
# SKILLS_GCM -- added 2026-11-11 (OUTCRY) for the BNP Paribas Global Capital Markets tailoring.
# NO NEW CLAIM: every item is lifted verbatim from SKILLS_TECHNICAL / SKILLS_BUYSIDE and only
# reordered. Excel leads because the posting asks for it twice ("Excel skills preferred", MS Office);
# the equity-and-rates line moves ahead of valuation because Rates is the first Corporate Sales desk.
# Dropped for this reader: M&A accretion/dilution and accounts payable. Word and PowerPoint are
# still NOT claimed (see the SKILLS_PE note): add them only if Kenneth states them. FX and
# commodities are NOT claimed -- no evidence exists for either.
SKILLS_GCM = ("Technical: ", "Excel; financial statement analysis; three-statement modeling; sector and macro analysis across equity and rates asset classes; valuation (DCF, comps, precedent transactions); Python; AI prompt engineering and LLM workflow design.")
# FORAGE TRIMMED 4 -> 2, 2026-09-21 (Kenneth: weight everything, keep what separates
# him). Nothing here is a credential a reader competes for -- Forage programs are free,
# open to anyone, and take an afternoon, so a list of four reads as volume, and volume
# on a credentials line reads as padding. The two kept are the two that match the pages
# that carry this line (Global Markets S&T, Markets Quantitative Analysis). J.P. Morgan
# Risk Management and CBRE Commercial Real Estate came off -- neither points at a seat
# he is applying to. This is a CUT on a wrap-boundary paragraph, so it can only free
# space, never cost a size step; see the SKILLS_TECHNICAL note above for why additions
# here are expensive and removals are not.
CERTS = ("Certifications & Training: ", "Strategy Consulting (BCG); Markets & Securities Services (Citi); Envestnet on Campus; Forage virtual programs — Bank of America Global Markets S&T, Citi Markets Quantitative Analysis.")
# MASTER-only lines, 2026-11-03 (Kenneth): "add consulting to my skills", "add the envestnet
# program under certifications". Separate constants so the shared wrap-boundary lines (see
# the SKILLS_TECHNICAL note) cannot move any other page. Envestnet is named as on his
# LinkedIn ("Envestnet On Campus", issued by Envestnet, Nov 2025) and leads the line.
SKILLS_MASTER = ("Technical: ", "Consulting; " + SKILLS_TECHNICAL[1][0].lower() + SKILLS_TECHNICAL[1][1:])
CERTS_MASTER = ("Certifications & Training: ", "Envestnet On Campus (Envestnet); Strategy Consulting (BCG); Markets & Securities Services (Citi); Forage virtual programs — Bank of America Global Markets S&T, Citi Markets Quantitative Analysis.")
LANGS = ("Languages: ", "English (fluent), Tamil (fluent), Spanish (elementary).")
# "2x high school champion" was dropped here — it already appears under Honors & Awards.
# 2026-11-04, Kenneth (OUTCRY seat): "Put Basketball (UHouston/Timberwolves fan), Indian flimography/music,
# Philiosophy/pyschology, sprint/strength training, Competitive Chess on all my resumes". His order and
# words; spelling fixed only. ONE line for every variant: INTERESTS_LEAN (master) points here too.
INTERESTS = ("Interests: ", "Basketball (UHouston/Timberwolves fan), Indian filmography/music, philosophy/psychology, sprint/strength training, competitive chess.")


# ==== MASTER LEAN, 2026-11-03 =================================================================
# Kenneth: "There is a lot on this resume is there anyway we can get the word count reduced."
# The restructured MASTER ran 820 words. Every entry below is the same entry with fewer words:
# no entry removed, no number removed, no new claim. What came out is connective wording and
# detail a reader does not need on a one-page scan (system names, "inbound and outbound",
# scheduled-next-touch mechanics, venture one-liners). MASTER only -- no shared list is edited.
ML = dict(
  auctus=[
    # Shortened again 2026-11-03 so both stay one line at the larger size Kenneth asked for
    # ("make the words more visible"): -"implementation", -"in-house", -"client". No claim lost.
    # EXACTLY TWO BULLETS PER ENTRY (Kenneth 2026-11-03: "i want the bullet points to be 2 per
    # headline"). Auctus went 3 -> 2 by merging; every claim and number survives.
    "Founded an AI consultancy building automations and agent systems for M&A, real estate, capital markets, and consumer firms; shipped 8 systems, including deal origination, distress scoring, and a Stripe-billed portal.",
    # Kenneth 2026-11-03, verbatim: "add for Auctus add upwards of 80k potential acv per month
    # across 4 clients, projected ARR of 960k". His statement; NO repo file backs it, and the
    # Auctus ledger read $0 / zero paying clients as of 2026-11-01 (os/auctus/MEMORY.md). So it
    # ships as PIPELINE with the conditional on the page -- never as signed revenue or bare ARR.
    # "ACV per month" fixed to "monthly contract value" (ACV is annual by definition).
    "Built a 970+ target outbound pipeline and 4 prospective clients worth up to $80K/month ($960K projected ARR if all four close).",
  ],
  altego=[
    "Building a consumer identity-intelligence platform (self-assessment, development, community) toward a 2026 beta.",
    "Own product, AI workflow design, and go-to-market; architected the Node and Postgres stack behind the V1 web app.",
  ],
  unity=[
    "Built 2 partnership decks for Fortune 100 and Fortune 500 companies; both partnerships closed.",
    # "and company partnerships" -- Kenneth 2026-11-03: "and company partnerships, etc. for unity as the EA".
    "Prioritize the executive task list to focus leadership on expanding into university chartered clubs and company partnerships.",
  ],
  wow=[
    "Closed $3M+ in payment processing by identifying merchants and presenting WOW Brand's payment solutions.",
    "Systematized guest sourcing, growing the verified pool of NY small-business owners from 61 to 1,100+.",
  ],
  shu_fin=[
    "Processed 70–100 vendor invoices per day in Unimarket and Banner Finance.",
    "Ran document control for the paperwork behind each payment.",
  ],
  acq=[
    "Screened 300+ lower middle-market targets across industrials, automotive, and transportation via CIMs and financials.",
    "Advanced 100+ opportunities to the pre-LOI stage against mandate criteria.",
  ],
  hsf=[
    "Oversee pitches and general meetings, interview analysts alongside the Presidents, and run speaker events and office visits.",
    "Write industrials equity research; authored the thesis behind the fund's 200-share Merck allocation.",
  ],
  eclub=[
    "Built a 69-contact pipeline of founders and operators for the club's AI-for-startups speaker event.",
    "Ran the outreach from a tracked CRM: 45 invitations and follow-ups sent.",
  ],
  # 2026-11-12 (Kenneth): add the goal ("get underrepresented students access to fortune 100/500
  # companies"), "I planned the Soho House event", and "have a Nasdaq office visit planned for the
  # club" (Nasdaq MarketSite, Wed Dec 2 2026, per the Erica Bartsch thread). Two-bullet rule, so
  # the six-seat officer board bullet came off. Still NOT chartered: keep the in-progress wording.
  unity_lead=[
    "Leading the first chapter of a program giving underrepresented students access to Fortune 100/500 companies; chartering in progress.",
    "Planned Unity's Soho House event; organized the chapter's Nasdaq MarketSite office visit for Dec 2026.",
  ],
  pitches=[
    # Kenneth 2026-11-03 tried names-only ("for Balyasny: sterling infra & point 72: li auto"),
    # then: "switch it to how it was before". Back to the detailed lines with targets.
    # Two bullets (Kenneth 2026-11-03): the two external competitions together, then the two funds.
    # **bold** = the venue each pitch was made to (Kenneth 2026-11-03: "bold things in the
    # projects that are necessary"); targets are already bold by the numbers rule.
    "**Balyasny:** long Sterling Infrastructure (STRL), $645 target (+20.8%).  **Point72:** Buy on Li Auto (LI), $76.58 DCF target.",
    "**SMIF:** BlackRock (BLK), GE Vernova (GEV).  **Hall Street Fund:** Merck (MRK), Northrop Grumman (NOC).",
  ],
  # Kenneth 2026-11-03: "give a brief description ... of each idea or prototypes". One short
  # tag per venture, from os/forge/ventures/registry.json one-liners; four one-line bullets.
  ventures=[
    # Same day: Holdfast reworded; ListingAI and re-lead-ai expanded into their own bullet
    # (from listing-ai/PLAN.md and re-lead-ai/PLAN.md one-liners); header gained "AI".
    # Two bullets (Kenneth 2026-11-03): five themed bullets merged into two, every venture and
    # description kept.
    # **bold** = each venture's name, so the list scans by name (Kenneth 2026-11-03).
    "Finance and real estate: **Wall Street OS** (M&A deal origination), **Rev Engine** (lead-gen SaaS), **The Student as a Stock** (students valued as securities), **PropSignal** (distressed-property signals), **Tempo** (sales-cycle compression), **ReviveIQ** (dead-lead reactivation), **ListingAI** (AI listing copy), and **re-lead-ai** (AI lead response).",
    # 2026-11-04 (Kenneth: "make the font bigger", master only, "cut lines to reach 10pt"): ListingAI,
    # re-lead-ai and Holdfast descriptions shortened; "possible Hult Prize 2027 entry" dropped. Every
    # venture is still named. Measured: these bought 0.03" only (MASTER stays 9.75pt, 0.43"); 10pt
    # needed 3 more lines of content cuts, and Kenneth chose "Keep 9.75pt" (2026-11-04).
    "AI and social impact: **Keel** (approval-gated AI assistant), **FRIDAY** (live meeting copilot), **WARRANT** (EU Cyber Resilience Act compliance), **Holdfast** (student retention), and an **AI-matched dating app** for autistic adults.",
  ],
)
PITCHES_LEAN = dict(PITCHES, left="Stock Pitches  |  Seton Hall University", sub="6 Equity Pitches")
VENTURES_LEAN = dict(VENTURES, left="AI Venture Portfolio of Ideas/Prototypes  |  Independent",
                     sub="Concept to Working Build")  # header: Kenneth 2026-11-03
# Both cut to ONE line 2026-11-03 for type size (Kenneth: "fix the font size"): Technical drops
# precedents, M&A accretion/dilution and LLM workflow design; Certifications drops the two
# Forage programs (Bank of America Global Markets S&T, Citi Markets Quantitative Analysis).
SKILLS_MASTER_LEAN = ("Technical: ", "Consulting; financial statement analysis; DCF and comps; three-statement modeling; equity research; Excel; Python.")
CERTS_MASTER_LEAN = ("Certifications: ", "Envestnet On Campus (Envestnet); Strategy Consulting (BCG); Markets & Securities Services (Citi).")
# Interests expanded 2026-11-03 (Kenneth: "add more interests"). Additions come from JARVIS
# memory.md (lines 13 and 26): lacrosse, sprint training, music production, cooking, pool.
# Same day, Kenneth: "put music production/listening (classical, Funk, Indian, Pop,Country) Add
# Indian Flimography Add AI". "Indian classical dance and music" -> "Indian classical dance",
# since Indian music now sits in the listening list.
# Superseded 2026-11-04 by Kenneth's five-item list (see INTERESTS). Kept as a name for make_all.py.
INTERESTS_LEAN = INTERESTS
# "Indian classical dance" removed 2026-11-03 (Kenneth: "removing indian classical dance").
# Hall Street Fund title on MASTER, 2026-11-03 (Kenneth: "put Senior Equity Research Analyst
# (Industrials)"). Coverage is industrials, so the research bullet says industrials too; the
# Merck thesis is kept as written (it is the fund's real 200-share position).
HSF_MASTER = dict(HSF, sub="Co-Vice President; Senior Equity Research Analyst (Industrials)")

# ---- S&T page, 2026-11-12 (Kenneth: "keep it to 2 bullet points and the em dashes have to go
# include my Bd internship at WOW brand") ---------------------------------------------------
# Every entry on S&T runs exactly 2 bullets and the page carries ZERO em dashes. The shared
# lists above still hold em dashes and are UNTOUCHED, so no other variant moves; these keys are
# S&T-only. Every claim below is the shared bullet with the dash re-punctuated (colon, parens,
# comma) or an existing two-bullet set reused as-is. Nothing new is claimed. En dashes in date
# ranges ("Oct 2025 – Mar 2026") are not em dashes and stay.
ACQ_ST = dict(ACQ, sub="Investment Banking Intern, Deal Sourcing")
WOW_ST = dict(WOW, sub="Business Development Intern, Outbound")
P72_ST = dict(P72, sub="Team of Four: Li Auto Inc. (NASDAQ: LI)")
AUCTUS_B["st"] = [
  AUCTUS_B["short"][0],
  "Shipped 8 working systems on Node and Postgres backends (deal origination, distress scoring, a client portal with Stripe billing), scoped from gap research across 10+ industries.",
]
ALTEGO_B["st"] = [
  "Building a consumer identity-intelligence platform (self-assessment, structured development, and community) toward a 2026 beta.",
  ALTEGO_B["short"][1],
]
FOMC_B["st"] = [
  "Built an ordered-logit model of the Federal Reserve's reaction function in dependency-free Python, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline, on point-in-time ALFRED vintages filtered by publication date.",
  FOMC_B["two"][1],
]
CERTS_ST = ("Certifications & Training: ", "Strategy Consulting (BCG); Markets & Securities Services (Citi); Envestnet on Campus; Forage virtual programs: Bank of America Global Markets S&T, Citi Markets Quantitative Analysis.")

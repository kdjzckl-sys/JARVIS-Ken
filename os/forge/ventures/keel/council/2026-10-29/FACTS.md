# Keel: fact pack (CLERK, round 1, 2026-10-29)

Facts only. No opinion, no vote. Each line carries a source tag; the list is at the end. `R` = repo file, `W` = web source checked this session, `R8[n]` / `R9[n]` = a source cited inside a repo research brief (dated 2026-08-28) that the clerk did **not** re-verify this session. Any number with no primary source is marked `UNSOURCED`.

Scope note: the pitch (R1) targets **founders and solo execs with no human EA, at $20–50/user/mo, standalone**. The earlier repo research (R4, R8, R9) was written for a different version (CEO/C-suite at ~$300/mo, then NJ title agencies at $1,750–2,500/mo). Where a figure comes from that earlier framing, it says so.

---

## 1. Competitors and substitutes

### 1a. Direct: AI email / calendar / "chief of staff" assistants sold to individuals

| Product | What it does | Price (public) | Funding / scale (public) | Source |
|---|---|---|---|---|
| **Fyxer AI** | Inbox triage, drafted replies, meeting notes for Gmail/Outlook | Starter $30/user/mo, Pro $50/user/mo, Enterprise custom | $10M Series A (Mar 2025) + $30M Series B (Sep 2025, Madrona lead); $1M → $17M ARR and 180,000+ users in 7 months; $25M ARR in 10 months, 7 → 56 staff (Entrepreneur UK, Mar 2026); another profile says $22M ARR. Total raised reported as $40.5M or $43M | W8, W9, W10; price R8[4] |
| **Cora (Every)** | Gmail inbox triage, twice-daily brief, drafted replies; markets itself as "your $150,000 chief of staff for $20/month" | $20/mo starting (directory, reviewed 2026-06); $20–39 in one 2026 comparison; included in the $20/mo Every bundle; 7-day trial. Vendor pricing page not confirmed | Parent Every raised a $2M seed (Reid Hoffman, StartingLine); exited private beta Feb 2026 after a ~10,000-person waitlist | W1, W2; R8[11], R8[13] |
| **Superhuman (Grammarly renamed itself Superhuman)** | Email client + Coda + "Superhuman Go" agent bundle | Business tier $33/mo annual, $40/mo monthly (only route to Superhuman Mail) | Grammarly acquired Superhuman Jul–Oct 2025; $825M price is single-source, unverified | R8[16] |
| **Motion** | Auto-scheduling of tasks/calendar, "AI Employees" | $19–29/seat/mo (sources conflict), up to $599/mo tier | $60M Series C Dec 2025 at $550M valuation | R8[5] |
| **Lindy** | No-code AI agent/workflow builder, used as an EA | $49.99–199.99/mo tiered, credit-based | $53.6M total reported (conflicting) | R8[3], R9[9] |
| **Martin** | Personal AI assistant app: calendar, email drafting, calls | ~$35/mo, 7-day trial | $2M seed, Jan 2025 | R8[1] |
| **Orchid** | EA inside iMessage/SMS: daily brief, drafted replies, books meetings; for founders/professionals | Not disclosed | YC S25; $16.5M reported (one source says $500K, unreconciled) | R8[18] |
| **Hey Noah** | Assistant across SMS/WhatsApp/Slack/email for founders, VCs, senior leaders; claims to place calls | Gated, no public price | #1 Product Hunt launch Aug 4, 2026 | R8[20] |
| **Instinct** | Phone/SMS task handoff: drafts replies, manages calendar, travel | Private testing, no public price | $250M Series B ~Aug 26, 2026 at $2.5B valuation, $350M total (single press cluster, flagged VERIFY). One user reported it sent an email without checking first | R8[21], R8[42] |
| **Bond** | Cross-team "chief of staff" for CEOs over Slack/Jira/Notion/GitHub/Salesforce | Not disclosed | $3M seed, YC | R8[19] |
| **Granola** | Meeting notes, expanding to "enterprise AI app" | Business $14/user/mo | $125M Series C Mar 2026 at $1.5B; $192M total | R8[15], R9[9] |
| **Reclaim.ai** | Calendar time-blocking | Unchanged after acquisition | Acquired by Dropbox Aug 2024, still operating | R8[6] |
| **Pragmatic "Jamie"** | AI assistant you CC on email that "takes action on your behalf" | From $12/mo (Mar 2024 beta) | Shut down (see §3) | W15, W16 |

Fyxer realized revenue per user, computed from its own reported numbers: $17M ARR ÷ 180,000 users ÷ 12 ≈ **$7.9/user/mo**, against $30–50 list (W9; arithmetic by clerk; R8 draws the same figure and calls it consistent with trial/downgrade churn).

### 1b. Platform features (bundled or included in plans users already hold)

| Platform | What shipped | Access / price | Source |
|---|---|---|---|
| **OpenAI ChatGPT Pulse** | Overnight research → morning cards; with optional Gmail/Calendar connectors it can draft meeting agendas and flag important emails | Launched 2025-09-25 as a preview for Pro users on mobile; OpenAI said Plus and then all users later. No report found this session confirming a Plus rollout | W3, W4, W5 |
| **Google Labs "CC"** | Gemini agent that emails a daily "Your Day Ahead" brief from Gmail, Calendar and Drive; user can reply with requests; drafts emails and calendar links | Launched 2025-12-16, early access, US/Canada, Google AI Ultra and select paid subscribers; waitlist for others. No report found on expansion | W6, W7 |
| **Microsoft Copilot in Outlook (agentic)** | Background inbox triage, follow-ups, inbox rules, reschedules conflicts and rebooks rooms | Rolling out from 2026-04-27 to orgs in the Frontier early-access program holding Microsoft 365 Copilot (Business) licenses. Copilot Business add-on: $21/user/mo list, launched 2025-12-01, for orgs of 300 or fewer. R8 reports Microsoft kept a human in the loop for final approvals | W11, W12, W13, W14; R8[59] |
| **Anthropic Claude Cowork** | Desktop/web agent; server-side scheduled tasks by Aug 2026 | Max plan preview Jan 2026, GA macOS/Windows Apr 2026 | R8[29] |
| **OpenAI ChatGPT Work** | Gathers context across a user's apps and returns finished docs | Launched 2026-07-09 | R8[28] |
| **Notion Mail** | AI inbox; shutting down 2026-09-22 (see §3) | — | R8[34] |

Correction to the repo record: R9 (2026-08-28) says Copilot Agent Mode for Outlook is "bundled into the M365 Copilot subscription this ICP's companies frequently already hold." This session's sources say it requires Frontier enrollment and a Copilot for Business license (W11, W12). It is a paid add-on, not part of a base Microsoft 365 plan.

### 1c. Human substitutes

- **Human executive assistant:** 502,800 US executive secretaries and executive administrative assistants (2024), median wage $70,310 (BLS, via R9[1]). R9 estimates fully loaded cost at ~$88K–98K/yr (derived from the median × 1.25–1.4 load).
- **EA-as-a-service:** Athena $3,000/mo on a 12-month commit, $3,600/mo month-to-month, $24,000 buyout (aggregated from review sites, no primary Athena page, R9[5]). Prialto $1,350/mo for 55 hours; full-time dedicated from $3,600/mo (prialto.com/pricing, R9[6]).
- R4 records the repo's own finding: "Only surviving tier in the category is EA-as-a-service (~$3,000/mo). Every disclosed shutdown was $20–50/mo." (R4, "Hard constraints")

### 1d. What users do today with no product

- PITCH.md lists this as `UNKNOWN` (R1).
- Inference from R9's sizing: the "greenfield" segment (senior operators with EA-shaped work and no dedicated human) does it themselves; R9 sizes that group at 100,000–200,000 people as "a derived estimate, not a counted one" (`UNSOURCED`).
- The one measured case in the repo is Kenneth himself: over 92 days, 1 of 43 daily notes had human writing, 0 weekly reviews and 0 focus contracts were run, against 621 auto-generated briefs (R4 log, 2026-08-28).
- No survey or primary source on how founders without an EA handle inbox/calendar was found this session (`UNSOURCED`).

### 1e. Name collisions ("Keel" is marked unverified in R1)

- **Keel**, a local-first open-source AI assistant desktop app (macOS, Apple Silicon v1 beta, MIT license), listed on Product Hunt (W26).
- **Keel**, London, founded 2022, "programmable operations platform," backed by Earlybird and LocalGlobe; ~$6M–10M seed reported (sources conflict) (W27).
- Trademark and domain status not checked (R1, R4).

---

## 2. Market size

### 2a. Population counts (who could be the buyer)

| Number | What it counts | Source |
|---|---|---|
| 3,944,000 | US "Top Executives" jobs, 2023 (chief execs + general/operations managers + legislators) | BLS OOH, via R9[3] |
| ~200,000 | US Chief Executives (SOC 11-1011) | R9 marks this "order-of-magnitude anchor… unverified precise digit" (`UNSOURCED`) |
| 502,800 | Executive secretaries / executive admin assistants, 2024 (a proxy for execs who already have a human EA) | BLS OOH, via R9[1] |
| 300,000–500,000 | R9's "working TAM population" of people with EA-shaped workload | Derived by R9 from the two lines above with a 1.5–2.5× uplift it calls "reasoned, not database-confirmed" (`UNSOURCED`) |
| 100,000–200,000 | R9's "greenfield" segment with no dedicated human EA (funded founders pre-Series B, non-equity partners, principals) | Derived estimate (`UNSOURCED`, same figure as §1d) |
| 89.4% | Share of US employer firms with fewer than 20 employees, 2022 SUSB | Secondary (usecarly.com citing Census SUSB 2022), not confirmed on census.gov (W24) |
| 7,037,001 of 8,148,606 | US small businesses with fewer than 20 employees, 2021 (Census news item; whether the unit is firms or establishments was not confirmed) | W25 |
| 29.8 million | US nonemployer businesses, 2022 (receipts ≥ $1,000) | Census 2022 Nonemployer Statistics (W23) |

No primary count of "founders and solo execs who run several roles with no human EA" (the pitch's buyer, R1) was found (`UNSOURCED`).

### 2b. Bottom-up at the pitched price

Pitched price: $20–50/user/mo (R1), i.e. $240–600/user/yr.

- On R9's greenfield segment (100,000–200,000, the §1d figure): 100,000 × $240 = **$24M/yr** to 200,000 × $600 = **$120M/yr** at 100% penetration. Arithmetic by clerk; the input population has no primary source.
- R9's own SOM at a $300/mo price: 0.5–2% of a ~140,000 SAM = 700–2,800 customers, ~$2.5M–10M ARR by year 3–5. R9 calls the penetration curve "standard," with no citation (`UNSOURCED`).
- Observed spend in the category: Fyxer alone reports $17M–25M ARR on 180,000+ users within about a year (W9, W10), about $7.9/user/mo realized (computed, §1a).
- Price anchors already paid by this kind of user: Superhuman $33–40, Motion $19–29, Cora $20, Fyxer $30–50, Copilot Business $21 add-on, Lindy $49.99–199.99 (R8, R9, W1, W14).

### 2c. Cost-side numbers in the repo that bear on the price

- JARVIS (the system Keel productizes) measured at $2,036.45 over 31 days ≈ **$1,970/mo for one user**, 962 calls, 13.7% error rate (R4, measured 2026-08-28).
- R4: "A sellable product needs $5–15" per user per month (internal estimate, `UNSOURCED`).
- R4's earlier kill condition: cost-to-serve above $150/user/mo kills it. That ceiling was set for a $1,750–2,500/mo retainer price, not for $20–50 (R4).
- Gmail restricted/sensitive scopes require an annual third-party CASA security assessment. Reported cost runs from $15,000–75,000/yr (2019 figure from Google's policy announcement, The Register) down to $540 for a Tier 2 pass in Jan 2026 (one indie developer) (W20, W21). Nylas notes scope choice changes the tier (read-only vs modify) (W22). The pitch's "approve and send" requires send/compose-level access; the exact tier for that was not confirmed this session.

---

## 3. Closest failed attempts

1. **Pragmatic "Jamie"** (closest on product and price). An AI assistant you CC on email that "could understand context, make decisions and take action on your behalf"; $12/mo after a 7-day trial (Mar 2024 beta). Shutdown announced 2025-10-17 by founder Will Hackett; the platform ran through 2026-01-01 with full refunds. **Stated reason:** too few users would pay for it and actively use it. Source is a pages.dev mirror of the founder's post, with no independent coverage found (W15, W16; single-source).
2. **Notion Mail.** Launched Apr 2025, shutting down 2026-09-22. **Stated reason (Notion):** "more than half of users manage email without ever opening their inbox," and the company decided to "go all in on agents" (TechCrunch 2026-06-25 + Notion Help Center, via R8[34]).
3. **Astra (Bengaluru), "Chief of Staff for every Account Executive."** Wound down July 2025. **Stated reasons:** co-founder disagreement on growth pace; only two enterprise clients; large companies were reluctant to share sensitive data (W17).
4. **Clockwise.** $76M raised; acquired by Salesforce; product shut 2026-03-27. Stated/inferred reason: acquihire (R8[7]).
5. **x.ai ("Amy Ingram").** Email-CC scheduling assistant; $2.1M seed in 2014 (W18). A $11.3M total raised and a June 2021 acquisition by Bizzabo each appeared in one search summary with no identifiable source page (`UNSOURCED`). No stated shutdown reason was found.
6. **Keel itself, version 1 (title-agency install).** Phase-0 gate: at least 4 of 12 NJ title operators had to accept passive observation. Scored 2026-09-14 at 0 yes, 0 maybe. What was actually logged: 2 tagged conversations (outcomes unlogged), 2 emails sent, and a dial block on 09-10 whose outcomes "never surfaced" and were counted as non-yes (R4 log 09-11, 09-14). R4 also records Mercedes' estimate that a full NJ+NY title sweep (~310 reachable) yields 2–3 clients at most (R4 log 09-14).

R8's summary of the 2023–2026 graveyard: every failure was acquihire/consolidation, a company deciding its UI layer stopped mattering, or hardware mistaken for demand; "None failed because the AI wasn't good enough… every single one sold horizontally" (R8 §3).

---

## 4. Timing: what changed in the last 24 months

- **Platforms shipped proactive "push" briefs:** ChatGPT Pulse (2025-09-25, Pro preview) (W3, W4); Google CC (2025-12-16, Labs early access) (W6, W7); Copilot in Outlook agentic inbox/calendar (from 2026-04-27, Frontier + Copilot Business license) (W11, W12); Claude Cowork scheduled tasks (by Aug 2026) (R8[29]).
- **Microsoft priced an SMB Copilot tier:** Copilot Business add-on at $21/user/mo for orgs of 300 or fewer, from 2025-12-01 (W14).
- **Category funding and revenue:** Fyxer $30M Series B (Sep 2025) and $25M ARR in 10 months (W8, W10); Granola $125M at $1.5B (Mar 2026) (R8[15]); Motion $60M (Dec 2025) (R8[5]); Instinct $250M at $2.5B (Aug 2026, single press cluster) (R8[21]).
- **Exits and shutdowns in the same window:** Clockwise, Notion Mail, Jamie, Astra, Superhuman's standalone entry tier (§3; R8[16]).
- **Trust incident on record:** Instinct sent an email on a user's behalf without checking; the user said it "broke her trust" (TechCrunch 2026-08-24, via R8[42]).
- **Unattended computer-use reliability:** verified completion 12.2% (OSWorld) / 19.5% (WindowsAgentArena) vs ~73% human; 81–85% leaderboard figures are self-reported (R4, R8 §C, via the vision brief). This is why R4 and R1 specify connector-first, no unattended computer-use.
- **Mobile platform rules:** Google Play bans apps that "autonomously initiate, plan, and execute actions"; Apple 4.2.7 confines remote-desktop clients to the same LAN (R4).
- **Not changed:** Google's annual CASA requirement for restricted Gmail scopes has stood since 2019 (W20).
- PITCH.md lists "Why now" as `UNKNOWN` (R1).

---

## 5. The founder (repo files only)

**Live bets and how compass ranks them**
- compass.md: "Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body." Keel is not named in compass (R3).
- compass.md was refreshed 2026-06-20 and its next refresh was due 2026-09-18 (R3). Chairman's 10-27 brief: "39 days overdue," and both north stars are "fiction": Auctus at 0 qualified calls/wk against a 15/wk target; Alt. Ego "halted 91 days with 0 posts" (R12).
- compass 90-day markers: "Auctus is on its weekly ramp (toward 15 qualified calls/wk) AND Alt. Ego's Instagram reach is climbing"; "Not burned out"; "Protected time for myself held every week" (R3).
- R4 (2026-08-28) placed Keel as "a project, not a company… Keel serves the second [Auctus] and must not compete with the first [Alt. Ego] for hands," and logged "Decided against a third company." On 2026-10-29 Kenneth moved it to forge as a standalone venture: "keel shouldn't belong to auctus, its a venture idea" (R2, R5, R6).
- Registry: 28 venture entries. No entry records a paying customer (R2). Ventures with dated kill checks: **Keel 2026-11-28**, **Auctus 2026-12-01**, **WARRANT 2026-12-15** (tripwire 11-15), **Holdfast 2026-12-15**, **MUSTER 2026-12-15**. Wall Street OS's 2026-09-30 check is past (R2).
- Prior Pitch Council verdicts: Alt. Ego KILL 1-6 (2026-10-08, advisory); drone-compliance KILL 0-7; ai-trading-firm KILL 0-7 (both 2026-10-09) (R2).
- Alt. Ego application windows this week: speedrun Oct 30, YC Oct 31, raise window Nov 1, ERA Nov 2 (R12).

**Time commitments**
- Seton Hall, BS Mathematical Finance, class of 2029, sophomore in fall 2026, GPA 3.9 (R11). Courses on record include Calc II and PHYS 1001 (R20).
- Acquisition Network IB deal-sourcing intern (Oct 2025–); Hall Street Fund Co-Vice President since 2026-09-01; High Finance Club (R11).
- S&T recruiting live: TD Securities and NCRAM deadlines this week; 5 S&T seats in queue (R12, R13).
- Training 4–5x/week; compass non-negotiables include 8+ hours of sleep, 4+ gym days/week, 15+ minutes reading/day (R17, R3).
- Available hours: TORQUE's 2026-10-17 operator advisory found plans asking "5.5–7 h/day vs ~3.5 available" (R7). The OPC proposal put Auctus's term-time delivery ceiling at ~12 hours/week (R7, 2026-10-04, unratified).
- Hours per week for Keel: `UNKNOWN` (R1).

**Track record relevant to this venture**
- *Built the precursor.* JARVIS: 15+ agents, 13 production loops, connectors to Gmail, Calendar, Supabase/Neon, Vercel, a Class A/B/C sensitivity layer (R9 §6; R17 §8).
- *Usage of the precursor's attention layer:* 1 of 43 daily notes with human writing, 0 weekly reviews, 0 focus contracts in 92 days, against 621 auto-generated briefs (R4, 2026-08-28).
- *Precursor's current state:* the 2026-10-28 daily note shows 22 loops needing attention (17 failed, 5 killed) and 356 inbox items pending routing (R13). Cost ~$1,970/mo for one user, 13.7% call error rate (R4).
- *Keel v1 customer discovery:* 0 of 12 at the Phase-0 gate (§3 item 6) (R4).
- *Auctus outbound:* zero paying clients; Stanton lost (R2, R7 2026-10-07). Persona deck built from 99 recovered call outcomes: 53 connects, 0 booked (R2, sales-trainer entry). 7 cold emails "sent" 2026-10-20: 5 hard-bounced, 2 delivered, 0 replies (R7, 2026-10-27). Free 20-minute call slots for 10-23/24 and 10-30/31: 0 bookings (R7, 2026-10-23, 10-26). Auctus Instagram: 29 posts, 25 followers, 0 reels posted (R7, 2026-10-23).
- *Founder-account distribution (WARRANT/MUSTER, 2026-10-14..27):* `log/posts.csv` has a header and no rows; `scorecard.md` reads NO-READ, 0 impressions, 0 signups for both (R14).
- *Keel social test:* a Keel carousel caption ("Every assistant waits for you to ask…", "DM me 'keel'") was written 2026-10-23. captions.md says "Nothing here is posted. Kenneth posts each one himself." No posted date or response was found (R15).
- *Alt. Ego:* friends beta, 7-day funnel 42 views → 15 starts → 6 completes (R2).
- *S&T networking (a different product, a channel he has run):* LinkedIn-opened 89/213 vs cold email 0/66 (R20).

**Ratified kill check on this venture in `decisions/`**
- None. No file in `decisions/` mentions Keel, the attention layer or the title-agency vertical (R19).
- The only kill check is in `projects/keel.md`: "Kill check: 2026-11-28," killed if fewer than 4 of 12 Phase-0 operators accept observation, OR the Phase-1 operator opens the morning push fewer than 5 of 7 mornings by week four, OR cost-to-serve exceeds $150/user/mo (R4). The registry copies it with source `projects/keel.md` (R2). The first condition was met on 2026-09-14 for the title vertical (R4).
- The 2026-09-15 daily brief said a `/decision-retro` on the 08-29 title pick was owed (R16). No such decision file exists (R19).

---

## 6. The prototype

Path: `os/forge/ventures/keel/prototype/index.html` (R18). One self-contained file: React 18.3.1, Framer Motion 10.18, Babel 7.24.7 and Tailwind 3.4.16 from pinned CDNs. It won't draw offline. No backend, no storage, no connectors; all people and companies are invented on `.example` addresses. ANVIL's status file says it "parses, NEVER rendered" (R5). The clerk read the source and didn't render it either.

What the user sees, in order:
1. **Top bar:** Keel wordmark (a hull-and-keel mark) and "Prototype. Every name is invented, and nothing on this page sends."
2. **A push notification card:** "Keel · 7:40 am — 5 decisions are drafted and waiting for you. Nothing has been sent."
3. **Headline:** "Five decisions, already drafted." The number counts down as items clear. The lede reads: "Overnight, Keel read 214 new emails and three calendars and drafted the five that need a yes from you. Approve, hold or kill each one. Nothing goes out until you approve it."
4. **"Still open in your head":** a browser-style tab strip with one tab per role and an open-count badge: Fundraise (2), Team (1), Cash (1), Hiring (1). A tab disappears when its items are cleared. A held item shows "back at 8 am."
5. **The decision card** (a queue list sits on the left at ≥900px wide). Each card has a kind chip, the role, "N of 5," a title, who it concerns, "Why it's here" (what Keel noticed), the drafted message (To, Subject, body) with an **Edit draft** toggle, and "If you approve:", which states exactly what would be sent or changed. The five persona items (founder "Rae Calder," company "Lumen Pantry"):
   - Reply to an investor partner with a data-room link and a Thursday 2:30 call hold (Fundraise).
   - Move a design review from 11:00 to 3:00 pm because it overlaps a dentist appointment. Shown as a mini calendar with the dashed old slot, the solid new slot and a striped overlap (Team).
   - Nudge a customer on invoice 1042, $4,800, 12 days past due, 1 reminder already sent. Shown as a facts grid (Cash).
   - Send a candidate a next-step booking link (Hiring).
   - Decline an investor panel that clashes with a board meeting (Fundraise).
6. **Action bar:** **Approve** (A), **Hold** (H, "until tomorrow, 8:00 am"), **Kill** (K, "throws the draft away"). Keyboard shortcuts, plus E to edit.
7. **Result screen, "What happens now":** a ledger of each item's outcome and its effect (or "Nothing sent"), marked "your edit" where the draft was changed. Then a tally: "N approved, N held, N killed. Sent from this page: nothing." The headline becomes "Nothing left running in the background." (or "Clear until tomorrow, 8:00 am." if anything was held), with "You made 5 decisions in X s. Keel's next push is at 1:30 pm…" and a **Run it again** button.

Not shown in the prototype: connecting a mail or calendar account, onboarding, how drafts are generated or how accurate they are, settings, pricing, a phone or app surface, any invoice/accounting connector (the invoice card implies one; R1 names only mail and calendar), and the "weekly drift number" / measure-against-stated-priorities feature that R4 describes as part of the attention layer.

An earlier Keel prototype was published 2026-08-28 as a claude.ai artifact (R4 log). The council's prototype is the file above.

---

## 7. Open unknowns

**Marked UNKNOWN in PITCH.md (R1)**
- What the target users do today.
- Why now.
- Whether JARVIS transfers to other founders.
- Kenneth's hours per week on Keel.
- The name "Keel": trademark and domain unverified. At least two other "Keel" software products exist (W26, W27).

**Not found this session**
- A primary count of the pitched buyer (founders/solo execs with no EA) (§2a).
- Any data on what that buyer currently pays for or does instead (§1d).
- Whether ChatGPT Pulse has reached the Plus tier, or Google CC has gone past early access (W5, W7: launch-era only).
- Whether Copilot's agentic Outlook features have left Frontier or reached any free tier (W11, W12).
- Cora's current tiers on its own pricing page (W1, W2 are third-party).
- The x.ai/Amy shutdown date and stated reason (§3 item 5). The Jamie/Pragmatic shutdown post exists only as a pages.dev mirror (W15).
- The Gmail CASA tier and cost for a product that drafts **and sends** (send/compose scopes) (W20–W22 conflict on tiers).
- Cost-to-serve for a $20–50 version. The only measurement is JARVIS at ~$1,970/mo/user (R4); R4's $5–15 target is an internal estimate (§2c).
- Whether the 2026-10-23 Keel carousel was posted, and any comments or DMs (R15).
- Any conversation with a founder or solo exec about this version. None is logged in the repo (R1, R2, R4).

**Repo facts that sit beside the pitch (reported, not weighed)**
- R4's three "load-bearing claims" were: runs without you; shows its work and asks; **"It knows one vertical deeply. Horizontal assistants compete with free."** R1 carries the first two and not the third.
- R4: "Every disclosed shutdown was $20–50/mo" and "Price against the human, not the app." R1 prices at $20–50/user/mo.
- R10 (2026-08-29) found R4's two Phase-2/3 cost rules contradict each other above two seats, and that the 15%-of-revenue rule binds first. Both rules were written for the retainer price.

---

## Sources

**Repo**
- R1 `os/forge/ventures/keel/council/2026-10-29/PITCH.md`
- R2 `os/forge/ventures/registry.json` (updated 2026-10-29)
- R3 `compass.md` (refreshed 2026-06-20)
- R4 `projects/keel.md`
- R5 `os/forge/2026-10-29-keel-council-status.md`
- R6 `os/forge/MEMORY.md` (2026-10-29 entry, line 269)
- R7 `os/auctus/MEMORY.md` (entries 2026-10-04 to 10-27)
- R8 `JARVIS/wiki/raw/agents/mercedes/2026-08-28-ai-ea-landscape.md` (bracketed numbers = its source list; not re-verified)
- R9 `JARVIS/wiki/raw/agents/berkshire/2026-08-28-the-ai-chief-of-staff-market-is-a-feature-race.md` (bracketed numbers = its source list; not re-verified)
- R10 auto-memory `project_ea_product_keel_research.md` (2026-08-29)
- R11 auto-memory `user_education_recruiting_facts.md`
- R12 `JARVIS/wiki/raw/agents/chairman/2026-10-27-executive-brief.md`
- R13 `journal/daily/2026-10-28.md`
- R14 `os/forge/distribution/founder-launch/MEASURE.md`, `log/posts.csv`, `log/scorecard.md`
- R15 `os/forge/distribution/2026-10-23-wireframes/captions.md`
- R16 `journal/daily/2026-09-14.md`, `journal/daily/2026-09-15.md`
- R17 `CLAUDE.md` (repo root, §1 and §8)
- R18 `os/forge/ventures/keel/prototype/index.html`
- R19 `decisions/` (grep for keel / attention layer / executive assistant / title agenc: 0 files)
- R20 auto-memory index `MEMORY.md` (Connect path layer line; PHYS 1001 and Calc II lines)

**Web, checked this session**
- W1 https://tooldirectory.ai/tools/cora
- W2 https://toolchief-site.pages.dev/best-of/every-to-review/
- W3 https://nairametrics.com/2025/09/26/openai-unveils-chatgpt-pulse-an-ai-assistant-for-daily-updates/
- W4 https://www.axios.com/2025/09/25/chatgpt-prompts-you-pulse-openai
- W5 https://www.sentisight.ai/when-will-chatgpt-pulse-be-available-for-plus-and-free-users/
- W6 https://siliconangle.com/2025/12/16/google-tests-cc-ai-agent-summarize-email-calendars-documents/
- W7 https://www.tomsguide.com/ai/google-just-launched-a-new-ai-agent-that-runs-your-inbox-heres-what-cc-actually-does
- W8 https://sifted.eu/articles/ai-exec-assistant-startup-fyxer-raises-30m-to-expand-to-the-us
- W9 https://finder.techleap.nl/news/note/fyxer-ai-secures-30m-series-b-amid-rapid-revenue-growth
- W10 https://uk.entrepreneur.com/entrepreneurs/uk100-start-ups-fyxer-ai
- W11 https://www.thurrott.com/cloud/335438/copilot-in-outlook-can-now-proactively-manage-your-inbox-and-calendar
- W12 https://support.microsoft.com/en-us/outlook/use-microsoft-365-copilot-in-outlook-to-manage-your-inbox-frontier
- W13 https://itbrief.com.au/story/microsoft-adds-agentic-copilot-tools-to-outlook-inbox
- W14 https://office-watch.com/2025/microsoft-365-copilot-business-a-cheaper-ai-add-on-for-small-organizations/
- W15 https://www-94d.pages.dev/pragmatic-sunset (mirror; direct fetch failed DNS this session, content from search index)
- W16 https://www-heyjamie-ai.pages.dev/blog/public-announcement.html (mirror)
- W17 https://www.siliconindia.com/news/startups/ai-startup-astra-winds-down-after-struggling-to-scale-and-align-nid-237193-cid-19.html
- W18 https://techcrunch.com/2014/05/21/x-ai-lands-2m-to-build-amy-an-ai-powered-personal-assistant-for-meetings/
- W20 https://www.theregister.com/2019/02/11/google_gmail_developer/
- W21 https://www.indiehackers.com/product/mailnotes
- W22 https://developer.nylas.com/docs/cookbook/use-cases/build/google-oauth-scopes/
- W23 https://www.census.gov/library/stories/2025/05/smallest-businesses.html (2022 NES, 29.8M)
- W24 https://www.usecarly.com/blog/small-business-statistics/ (secondary, SUSB 2022)
- W25 https://www.census.gov/programs-surveys/susb/news-and-updates/news.All.List_488140413.html
- W26 https://www.producthunt.com/posts/keel-3
- W27 https://earlybird.com/companies/keel

(W19 unused. The `UNSOURCED` count below counts distinct claims: the ~200K CEO count; the 300–500K TAM; the 100–200K greenfield segment; no primary count of the pitched buyer; no data on current behavior; the 0.5–2% penetration curve; the $5–15 cost target; the x.ai $11.3M / Bizzabo 2021 line.)

Sources: 46 cited, 8 UNSOURCED.

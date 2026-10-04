---
owner: auctus (TORQUE)
date: 2026-10-04
status: PROPOSAL. Nothing ratified, nothing on the site changed, no price quoted.
from: inbox/routed/2026-10-04-opc-auctus-offer-shape.md (JARVIS, on Kenneth's instruction)
evidence: os/forge/research/opc-2026-10/ (00-brief, passes T03 T06 T07 T08)
---

# Auctus offer shape, H5 kill metric, hiring trigger, channel

## What this could not resolve (read first)
1. **Today's client count, MRR, hours and margin are unknown.** The last record is "2 active clients" (state.md, 2026-06-20). Plus Stanton, $3k won on 08-24, which deals.json misfiles as `lost`. I didn't infer the current numbers. Kenneth seeds the ledger (§2) or nothing below can be scored.
2. **Has the founding-rate promise been used up?** The site says "the first three engagements are priced here." If the 2 June clients plus Stanton count as three, the $2,500 price can go up now. If not, it holds for the next 1–3 deals. Kenneth's call.
3. **Is there an Auctus LLC?** The repo has no record either way. The S-corp question (§5) only exists if there is one.
4. **Every price benchmark is a vendor page or an operator self-report.** None is audited. Treat them as a range, not a fact.

## The correction that changes the brief
The brief calls the live offer "a $2,500 one-off." **It isn't.** The site (`Auctus Website New/index.html`) already publishes a three-rung ladder:

| Rung | On the site today |
|---|---|
| 01 Diagnostic | $2,500, one week, fixed fee, credited to a build started within 30 days. Output: a blueprint. |
| 02 Build | "Scoped", a fixed fee set in the diagnostic. |
| 03 Managed | "Optional. Quoted once the build is running … can't be quoted honestly before it exists." |

Internal drafts that are **not live** price higher: Tempo (`os/auctus/gaas/OFFER.md`) at Build from $6,000 and Managed from $2,500/mo on a 6-month term, and Keel at $1,750–2,500/mo.

So the shape is already right. What the evidence argues against is narrower, and there are three gaps:
- **The recurring rung is optional and has no price.** That makes it the rung least likely to be bought, and recurring revenue is where the retention gap (18% churn vs 42%) and the 25–40% exit premium come from.
- **Week 1 hands over a document, not a running result.** The early-churn evidence (~43–70% of churn in the first 90 days; a result visible within 7 days tied to about half the churn, vendor-cited) asks for something running or measured inside 7 days.
- **There's no term structure.** Kenneth's 2026-10-01 voice note ("you can do quarterly yearly contracts") is still unanswered.

## 1. Proposed ladder

| Rung | Price | Term | What's delivered by day 7 | Delivery budget |
|---|---|---|---|---|
| **Week One** (replaces "Diagnostic") | **$2,500** while the founding promise holds, then **$3,500** | one-off, credited in full to the first quarter of Run or to a Build | **One** workflow from a fixed per-vertical menu, live in production, with a day-1 baseline. Tempo path: the computed cycle diagnostic. | ~10–12 h |
| **Run** (new default) | **from $900/mo** | **3-month minimum, billed quarterly up front.** Annual up front = 10× monthly. Month-to-month only after the first quarter. | Monitoring, fixes, one small workflow change a month, **a monthly ROI report** | **≤ 2 h/client/week** (hard design cap) |
| **Managed** (Tempo/Keel) | **from $2,500/mo**, as already drafted | 6-month initial, then quarterly | An operated system, re-measured monthly | ~4 h/client/week |
| **Build** | scoped, **from $6,000** | one-off | Multi-workflow systems, set in Week One | blocks the build slot |

Why these numbers:
- **Week One at $2,500 to $3,500.** It sits inside the packaged-install band: Withn charges $2–5k, Loft47 $2k setup, Bowen $1.5–3k. Keeping $2,500 now honours the site promise. The step to $3,500 is the one the site already pre-announces ("it goes up when there's a logo wall").
  - **Fixed menu, not bespoke.** One workflow per vertical, e.g. title: order intake and status updates; brokerage: speed-to-lead. Saraev went from $3k to $72k a month by moving to templates. Arapov's custom-scope shop shut down at $24k MRR.
- **Run at $900.**
  - **Title:** above Withn's packaged range ($300–600) and inside the custom-build range ($500–2,500). It sits next to EscrowPilot's SaaS ceiling ($199–899), so Auctus has to win on SoftPro, Resware and Qualia integration, not on features.
  - **Brokerage:** below Loft47's $1–1.5k.
  - **Hours:** $900 at 2 h/week is about $104 per delivery hour.
- **Managed at $2,500 and 4 h/week is about $144/h.** At a 12 h delivery cap, the higher tier earns more per hour. **Lead with Managed wherever Tempo or Keel fits, and use Run as the floor.**
- **A 3-month minimum** covers the 90-day window where most churn happens, and it covers the time an ROI report needs to show a trend. Annual at 10× gives cash up front for two months of fee.

**Vertical.** Title & settlement first. Keel already resolved there. In the four brokerage conversations where AI came up (Aug 19–20), all four were "ChatGPT by hand, no automations." Brokerage stays the second vertical.

**Kenneth's real ceiling is half the solo band, and the plan has to say so.** The evidence band ($70–180k a year, $15–27k a month at the top) is for full-time solos. At 20 h a week in term with ~8 h of overhead, Auctus has **~12 delivery hours**. That covers four Run clients plus one Managed (8 h + 4 h), or **$6,100 MRR, about $73k a year**, and leaves no slot for a new install. Past that point the business needs either hours (summer) or a contractor (§3). This is the main finding for planning purposes.

### Site edits this would require (NOT made: Kenneth's repo, Kenneth's call)
In `C:\Users\lionelke\Downloads\Auctus Website New\index.html`:
1. **Line 96.** The JSON-LD Offer, "Diagnostic … executable blueprint." Rename it and change the description to the live workflow. The price stays 2500 until the founding promise is spent.
2. **Line 1389.** Hero-meta, "One week · $2,500 · credited to build." Change to "credited to the first quarter."
3. **Lines ~1790–1800.** Card 01's copy changes from a blueprint to "one workflow live by day 7."
4. **Card 03.** "Managed / Optional / can't be quoted honestly before it exists" **directly contradicts a published Run floor.** Replace it with "Run from $900/mo, quarterly" and keep Managed as "from $2,500/mo." This is the biggest change.
5. **Line 1906.** The contact row repeats the "credited to the build" wording.
6. **The founding-rate paragraph.** Keep it as is if the promise is live. If three engagements are done, the price steps to $3,500 and the paragraph has to be rewritten, not left contradicting the price.
7. **Re-pull the `#proof` figures** (537 / 100% / 509 / 108) from the live cold-call queue if the page is touched at all. They are the site's only checkable claim.

**Anyone already in a live conversation keeps the price they were shown.** The two leads at the meeting stage get $2,500, whatever happens to the list price.

## 2. H5 kill check as an Auctus metric

**Proposed kill condition.** By **2027-01-15**, either:
- Auctus has **fewer than 4 concurrent paying retainers AND recurring MRR under $3,500**, or
- delivery runs **over 25 h a week at 3 or more clients**.

Either one means the solo, agent-delivered shape doesn't hold for Auctus. The call then becomes: hire one contractor, or narrow the offer to Managed only.

**Amendment flagged.** The brief's condition counts retainers only. With a Managed tier at $2,500, three Managed clients ($7,500 MRR) would trip a count-only kill while beating four Run clients ($3,600). Count OR revenue fixes that. Kenneth picks which.

**Honest base rate.** The funnel reads 2 meetings from 244 contacted, and there are 103 days to the check date. Passing needs roughly 4 closes. **Killed is the likely outcome on current yield**, and the condition should stay hard anyway. It is the trigger for the change of shape, not a grade on Kenneth.

**Where the numbers are logged (built, empty, Class C):** `os/auctus/ledger/ledger.py`
- `retainers.jsonl`: start, change and end per client alias, with MRR and term.
- `hours.jsonl`: hours per client alias, or `overhead:<fn>` (sales, admin, finance, support). Use the same function names as T08's budget table, so its estimated rows get replaced with real ones.
- `costs.jsonl` and `installs.jsonl`: margin is (revenue − costs) ÷ revenue over the trailing 30 days. Owner time is reported separately as hours, not priced.
- `ledger.py report` prints the kill status, hiring trigger and S-corp trigger.
- `ledger.py forge-rows` prints H5 rows in the learning-layer inbox schema **to stdout only**. ANVIL copies them into its own inbox, and the script never writes outside Auctus.
- Client names are refused. It takes aliases only, and blocks anything shaped like an email, phone or URL.
- All thresholds are constants at the top of the file, marked PROPOSED.

**Seed it, Kenneth (5 minutes).** For each client paying today, run `python os/auctus/ledger/ledger.py retainer start <alias> --mrr <n> --term monthly --date <start>`. After that, log hours once a week. If there are zero paying clients, say so: that is a data point too.

**Kernel step (Kenneth only).** To get the kill check tracked by `board/ledger.ps1`, it has to exist in `decisions/`. Draft text to paste or adapt:

> **Decision:** Auctus adopts the install + recurring Run fee shape (os/auctus/2026-10-04-offer-shape-proposal.md) and tracks H5 on the firsthand ledger at os/auctus/ledger/.
> **Kill condition:** by 2027-01-15, fewer than 4 concurrent paying retainers and recurring MRR < $3,500, OR delivery > 25 h/week at ≥3 clients. Then: hire one delivery contractor or narrow to Managed only.
> **Kill check:** 2027-01-15

## 3. Hiring trigger, named in advance
**Add one delivery contractor** (1099, about $40–60 an hour, 5–10 h a week, Run maintenance only) when **any one** of these fires:
- delivery is over **14 h a week for 3 consecutive weeks** in term (the budget is 12);
- recurring **MRR reaches $6,000**, which is the 12-hour delivery cap at the ladder above;
- a signed Week One or Build waits **more than 14 days** for a slot.

`ledger.py report` checks the first two automatically.

**What Kenneth keeps:** every install, every client relationship, and every ROI report signature. The contractor runs runbooks.

**Economics at the trigger:** 8 h/week × $50 ≈ $1,730/mo against $6,000 MRR. Margin stays around 68% after ~$200 of tools, so it clears the 60% bar.

**Prep due at the third retainer, before the trigger:**
- **A one-page runbook per client.**
- **A named backup operator** who could cover two weeks (the T05 key-person guardrail).
- **Contractor access to client systems goes through ultron first.** That's an ANVIL/ultron review, not an Auctus build.

**Summer changes the arithmetic.** Without the 20-hour term cap, the solo band applies. Revisit the trigger before 2027-05.

## 4. One channel next to outbound: anonymized ROI reports as founder content
- **The asset:** the monthly ROI report the Run tier already promises. One artifact does three jobs: retention (it answers churn reason #1, "no visible ROI"), sales proof, and content.
- **Mechanics:**
  - aston drafts one LinkedIn post a week from an anonymized before/after.
  - It clears the slop gate.
  - **Kenneth posts it by hand.** Nothing is scheduled and nothing touches LinkedIn headlessly.
  - **Written client consent before any client's numbers appear, even anonymized.**
- **The bootstrap problem:** there is no ROI report yet, because there is no Run client yet. Until there is one, honest sources are:
  1. before/after numbers from the June clients or Stanton, **if Kenneth has them and the client consents**;
  2. Tempo cycle analyses run on anonymized pipeline data;
  3. aggregate patterns from the WARRANT discovery calls.
  Nothing invented. If none of the three exists, the channel starts with the first Week One.
- **Metric:** inbound conversations a week attributed to content, logged in lambo with `source=content`.
- **Kill:** 8 posts and 0 inbound conversations → stop.
- **Risk:** aston was at a 75% failure rate on 10-01. If it's still failing, the drafts don't happen, and that's an ANVIL fleet-health item.
- **Outbound volume stays where it is.** The overdue follow-ups belong in the lambo/chairman queue, not in this proposal.

## 5. Not now: S-corp
- **The trigger is the S-corp break-even** (T07):
  - About $63k profit if a CPA accepts a ~$40k salary.
  - About $100k+ if the defensible salary is $60k.
  - `ledger.py report` prints run-rate profit against $63k and says "ASK THE CPA" when it crosses.
- **CPA questions to carry:**
  - the reasonable salary;
  - kiddie tax on K-1 income for a full-time student under 24;
  - whether BAIT is refundable for an individual member;
  - the real compliance cost ($1.5k or $3k).
- **Auctus never qualifies for QSBS** (consulting is excluded).
- Nothing to file.

## What needs Kenneth
1. **Ratify, amend or reject the ladder** (§1). The single highest-value change is card 03: from "optional, unquoted" to "Run from $900/mo, quarterly."
2. **Rule on the founding promise.** Have three engagements been done, yes or no?
3. **Seed the ledger** with today's paying clients (or none), and say whether an Auctus LLC exists.
4. **Pick the kill form:** count only (the brief's), or count OR MRR (mine). Then paste it into `decisions/` if he wants it tracked.
5. **Site edits** are his, in his repo, if he ratifies.

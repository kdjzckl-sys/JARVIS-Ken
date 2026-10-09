---
name: Julia Grugan
network: s-and-t
tier: analyst
entry: sourced
role: CMBS Trading Analyst — Securitized Products Trading, Santander US Capital Markets
firm: Santander US Capital Markets LLC (firm CRD 150696) — 437 Madison Avenue, 6th Floor, New York, NY 10022
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-18
first_touch: ""
planned_first_touch: 2026-11-20
last_touch: ""
next_touch: 2026-11-20
priority: high
pirate_overlap: false
email: ""
email_pattern: "julia.grugan@santander.us"
email_pattern_basis: "santander us capital markets published format (low confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
phone: ""
channel: unspecified
channel_verified: none
channel_source: ""
email_source: ""
email_verified: ""
inbox: ""
channel_checked: ""
blocked_by: "TWO conditions, both dated. (1) TITLE TRUST - the string 'CMBS Trading Analyst' comes from theorg.com, a third-party aggregator, NOT from a Santander-published page. Firm, CRD, branch, registration dates and prior firm are all FINRA first-party and are NOT in question; only the title string is aggregator-sourced. This is the same handling molly-kramer.md carried for months until an EDGAR signature block read her title first-party. Unblock by reading the title off a firm-owned or filed surface (an ABS/SFVegas conference agenda, an EDGAR deal signature block, a Santander-published page). (2) HOUSE ORDER - she is the EIGHTH file at 437 Madison and sits behind three warm doors and three cold ones. See the send-order note below."
source_urls:
  - https://api.brokercheck.finra.org/search/individual/7929266?hl=true&includePrevious=true&wt=json
  - https://theorg.com/org/santander-us/org-chart/julia-grugan
  - https://theorg.com/org/santander-us/org-chart/kenneth-dinovo
headline: "J.P. Morgan to Santander in your first year"
queued_at: "2026-09-28"
gmail_draft_at: "2026-10-08"
---

# Julia Grugan

## Gate fields — cleared, but field 3 is the weak one and it is labelled as such

| Field | Value | Source | First-party? |
|---|---|---|---|
| Full name | **Julia Grugan** | FINRA BrokerCheck, individual CRD **7929266** | **yes** |
| Current firm | **SANTANDER US CAPITAL MARKETS LLC**, firm CRD **150696** | same | **yes** |
| Branch | **437 Madison Avenue, 6th Floor, New York, NY 10022** | same | **yes** |
| Registered there since | **2025-06-30** | same | **yes** |
| Industry entry | **2025-02-23** — nineteen months | same | **yes** |
| Prior seat | **J.P. MORGAN SECURITIES**, 2025-02-20 → 2025-06-25 | same | **yes** |
| Disclosures | **None** | same | **yes** |
| **Title** | **"CMBS Trading Analyst"** | **theorg.com — a third-party aggregator** | ⚠ **NO** |

## ⚠ The title is reported, not read. This file says so, and it is blocked on it.

`"jobTitle": "CMBS Trading Analyst"` appears three ways on her theorg profile (`jobTitle`,
`currentRole`, and a `roleTimeline` entry marked `current: true, startDate: June 2025`). The dates
cross-validate against FINRA **to the day** — theorg says "since June 2025", BrokerCheck says
registered **2025-06-30**.

**That corroboration is real, and it corroborates the wrong thing.** Two sources agreeing on *when
she joined* is strong evidence about employment and tenure. **It is not evidence about her title,
because FINRA has no title field at all** — it cannot confirm or contradict a rank. The title
remains single-sourced to an aggregator.

**This is precisely the handling `molly-kramer.md` carried for months** — "reported, not read" —
until an EDGAR EX-1.1 signature block printed `Title: Executive Director` first-party. **Same
standard applies here and the file is blocked on it.**

> **Why she enters anyway, rather than being held out entirely:** the `tier` is robust to the title
> being imprecise. **Nineteen months of industry tenure puts her in the `analyst` band on the FINRA
> record alone**, independent of what theorg says the words are. `contacts/README.md`: *`analyst` =
> Analyst, research associate, junior trader, 0–3 yrs out.* **The tier does not depend on the weak
> field.** What depends on it is whether a message can name her desk — and until the title is read
> first-party, **no message may say "CMBS" or "securitized products" to her.**

## Why this person matters — the exact profile the lane's target mix exists to grow

**She is a first-year analyst on a trading desk at 437 Madison Avenue, and Kenneth already has three
warm contacts in that building** — including an MD who took his phone call.

The org chart lists her as a direct report of **Kenneth Dinovo, Managing Director, Head of Securitized
Products Trading**. She passed the **SIE in 6/2024** (so a 2024 graduate), then **Series 79, 52, 63
and 7 all inside 2025** — and moved from **J.P. Morgan Securities to Santander after four months**.

**The trade:** she is eighteen months ahead of Kenneth, not eighteen years. She was sitting exams a
year ago. `README`: *analyst is the highest-yield tier and the most under-built — they sit closest to
campus recruiting, often ARE the campus team, and forwarding a name to a staffer costs them nothing.
They answer students.*

## Send order — EIGHTH door at 437 Madison, and that is the binding constraint, not her value

437 Madison now holds **eight files**. In date order: `chris-bracco` 09-18 (**warm, MD, spoke by
phone**), `ryan-mcneilly` 09-22 (**warm**), `david-bradley` 09-25 (**warm**), `molly-kramer` 10-21
(cold, conditional), `gareth-davies` 10-30 (cold), `richard-zobkiw` 11-13 (cold),
`robert-torres` undated (cold, conditional), and this file.

**On pure tier logic she should go FIRST — junior, best-reply-rate, exactly the seat the lane is
short of. She is dated LAST on 2026-11-20 anyway, and the reason is worth writing down:**

> **A ninth note into one building is not a sourcing win, it is a pattern.** Three of the eight
> doors are warm and dormant 161–255 days; if any of them replies, **the right move is to ask that
> person for an introduction to the junior desk, not to cold-open her separately.** A warm
> introduction to a first-year analyst from an MD in her own building is worth more than any cold
> note this CRM can write, and sending the cold note first destroys the option.

**Revisit 2026-10-19** alongside the Kramer condition. **If any warm 437 Madison door has replied,
drop this cold note and route the ask through that reply instead.**

## Draft — NOT WRITTEN. Blocked on two conditions, by design.

No channel has been retrieved, the title is aggregator-grade, and six doors sit ahead of her in the
same building. **Never construct a Santander email pattern** — the 09-17 pass established that EDGAR
redacts every counterparty address as `[***]`, and the one real firm address on file
(`equity-syndicate@santander.us`) is **a deal desk's prospectus-request queue that must never carry a
student's networking note.**

## Touchpoints

- 2026-09-18 — Sourced. FINRA BrokerCheck firm-filter sweep of CRD 150696 (684 active reps), segmented by exam category. Five-field gate cleared with field 3 explicitly labelled aggregator-grade. Entered blocked on title-trust + house order, staged 2026-11-20 behind every other 437 Madison door. Nothing sent.

## Notes

- **The FINRA firm-filter API is the reusable asset from this sweep**, not this one name:
  `api.brokercheck.finra.org/search/individual?...&firm=150696` returns **684 unique active reps**
  with branch address, registration date and `daysInIndustryCalculatedDate`. The individual-detail
  endpoint adds **exam categories, which segment desks**: **Series 57 = trader, Series 3 =
  futures/FX/macro, Series 79 = banking/levfin.** That produced a clean **148-person New York junior
  band**. **The roster is built; the bottleneck is purely the title layer.** Point the next pass at
  surfaces that print ranks — conference agendas, EDGAR deal signature blocks — not at re-deriving
  the roster.
- ⚠ **LinkedIn is structurally unavailable for titles and this is now settled.** It does not merely
  block `curl` with HTTP 999 — a logged-out render **masks every job title with asterisks**
  (`**** *********`). **There is no non-logged-in way to read a title there, so there is no version
  of this that is worth attempting.** Do not re-test.
- **Dead surfaces confirmed this sweep, do not re-spend:** `portfolio-strategy.apsec.com` publishes
  7–12 strategists, all MD-tier, and its RSS carries no ranks; the CFTC 1.55(k) disclosure has
  excellent name/title/bio blocks but lists **only CFTC "principals"**, i.e. C-suite; EDGAR
  filer-side for CIK 1465857 is nothing but X-17A-5 annual financials; `santandercib.com` has no team
  roster; NY Fed FX Committee and TMPG rosters print names and titles but **Santander is not a
  member**; Seton Hall's own alumni and colloquium pages return **zero Santander**.

## Draft - first touch (volume batch, 2026-09-28)

**Subject:** J.P. Morgan to Santander in your first year

**Personal hook:** FINRA BrokerCheck: J.P. Morgan Securities Feb to Jun 2025, then Santander US Capital Markets from 2025-06-30.

**Hook source:** https://api.brokercheck.finra.org/search/individual/7929266 (FINRA, first-party)

**VERIFY:** ORDERING HOLD: eighth file at 437 Madison; file says if any warm door there (Bracco, Ryan McNeilly, Bradley) replies, drop this and route via the warm reply. Title 'CMBS Trading Analyst' is aggregator-only (theorg), so the note names no desk. File said never construct a Santander address: pattern julia.grugan@santander.us is LOW confidence, never observed.

```
Julia -

You went from J.P. Morgan Securities to Santander US Capital Markets within your first few months in the industry. That's a fast call to make as a first-year, and you made it about three years before I'll be making mine.

I'm a Math Finance sophomore at Seton Hall aiming at a markets desk for Summer 2028.

What did you know by month four that made the move the right one?

Kenneth
```

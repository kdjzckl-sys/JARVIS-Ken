---
agent: pirate
date: 2026-09-14
slug: edgar-is-an-issuer-not-an-alma-mater
lane: alumni-relations
area: "[[Hall Street Fund]]"
tags: [pirate, alumni, hall-street-fund, seton-hall, sourcing, outreach-drafts]
entities: ["[[Hall Street Fund]]", "[[Seton Hall University]]", "[[Stillman School of Business]]", "[[Prachi Makkar]]", "[[Stephen A. Lovelette]]", "[[Frederick Herrmann]]", "[[Shannon Fitzgerald]]", "[[Henry D'Alessandro]]", "[[Matthew Salzillo]]"]
status: raw
---

# Pirate run, 2026-09-14 — EDGAR is an issuer, not an alma mater

**Mode: source + draft.** Zero sends, zero automation, no LinkedIn action.

## Headline numbers

| Metric | Count |
|---|---|
| Net-new **verified** alumni | **0** |
| Net-new **unverified** rows | **4** |
| Names **rejected at the gate**, logged so they are not re-derived | **4** |
| **Already-banked names re-derived** at full cost | **3** |
| Drafts written | **4** — **BL, BL2, BM, BM2** |
| Corrections to existing rows | **4** |
| Surfaces **closed** | **7** |
| Surfaces **opened** | **1** |
| Common-surname merges **refused** | **2** (3rd and 4th recorded instances) |

## The stop rule held a fourth run

Tested in both forms, and the pattern is written as a character class so the files cannot match their own test.

- Key form — `grep -c 'status:[ ]se[n]t' pipeline.md` → **0**
- Column form — `awk -F'|' '{print $6}' pipeline.md`, tallied → **44 `drafted` · 33 `sourced` · 0 `sent`**

Both forms were re-run *after* writing, and both still return 0. **The judge lane stays closed. Nothing was
re-dated.** BB, AE, AU and AP keep Wed 2026-09-09 in the past, unsent. Neither new draft is a judge ask.

## The finding: Seton Hall is an EDGAR *issuer*, which is why the school-name vein always overpromised

The 2026-09-12 run closed the EDGAR full-text vein at 562 filings across ten form types. Unrestricted, the phrase
`"Seton Hall University"` returns **9,428 filings** — sixteen times what was swept. That looks like a premature
closure. It is not.

The dominant population of that phrase in EDGAR is not biography. It is this, repeated across every New Jersey
municipal bond fund's schedule of investments:

> *"New Jersey Educational Facilities Authority, Revenue Bonds, **Seton Hall University**, Series 2013D"*

**The University issues municipal debt.** Its name appears far more often as a line in a bond portfolio than as a
line in a bio. The 09-12 sweep read the form types where bios live and missed almost nothing.

**Operational rule, for every future run: do not query EDGAR by the school name.** Two better queries were run and
both are now enumerated and closed:

| Query | Filings | Unique SHU context blocks | Net-new verified |
|---|---|---|---|
| `"Stillman School of Business"` | 491 (479 parsed) | 146 | **0** |
| `"Seton Hall University"` ANDed with 35 target firm names, 2023+ | 548 unique (532 parsed) | 219 | **0** |

**Surface (a) from the 09-12 hand-off is worked and closed.** The mechanic is real — EDGAR full-text ANDs multiple
quoted phrases, so `q="Seton Hall University" "Jefferies"` is a genuine firm-scoped query. It produced no verified
name across Jefferies, Lord Abbett, PGIM, Guggenheim, Cantor, StoneX, Piper Sandler, Stifel, BTIG, Oppenheimer,
Raymond James, Neuberger, Cohen & Steers, Virtus, MetLife IM, NYLIM, Nuveen, Brandywine, First Eagle, Angelo
Gordon, Blue Owl, Apollo, Ares, Golub, Antares, MIAX, Cboe, Nasdaq, ICE, Tradeweb, MarketAxess, Virtu, Jane
Street, Susquehanna, Millennium, Balyasny, Point72 and Schonfeld.

## The costly lesson: three of the run's best "finds" were already on file

A search surfaced **Henry "Hank" F. D'Alessandro '85** — Morgan Stanley MD, Vice Chairman of North America Private
Credit, **and Chair of Seton Hall's Board of Regents** — with a perfect five-field record and an on-point
"why-them" (the fund reports to the board he chairs). He is **row 59 of `pipeline.md`**, banked with the identical
source URL. Same for **Mary Pat Christie M.B.A. '92** (row 61) and **James P. Cullen** (row 101).

> **The CRM is now large enough that a name must be grepped against `pipeline.md` and `unverified.md` BEFORE it is
> verified, not after.** The check costs one command; the verification costs a quarter of a run.

## Net-new unverified (4) — each with the blocked field named

1. **Frederick Herrmann, CFA, CPA** — MD and **co-head of BlackRock's quantitative equity team**; prior Quantitative
   Equities Group at Weiss, Peck & Greer. *"an MS degree from the W. Paul Stillman School of Business at Seton Hall
   University **in 1987**."* **A printed Seton Hall degree WITH a printed year is rare.** *Blocked: current seat* —
   sources are 2003/2005, and **FINRA returns no record**. The Herbst '85 shape inverted.
2. **Shannon Fitzgerald, Esq.** — Founder and MD, **Regulatory Ridge, LLC**; 25 years advising ATSs, broker-dealers
   and national securities exchanges; ex-Assistant GC at **Direct Edge**, ex-**RBC Capital Markets**, ex-**FINRA**.
   J.D. **Seton Hall Law** (not Stillman). *Blocked: class year.* **The best Tier 5 market-structure seat in either
   file**, and the brief names Tier 5 as under-asked and more likely to say yes.
3. **John Klimowich** — SEVP and Chief Risk Officer, **Columbia Financial / Columbia Bank**; M.B.A. Seton Hall; age
   62 printed. *Blocked: class year* — and it **cannot** be derived from the age, because the tie is the M.B.A., so
   the arithmetic that closed Della Volpe and Muscara does not apply. Commercial-bank risk = the Olaya band.
4. **Paul J. Griswold** — M.B.A. Finance, Stillman; PE and board-advisory practice; ex-CEO Havells-Sylvania and SLI
   Holdings. *Blocked: class year AND current seat*; 2010 source, ~74 now. **Logged as not worth another run.**

**Rejected at the gate on purpose** (real Seton Hall degrees, no markets seat): Ronald Maricondo, John Hughes,
Michael Rhodes, Beth Figurelli.

## Two more common-surname merges refused — 3rd and 4th recorded instances

1. **"Fred Herrmann, Director of Account Management, Earnest Research" is not Frederick Herrmann, CFA, CPA.**
   Different first-name form, function and industry tier.
2. **FINRA's unique-name "SHANNON MARY FITZGERALD, CRD 2952840, CAPIS, Dallas TX" is not confirmed to be Regulatory
   Ridge's Shannon Fitzgerald.** Unique-name matched the Cheryl Glory shape and was tempting for exactly that
   reason — but it is **not firm-matched**, and *a name match plus a plausible story is not a merge.*

## Corrections

- **Matthew Salzillo — degree subject now printed, and this file had it wrong by omission.** Three 2024–2026
  filings: *"**Bachelor of Science in Marketing** from the Stillman School of Business."* Older filings said only
  "a B.A." **B.S., not B.A.; Marketing, not Finance.** Seat upgraded off the 2026-02-27 filing. **Still not
  promoted** — the class year remains the blocked field.
- **Alan Kirshenbaum — exclusion confirmed in Seton Hall's own words.** *"Kirshenbaum holds a B.S. from Rutgers …
  M.B.A. from NYU Stern. … **His son, Matthew, is an undergraduate at Seton Hall**."* **He is a parent, not an
  alumnus** — the donor/Regent trap in its cleanest documented form.
- **Joseph Riggi — BrokerCheck close attempted and failed.** No exact record; he holds no FINRA registration. **The
  regulator is not a door for that row. Do not re-run it.**
- D'Alessandro, Christie and Cullen re-confirmed current; all three keep *"route via Advancement, never cold."*

## Drafts — BL and BM, both non-judge, both 30-minute Zoom

All four character counts produced by an actual `len()` call. **BL first came in at exactly 301 and was trimmed** —
the second time in four runs a note landed within one character of the ceiling.

| ID | Who | Seat | Channel | Chars | Send | Follow-up | Quiet |
|---|---|---|---|---|---|---|---|
| **BL** | **Prachi Makkar '17** | VP, **TPG Capital** | LinkedIn note | **291 / 300** | Wed 2026-10-08 | BL2 Wed 10-29 | Wed 11-19 |
| BL2 | — | — | LinkedIn | 241 / 300 | — | — | — |
| **BM** | **Stephen A. Lovelette, M.B.A. '85** | President, **JMB Financial Advisors** | LinkedIn note | **280 / 300** | Wed 2026-10-22 | BM2 Wed 11-12 | Wed 12-03 |
| BM2 | — | — | LinkedIn | 255 / 300 | — | — | — |

**BL routes the ask through a programme Makkar already joined** — she is a documented, opted-in volunteer on Seton
Hall's Stillman Executive Mentorship roster. That is the Pathfinder logic from Draft BK applied a second time:
*don't invent a new obligation, use the one she already accepted.* The why-them is structural — *"how a PE VP
underwrites vs how we value"* — not flattery.

**BM exists because the file told itself to write it and didn't.** Lovelette's next-touch cell has read
`fall first touch` since it was written, and it is now fall. **Read the next-touch column as a calendar.**

**Neither draft asserts a class year.** Makkar's '17 is name-matched (one notch below firm-matched); Lovelette's is
**actively contradicted by Seton Hall's own two pages** — news release says M.B.A. '85, his profile headline says
'95. Neither states an AUM figure ($155k vs $630k, unresolved for a fifth run), a terminal count (12 vs 14), or an
analyst headcount (retired 08-19). All use the **Regents-governance line**.

**Everyone else was disqualified by a standing ruling this run declined to overturn:** Zanzalari '10 is
`lane: recruiting-2027` and belongs to **extro**, not pirate; McKenna, Torcivia, Tangarife, Roselle and Barakat are
the **Barakat band** (retail / private-client); D'Alessandro, Christie and Cullen are *never cold*; O'Brien '82
would require a sixth internal email, which the **AU amendment forbids**; Nicoletti '67 and Della Volpe are logged
low-fit and retired from the desk.

## Surfaces

**Closed (7):** EDGAR `"Stillman School of Business"` · EDGAR firm-name-ANDed queries, 35 firms · Wikipedia SHU
alumni list (re-read, unchanged — same five names) · STANY 2023 conference speaker bios (all 50, zero SHU) ·
`shu.edu/business/notable-alumni.html` (404) · `advancement.shu.edu/connect/famous-people-of-seton-hall.html` (404)
· the **Board of Regents vein** (both announcement pages read end to end — fully mined).

**Opened (1):** **`stany.org/board`** — the STANY Officers, Directors and Consultants roster is a live vein and is
**not** the conference-speaker archive. It printed a Seton Hall tie on the first read. Work the STA national board
and prior STANY years next.

**Still blocked, third consecutive run — but the cause is now isolated.** The Spring 2020 and Fall 2023 *Seton Hall
Magazine* PDFs. `blogs.shu.edu` **is up** (`files/2011/02/winter2001.pdf` fetched clean at 2.8 MB); the Internet
Archive is **still 503**; CDX is the only tool this lane has used to learn the real filenames, and guessed
filenames 404. **Next run: read the magazine's own WordPress archive index for the filenames instead of CDX.**
Fall 2023 is on issuu, but its text layer is in binary `.bin` files — not worth an agent run.

`blogs.shu.edu/stillmanexchange/tag/alumni/` untouched per the standing instruction — 403 Cloudflare, a
one-minute logged-out browser job for Kenneth.

## The binding constraint, unchanged for five weeks

**49 written drafts against `44 drafted / 33 sourced / 0 sent`.** Every event is short of speakers for one reason:
no invitation has ever left Kenneth's outbox.

One thing did improve. **The unsent queue is now a schedule rather than a pile** — six drafts, six consecutive
Wednesdays, one send per week, each with a written follow-up and quiet date: BH 09-17 · BI 09-24 · BJ 10-01 ·
**BL 10-08** · BK 10-15 · **BM 10-22**.

And a structural note worth keeping: **there is no re-engage draft in this batch because there is nothing to
re-engage.** A `quiet` status requires a send. Every follow-up trigger written in this CRM across four months is
conditional on an event that has never occurred.

## Files written

- `areas/network/alumni/pipeline.md` — 2026-09-14 block + Drafts BL, BL2, BM, BM2
- `areas/network/alumni/unverified.md` — 4 rows, 2 merge refusals, 4 gate rejections, 4 corrections
- `areas/network/alumni/events.md` — 2026-09-14 binding-constraint block + the six-week send schedule
- `areas/network/pirate/state.md` — run-log lines

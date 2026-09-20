---
agent: pirate
date: 2026-09-19
slug: the-send-queue-was-a-thursday-queue
area: areas/network/alumni
tags: [alumni, hall-street-fund, seton-hall, sourcing, crm, outreach]
---

# The send queue was a Thursday queue calling itself Wednesday

**Run type:** daily Seton Hall alumni pass — source + draft.
**Counts:** net-new verified **0** · net-new unverified **5** · drafts **4** (BR, BR2, BS, BS2) · rows corrected **4**.
**Stop rule:** held a **seventh** consecutive run. `grep -c 'status:[ ]se[n]t' pipeline.md` → **0** (exit 1); column-form
`awk` tally → **0 sent**. Judge lane CLOSED. Nov 4 panel lane SUSPENDED. Bethany Hall 118 still not booked.
**Nothing was sent. No LinkedIn action of any kind was taken.**

---

## The headline: the ten-week send queue is built on the wrong day of the week

The queue has advertised itself for four runs as *"one send per Wednesday, no two first touches in the same week."*
**Checked against a real calendar for the first time: it is a Thursday queue.**

`2026-09-16` is a Wednesday. `2026-09-17` is a **Thursday**. The queue stepped from the correct Wed 09-16 forward by
**one day instead of seven**, then added 7 days repeatedly — so **every send date from BH through BQ is a Thursday
wearing a "Wed" label.** The older drafts are clean: BG and X carry Wed 09-16, BE carries Wed 09-23, and both of
those genuinely are Wednesdays. **The drift starts at BH and is inherited by everything behind it.**

**Fixed as a LABEL correction, not a re-dating** — re-dating is barred by the 2026-09-03 stop rule, and that rule was
not softened. No date moved; the day-names now match the dates already written.

**Same check caught a second defect: `BO2` is scheduled for 2026-11-26 — Thanksgiving Day.** Flagged for Kenneth
rather than silently moved.

**Generalised rule now in `events.md`:** *a date and a day-name are two different claims, and this file had been
checking neither.* Every new send date is calendar-verified before it is written. Both new drafts were.

## Two more desyncs, and the 09-18 correction pass missed both

09-18 fixed four rows and wrote the standing rule *"when a draft is written, the row moves in the same pass."*
**Two rows still disagreed with the queue — and with this file's own arithmetic:**

- **Prachi Makkar** — `sourced`, cell reading *"NOT drafted this run, deliberately"*, while **Draft BL** has existed
  since 09-14 and sat in the send queue since 09-16.
- **Sarah Hart** — `sourced`, cell reading *"NOT drafted this run"* **in the same sentence that points at Draft BG**,
  which is written.

**Line 239 of `pipeline.md` already listed both under `Already drafted (11)`.** The file's prose contradicted its own
status column, **and the prose was right both times.** New lesson: *when prose and table disagree, re-derive from the
drafts, not from either.* Both corrected in place; counts moved `52/25/0` → `54/23/0`.

## The cold bench is confirmed empty — independently, not inherited

All 25 `sourced` rows re-read rather than trusted. Advancement-only (4) · not-a-speaker-ask (3) · wealth/retail
Barakat band (5) · `lane: recruiting-2027`, extro's (7) · blocked on a field (1, Rocha) · deferred by dated
instruction (2) · spring judge name (1) · already drafted but mis-statused (2, above). **25 with nothing left over.**

## So the run drafted what the pipeline actually needed: stranded-lane conversions

**A structural gap nobody had named: thirteen rows carry status `drafted` while their ONLY written ask belongs to a
closed or suspended lane.** They are not drafted in any useful sense — **they are unaskable, and the status column
hides it.** Eleven sit in the closed judge lane; Belfatto and Grier are HELD in the suspended panel lane.

**The file solved this once, for one person, and never generalised it:** on 09-16 Cannone was deliberately given a
30-minute Zoom (BO) instead of a judge ask *because the judge lane was closed.* **BR and BS apply that precedent to
the two best markets seats stranded behind it.**

| Draft | Who | Why them | Channel | Send | Follow-up |
|---|---|---|---|---|---|
| **BR** | **Eric Guevara**, PM & Head of Leveraged Loan Trading, **Seix Investment Advisors**, Park Ridge NJ | **Tier 1** — the only buy-side trading-desk head in the CRM, 35 min from campus. Joined Seix as a **trade flow administrator in 2000** and worked up to running loan trading. Only written ask was BE, a judge ask, unsendable | LinkedIn **281/300** | **Wed 2026-12-02** | BR2 Wed 2027-01-13 → quiet Wed 2027-02-03 |
| **BS** | **Aidan Kelly '24**, Analyst, **Goldman Sachs Asset Management XIG** | Already said yes to Seton Hall students once, **unpaid** (Buccino in-person alumni panel). XIG **underwrites outside managers**; the note asks the inverse question — what makes him pass. Only written ask was Draft X, whose send date lapsed | LinkedIn **277/300** | **Wed 2026-12-09** | BS2 Wed 2027-01-20 → quiet Wed 2027-02-10 |

**Neither is a judge ask. Neither is an event invitation. Neither revives a closed lane** — both move a person *off*
a dead lane onto the only live one. **BE and X stay written, unsent, not re-dated. Send BR or BE, never both.**
All four character counts from a real `len()` call. Both dates are **true Wednesdays** and both skip Thanksgiving week.

**No AUM figure (8th run), no terminal count, no analyst headcount** — both say "two of us," a promise the fund can
keep. BR asserts **no class year** (Guevara's is derived from a birth year). BS says '24, which Seton Hall prints.

## Sourcing: a new lane found, six surfaces closed, zero verified

**Net-new verified: ZERO — fourth consecutive. Reported as the result, not padded.**

### The new lane — Seton Hall's CFA Institute Research Challenge teams

The most fund-adjacent activity a Stillman student can do: students *"assume the role of research analysts … value a
stock, write a research report, and present their recommendations."* **Seton Hall publishes the rosters by full name,
and the CRM already contains two alumni off the 2024 roster (Walier, Istambouli)** — a proven-productive population
never worked as a family. **The 2020 cohort were Americas Regional Champions**, one of five universities worldwide in
the Global Finals out of 1,150+. **Three logged to `unverified.md`: Kolesaire (team captain, M.B.A. Finance),
Pomponio (M.B.A. Finance & IT Mgmt), Opitz (the only undergraduate). All three blocked on CURRENT FIRM and CURRENT
TITLE** — Seton Hall gives the degree and cohort, nothing public gives the seat.

**A search engine summarised Kolesaire's LinkedIn as "investment consulting." That was refused, not used** — the
2026-09-18 Baumgartner ruling is exact: the engine asserting a fact is not a source.

**Also logged unverified:** **Richard Gill '92** (Stillman 1992 printed; treasury/risk advisory; blocked on current
firm — an independent consultant has no employer of record) and **Darlene Flagg '90/M.A. '98** (National Life Group
VP & CMO — **gate cleanly met on all five fields, excluded on SEAT**: insurance/annuity *marketing* is below even the
wealth band. Aguilera handling, logged so she is never re-derived as a find).

**Exclusions:** the **2026 CFA team are current students** (Balatbat, Merlis, Moravsky, Nishbert, Todorovic) —
Kenneth's classmates, extro's or nobody's, not an institutional cold touch. **Christakis Droussiotis is FACULTY, not
an alumnus — ninth instance of the affiliate trap, second faculty one**; Rothbort handling, folded into Draft AU, no
sixth internal email opened. **Catherine Tantillo (Lord Abbett)** is a campus speaker with **no published Seton Hall
tie** — not a row in either file.

### The SEC-hosted ADV route is dead, and this time by control experiment

2026-08-19 recorded `reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf` as "Part 1 only." **Re-tested
properly, with two positive controls — firms this CRM KNOWS carry a Seton Hall Part 2B bio on their own sites.**
Simon Quick (CRD 132330, 228,850 chars) → **"Seton Hall" 0**, yet its self-hosted 2B is the source of **Belfatto**.
Seix (CRD 146029, 458,167 chars) → **"Seton Hall" 0**, yet its self-hosted 2B is the source of **Guevara**.
**A route that misses two known positives is dead, not thin.** Part 2B stays firm-published-only and stays a per-firm
confirmation tool, never a discovery vein.

**Palisade Capital Management is now closed at firm level** (CRD 104581, 165,585 chars, "Seton Hall" 0, no 2B) — the
09-18 run correctly logged its closure as "a 2A-only URL, NOT a closed firm," and that open invitation is now answered.

### Surfaces closed (6)

1. **SEC-hosted ADV** — by control experiment, above.
2. **Palisade Capital Management** — firm level.
3. **`advancement.shu.edu` sitemap re-enumeration** — the standing "re-enumerate every few runs" instruction is
   **discharged and should be downgraded to every few months.** 3,157 URLs. `honoree-profile-*` fully enumerated at
   **seven, all already banked** (the 08-19 prediction it had grown to nine was wrong — it did not grow).
   `law/bov-profile-*` three, all banked, no markets.
4. **`connect/young-alumni-club-executive-board.html`** — new surface, 22 alumni, **every one with a printed class
   year**, structurally the best-formed surface since the Law Alumni Council. **Markets yield: ZERO.**
   Gate-complete and seat-poor is the signature of the whole Advancement estate.
5. **`alumni-gala-honorees-2023`** (3 honorees, law/judiciary) and **`support/financial-advisors`** (names no
   individuals — an estate-planning info page).
6. **Stillman alumni-profile family `business/alumni-*`** — re-enumerated, **closed at ten, ALL already banked.**
   **The grep rule saved seven fetches in one command.**

### Surfaces opened — one is a durable instrument

- **`events.shu.edu/live/json/events` accepts a DATE RANGE:**
  `…/live/json/events/start_date/YYYY-MM-DD/end_date/YYYY-MM-DD`. The bare path returns only 1,000 forward-looking
  events; **the date-range form returns the past.** Pulled 2016→2026: **13,020 unique events, 2018-11-14 → 2026-09-27.**
  **OPENED AND CLOSED FOR SOURCING IN ONE RUN:** swept against 70 markets firms/titles → **35 matches, ZERO with a
  class-year marker.** Most matches are the **Prudential Center**, an arena. **Seton Hall's event descriptions are
  promotional blurbs with no speaker bios** — even the O'Brien Capital Markets Colloquium entries name no speaker.
  **Keep it for EVENT INTELLIGENCE, not names.**
- **Full-text corpus of the four alumni-bearing news families** (624 pages, 5.21 M chars). **This mattered because
  the 08-19 sweep enumerated `business/news` at 310 slugs but fetched only ~10, chosen by slug keyword — and slugs
  do not carry firm names.** Full sweep: **189 distinct `Name 'YY` pairs, 97 absent from both CRM files, and NOT ONE
  holds a markets seat.** The "Seton Hall publication estate is near-enumerated for markets names" conclusion is now
  **measured, not impressionistic.**
- **A 40,543-URL snapshot of `www.shu.edu/sitemap.xml`** saved to `runtime/pirate/shu-urls.txt`. **The sitemap has no
  `lastmod`**, so diffing snapshots is the only growth detector — and this is the first ever saved. The site grew
  **40,184 → 40,543 in a month (~350 pages)**. **Future runs: diff first, sweep only the delta.**

## Rules re-confirmed

- **Grep rule, fifth consecutive run.** The first search of the run surfaced *"Joseph Belfatto graduated from Seton
  Hall University in 1976"* from a 2B and looked like a find. **`grep -c Belfatto pipeline.md` → 32.** Banked since
  August, Draft AK written. **Grep before you fetch.**
- **Phrase-first ADV searching fails again — seventh form of the university-SEO trap.** Two more constructions burned,
  both returning Seton Hall's course catalogues and the one 2B already banked. **Firm-first works. Stop re-testing
  phrase-first.**
- **Nicholson ruling held** — no class year derived from any regulator record.

## AUM: corroboration, not resolution

A Stillman article quotes a visiting exchange student saying the SMIF manages *"a real $630,000 portfolio"* — **a
third Seton Hall source attaching $630k to the SMIF**, strengthening the reading that the **$155,000** on the fund's
own blog is Hall Street Fund's own sleeve. **It does not settle which pool Kenneth's analysts run, so the figure
still appears in no draft.** Eighth run unresolved. **One question to Kenneth closes it.**

## Long-horizon observation (not a draft, not an ask)

None. No Auctus or Alt. Ego fit was observed in this run's population, and none was looked for.

## What Kenneth actually has to do

1. **Send one thing.** Twelve staged invitations, zero sent, eight weeks. The queue is not the constraint; the send
   verb is. **BH and BG have already lapsed unsent and were not re-dated.**
2. **Book Bethany Hall 118** — the single condition that revives the Nov 4 panel lane and the judge lane.
3. **Say which pool is $155k and which is $630k.** One sentence unblocks eight runs of hedged copy.
4. **Decide on BO2, which currently fires on Thanksgiving Day.**

---
type: agent-brief
agent: hunter
date: 2026-09-17
area: career
mode: scan
tags: [career, hunter, opportunity-board, deadlines, verification, santander, robinhood]
---

# Hunter — 2026-09-17: the sweep's only net-new row was a role this board had already killed

**0 sourced that cleared the gate · 0 packets written (correctly) · 5 live in queue · nearest
deadline TONIGHT · 1 kill reaffirmed · 1 net-new watch file · 7 dates re-verified.**

---

## The one thing that matters tonight

**Dorm Room Fund — Investment Partner (NY & Midwest) closes 2026-09-17, 11:59PM ET.** Verified at
**17:49 EDT — roughly six hours.** ~25 minutes of work, score 89, the highest-scoring dated item on
the board and **the only one no eligibility argument can touch** (it is class-agnostic).

Re-verified as the first action of the pass: `join.dormroomfund.com` HTTP 200, **35,414 bytes**,
date stated **three times, all three agreeing**. The Airtable form checked **as a separate action**
(`les-00001` — a wrong deadline fails loud, a wrong apply link fails silent): **HTTP 200, 108,104
bytes, no redirect**, title still `2026-2027 DRF Investment Partner Application`.

**Reviewed on a rolling basis, in the fund's own words — so earlier tonight beats later tonight.**
Item 1 for four consecutive passes. The only blocker is the investment pick, which is the same
question that cost him Pear VC on 2026-08-09.

---

## Finding 1 — the sweep's net-new was a false positive, and the defect was predicted yesterday

`sweep.py` scanned 25 boards and 5,823 postings and returned exactly one net-new posting: **Robinhood
— "Security Risk Management Intern (Summer 2027)", Menlo Park CA, Greenhouse `8207970`.**

**`roles/robinhood-summer-2027-internships.md` has existed since 2026-09-14 at `status: killed`,
killed deliberately *as a cohort* so no pass would re-source its requisitions one at a time.**

Caught by the **two-second path-exists test** adopted yesterday after the Z Fellows overwrite —
before any tokens went into re-scoring. The requisition was still read first-party rather than
dismissed on the file's say-so (HTTP 200, 12,545 bytes, `updated_at` 2026-09-17T11:29 — genuinely
posted today), verbatim:

> *"…with a **graduation date of Winter 2027 or Spring 2028**"*

Kenneth graduates **May 2029**. Identical gate to the other eleven. Three further disqualifiers make
it a `killed` rather than a class-year `watch`: degree gate is CS / Cybersecurity / BIS, seat is
**Menlo Park**, function is infosec governance. **Eligibility 0/35 → score 11.** The cohort kill now
covers **twelve** requisitions.

> **The defect is in the sweep, not in Robinhood. `sweep.py` does not read `status: killed` out of
> `roles/`, so a killed cohort re-surfaces as net-new whenever the employer posts into it.** That is
> defect 7 on yesterday's next-pass list, **observed in production one day later**, and it consumed
> the entire net-new budget for the day.

---

## Finding 2 — seven dates re-verified before anything was sourced. Two became certain.

| Employer | Field | 09-15 | 09-16 | **09-17** | Verdict |
|---|---|---|---|---|---|
| Prudential | `endDate` | 09-25 | 09-25 | **09-25** | **held 3 days — the pull-in was a real edit** |
| Prudential | countdown | "9 days" | "8 days" | **"7 days"** | **third convergent reading → 09-24** |
| Churchill | `endDate` | 09-23 | 09-23 | **09-23** | held |
| Churchill | countdown | "7 days" | "6 days" | **"5 days"** | **third convergent reading → 09-22** |
| NY Fed PSA | `endDate` | `null` | `null` | **`null`** | no structured date exists — prose only |
| NY Fed Corp Grp | countdown | — | — | **"11 days" → 09-28** | **first structured corroboration** |
| JPMC edYOU | any date | none | none | **none** | estimate still uncorroborated |

### The transferable method: on a cohort programme, read the cohort

The NY Fed **Executive Office / PSA** requisition publishes **no structured deadline of any kind** —
its only date anywhere is the prose sentence *"The application deadline is September 28th, 2026
(11:59 PM EST)."* A lone prose sentence is exactly the kind of date that quietly turns out wrong.

**The sibling requisition is the corroboration.** Corporate Group publishes the identical sentence
*plus* a countdown reading **"11 days left"**, which from today resolves to **exactly 2026-09-28**.
Three independent statements, two artifact classes, two requisitions, one date.

**And Prudential told us in writing that its published date is a ceiling:** *"We review applications
on a rolling basis and reserve the right to close earlier based on volume or role availability."*
Work to **09-24**.

---

## Finding 3 — one net-new file, and two of the premises behind it were wrong

**`roles/santander-cib-summer-analyst-2028.md`** — "Corporate & Investment Banking Summer Analyst
Program", `s-and-t`, **64**, `watch`, `revisit: 2026-12-01`. This is his **Summer 2028 flagship**
cycle. Gate cleared first-party from Santander's Future Talents hub (HTTP 200, 211,986 bytes):
`Application date: January 2027 - March 2027`. `opens`/`closes` left **empty** — the source
publishes months, not days.

**Correction 1 — the S&T desk list is on no live Santander page.** The file was queued on the
understanding that the programme spans IB · Corporate Banking · Markets S&T · GTB. **Neither the hub
card nor the detail page names a single desk.** The detail page's entire body is four sentences and
says *"their respective groups."* The `s-and-t` lane rests on a prior-cycle `Req1531782` ("2027
Markets S&T Summer Analyst") recorded internally — **which now 404s.** It is labelled in the file as
a bet, and it may never appear as a sentence in a packet.

**Correction 2 — the board was not missing a Santander file, it was missing *this* one.**
`santander-cib-sophomore-summer-analyst.md` has existed since 2026-08-31 (**path-exists test again**).
It tracks a different programme, clock and summer: **September – October 2026 for Summer 2027.**
**That window is open right now and there is still no requisition** — today's poll,
`{"searchText":"Sophomore"}` → **total 0.** The prior cycle opened **September 29 — twelve days
away.** That is the more urgent Santander fact.

> **A rule for this employer, now earned twice:** both Santander programme **detail** pages serve
> last cycle's dead window while the **hub** serves the live one. On santander.com the hub is the
> live store and the detail page is an archive.

`crm_link` filled on both → `chris-bracco.md` (MD, Head of Institutional FX Sales, **took Kenneth's
call 2026-01-06**), with `ryan-mcneilly.md` and `david-bradley.md`.

---

## Finding 4 — a `revisit` due today exposed a trigger design fault

**`garda-mortgages-trading-analyst-intern-s2027.md`** (78, watch). All three Garda NY trading-analyst
intern seats confirmed live first-party. Its 09-03 condition — *"if neither Rates nor Credit has
moved by then, this is the next Garda application"* — read literally, promotes today.

**It does not promote.** *"Rates and Credit have not moved"* was standing in for *"Rates and Credit
were applied to and did not land."* **They were never applied to at all.** A date-based trigger
cannot distinguish "the first two failed" from "the first two were never sent", and those call for
opposite moves. Promoting a third application to one fund while the first two sit unsent puts three
submissions from one candidate into one Greenhouse account — the exact failure the file was created
to prevent.

Replaced with an **outcome trigger** keyed to the predecessors' `applied:` field.

> **Generalisable: a `revisit:` encoding a sequencing decision must key off the predecessor's
> `applied:`, not a calendar date. On a board with zero submissions, every date-proxy reads green.**

---

## Finding 5 - four of the five queue items carried a dead countdown inside the packet

`apply-queue.md` has opened with *"every number below appears exactly once in this file"* for weeks.
**It was false.** The table stated the live number; each packet body restated its own, **frozen on
the day it was drafted and never recomputed.** True simultaneously this morning: **Dorm Room Fund
"17 DAYS"** (closes tonight), Churchill "17 DAYS" (6), Prudential "10 DAYS" (8), NY Fed "22 DAYS"
(11).

> **A stale number a few lines below a fresh one is worse than no number - it reads as
> corroboration.** The worst was on the item closing in six hours, telling him he had two and a half
> weeks.

All four removed. **A packet header now states the close DATE, which does not decay, and never a
duration, which does.** The four time-to-submit estimates that also disagreed between table and
packet are reconciled to the larger, better-evidenced figure.

> **Third instance of one defect class in three passes:** `packet: drafted` vs the `## Packet` body
> (09-16), `profile.yml` vs `roles/` (09-15), and now the queue table vs the packet it introduces.
> **Two stores of the same state, nothing reconciling them.** `--check` should fail when a packet
> body contains a duration - a one-line regex that would have caught all four.

---

## Why zero packets were written, and why that is right

The sweep listed **3 live roles owing a packet. None can be packeted, and none is a drafting
failure:**

- **Stryker** (65, open) — **below the 70 bar.** 40–69 is `watch`-band: tracked, no packet, by rule.
- **Truist Securities** (28, unverified) — **no first-party source has ever existed** and the req is
  absent from Truist's own Workday index. A packet needs a posting to build against.
- **Nomura** (0, unverified) — third ALTCHA bot wall in 16 days; converted to a 60-second ask for
  Kenneth. No future pass should spend a fetch on it.

**Every `open` role clearing 70 already has a finished packet.** There was no role that both
qualified and lacked one.

**Sourcing was also stopped deliberately.** The sophomore early-insight peer set is close to
saturated (23 employers already tracked). Three own-portal probes: **Wells Fargo** `Sophomore` →
total 0 (verified absent); **Bank of America** — programme detail renders client-side, **fails the
gate on 3 of 5 fields, no file written**, flagged as the largest un-probed employer and needing a
real browser render; **Barclays / UBS** — wrong Workday site IDs, inconclusive, do not re-probe
blind.

---

## The number that has not moved in ten passes

**37 finished packets. 0 applications submitted.**

110 role files · 39 `open` · 45 `watch` · 12 `killed` · 3 `unverified` · queue **5/5**, `--check`
PASS exit 0 · `cv_route ok=42 missing=0` · overdue revisits **0** · drafts 39 / 39 pending / 0
submitted.

**Zero referral asks handed to extro this pass, deliberately.** Three Santander drafts already
cleared the `/pitch` gate today and sit unsent; a fourth against a January window would grow the
bottleneck. Yesterday's single ask (`dorothy-lee.md`, overdue since 2026-09-02) stands unactioned and
is not being re-issued — that would be nagging, which is not hunter's job.

**Tomorrow's queue, decided now so it is not rebuilt under pressure:** Churchill · Prudential ·
NY Fed · **Point72 National Case Competition (10-01)** · **Goldman Emerging Leaders (10-04)**.

> **The transcript remains the highest-leverage three minutes on this board.**
> `academic_transcript: ASK_KENNETH` since 2026-08-28; it blocks three Point72 items; one unofficial
> PirateNet PDF clears all three permanently.

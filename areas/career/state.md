---
area: career
owner: hunter
last_pass: 2026-09-08
last_verified: 2026-09-08
next_pass: 2026-09-09
board_status: live
roles_total: 96
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-08
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# ✅ THE 09-07 DEFECT IS FIXED MECHANICALLY, AND FIXING IT IMMEDIATELY FOUND A SECOND ONE

Yesterday: three roles scoring 84–86, deadlines inside 21 days, sourced and verified and packeted —
**and left off the action page**, because the queue was hand-assembled from what the pass remembered
writing and finished before the sourcing did.

**`bin/career/queue_query.py` now exists.** Class C, no model, no keys. It runs the query —
`status: open` AND a dated `closes:` AND `score >= 70`, sorted by `closes` ascending — over all role
files, and `--check` exits 1 when `apply-queue.md` disagrees with the board. **It ran after all
sourcing today, and the queue was built from its output.**

| Mode | What it does |
|---|---|
| *(default)* | The queue candidates, in close-date order, flagging ≤14 days and anything over the 5-cap |
| `--all` | Every role with the **reason it was excluded** — this is what caught Goldman |
| `--check` | **FAIL** if the queue's `queue-manifest` block disagrees with the query |

> ### ⚠ Its first version was wrong, and that matters more than the fix.
> The checker matched role **slugs** against the queue text and reported **four FAILs against a
> queue that was correct** — the queue names items in prose, so no slug appears in it. **A check
> that guesses is worse than no check**, and had that FAIL been believed it would have caused a
> rebuild of a page that was already right. The queue now declares a machine-readable manifest and
> the checker reads that. **A verification tool needs verifying before its verdict is trusted.**

## 🔄 And the query has a blind spot it cannot fix: rolling roles

**The query requires a dated `closes:`. Seven open roles scoring ≥70 have none** — including the
single most convertible item found this pass (PGIM Sophomore Externship, 87). **A rolling role can
never enter the apply queue no matter how good it is.**

That is the 09-07 failure in a different costume: work already paid for that the action file cannot
see. **The script now prints a ROLLING QUALIFIERS block on every run**, and the queue lists them.
Five of the seven have completed packets and none of them has ever been on the action page.

---

# ⛔ THE BIGGEST FINDING TODAY: A `revisit:` DATE NOBODY READS IS NOT A MONITOR

**Goldman Sachs · 2026 Emerging Leaders Series · score 87 · closes 2026-10-04.**

Sourced **2026-08-05** with `closes: ""`, `apply_url: ""`, `status: watch`, and a header calling it
*"the most important calendar entry on the board."* Its `revisit:` was **2026-09-01**.

**Seven passes ran between 09-01 and today. None of them opened it.** It has been open the whole
time, with the cleanest eligibility string on the board — *"Undergraduate and master's students
graduating between December 2028 - June 2029"*, and he is expected **May 2029** — and a track list
whose **first entry is "FICC and Equities (Sales and Trading)."**

> **This is the failure that created this agent, reproduced inside it.** The internship monitor at
> `areas/network/internship-monitor.md` went three weeks stale because it had no trigger of its own.
> **A `revisit:` field that nothing reads is exactly that, at the level of a single file.** It is
> worse than 09-07's defect: that lost a role for one day, this lost one for a week.
>
> **The fix is already built and is the same one:** `queue_query.py --all` prints the exclusion
> reason for **every** role, which is how this surfaced. **It should also assert on overdue
> `revisit:` dates, and that is the next change to this lane.**

## ✅ And the four-pass Goldman blocker was never the programme — it was the hostname

This board recorded **four consecutive HTTP 403s** on `goldmansachs.com` and had escalated Goldman
to *"a Kenneth-browser check rather than a per-pass agent retry."* **That escalation was
unnecessary.** `goldmansachs.com` is the marketing domain and blocks bots;
**`recruiting360.avature.net` — Goldman's actual ATS — returns 200 and renders in full.**

> **New standing method, and it should run before anything is escalated to manual:** when an
> employer's careers *marketing* page blocks, go to its **ATS** — Avature, Workday, Greenhouse,
> tal.net, Taleo. Different hostname, usually different bot protection, and it is where the
> requisition actually lives. **Workday specifically is retrievable through its public
> `/wday/cxs/` JSON endpoint even when the rendered page is an empty JS shell** — that is how all
> four PGIM/Prudential requisitions were verified today after WebFetch returned nothing.
>
> **les-00003 says a 403 is not evidence a thing is dead. It does not say stop looking for another
> door.** Four passes of correctly holding `watch` cost a week that one alternate hostname saved.

---

# 🎯 PRIORITY 1 — EVERCORE, THE STATED OPEN DATE WAS TODAY, AND IT HAS NOT POSTED

**Checked first, before any new sourcing.** Retrieved Evercore's full external job board (HTTP 200)
and enumerated **all 11 live vacancies**. **The 2028 Summer Analyst application is not among them.**

The only three "2028 Summer Analyst" items are **school-restricted on-site intro registrations** —
**UT Austin (10 Sep), UVA (24 Sep), Notre Dame (5 Nov)**. **None is Seton Hall; none is actionable.**
Their existence does corroborate that Evercore is running the Summer 2028 sophomore cycle now.

**`status: watch`, `revisit: 2026-09-09`.** A requisition stated to open "on September 8, 2026" can
still post later in the business day. **No packet written for the third consecutive pass, and for
the same reason: a packet against a requisition that does not exist is a packet against a guess.**
68 days remain to the stated 2026-11-15 close.

> **One caution worth carrying: Evercore states three different Summer 2028 open dates on three of
> its own pages** — *"will open on September 8, 2026"* (UVA), *"will open in Fall 2026"* (UT Austin),
> *"will open in Winter 2026"* (Notre Dame). **First-party does not mean internally consistent.**

---

# 🔴 PRIORITY 2 — THREE OF THE FOUR NAMED PREMISES WERE WRONG, AND THE CORRECTIONS ARE THE VALUE

## Evercore ISI — "Summer 2027 applications opened today". They closed seven months ago.

Retrieved the actual ISI requisition first-party. **Verbatim: *"graduation date between December
2027 and June 2028"*, deadline **February 1, 2026**, status closed.** Two independent
disqualifiers — the window does not contain May 2029, and the application shut before this board
existed. **No ISI, Equities, Sales & Trading or Research posting is live at Evercore in any cycle.**

**But the lane is the best S&T fit on the board.** `roles/evercore-isi-equities-sales-trading-2028.md`
— **score 87**, the highest S&T-lane score ever carried here, career vector **20/20**. His cycle is
the **2028** programme; estimated to open between now and January 2027. `revisit: 2026-11-03`.

## PGIM / Prudential — "2027 applications are already out". Correct, and better than expected.

**Two Sophomore Externships whose graduation window TERMINATES on his month.**

| Role | Score | Closes | Note |
|---|---|---|---|
| **PGIM · 2027 Public and Private Credit, Sophomore Externship** | **87** | **rolling** | *"graduating between December 2028 and May 2029"* · Newark HQ · Jan 5–7 2027 · **"Complete first-round interviews for the 2028 Summer Internship Program"** · travel and lodging paid |
| PGIM Real Estate · 2027 Sophomore Externship | 83 | rolling | Same cohort, same three days, same building |
| Prudential · Finance Internship Program (FIP) | 78 | **2026-09-28** | **Paid 10-week Summer 2027 seat**, window *"December 2027 and May 2029"* — contains him |

**It ties Goldman at 87 and the tiebreak is stated in the file: Goldman is the one that can be
lost**, because PGIM has no deadline and Goldman closes 2026-10-04.

> **⛔ The binding constraint is not eligibility — it is a three-application cap.** *"Apply to up to
> three roles that best match your interests and skills."* **He is eligible for five Prudential/PGIM
> doors and holds three keys.** The allocation is chosen explicitly in the credit externship file
> rather than left to whichever tab he opens first. **Prudential's FIP packet is deliberately
> withheld pending that call** — writing it would silently argue for spending a key on the least
> on-compass of the five.

## Federal Reserve — swept, and the headline is a NEGATIVE worth more than most positives

> ### ⛔ THERE IS NO SOPHOMORE MARKETS GROUP INTERNSHIP ANYWHERE IN THE FEDERAL RESERVE SYSTEM.
>
> The Fed's shared Workday tenant was searched on `Markets Group`, `trading`, `desk` and
> `sophomore`. The Open Market Trading Desk internships exist in three flavours and **all three are
> closed to him** — the NY req (R-0000033032, closes 2026-10-05) reads ***"Winter 2027 – Spring
> 2028"***. **He is blocked by exactly one year.**
>
> **That requisition is the best-matched posting to his stated target this board has ever found** —
> it names Capital Markets, Money Markets, Treasury Markets and FX. It is boarded at
> `roles/ny-fed-markets-group-junior-intern-2028.md` with **career vector 20/20, the first role to
> reach the ceiling**, and eligibility a hard zero. **His application is Fall 2027.**

**NY Fed Sophomore Career Exploration re-verified — nothing moved.** Deadline corroborated on three
independent first-party surfaces: the landing page (*"The deadline to apply is Monday, September
28"*), the requisition body (*"September 28th, 2026 (11:59 PM EST)"*) and Workday's structured
`endDate: 2026-09-29`. **Sept 28 2026 is in fact a Monday.** 20 days. Score 86 unchanged.

**Two new facts on it that change desk selection.** Eight of the twelve requisitions carry a
**confidential supervisory information / FOMC clause** and four do not — he clears it either way,
but *the clause marks which desks touch FOMC and supervisory material.* And **Research Group
(`R-0000033024`) names "capital markets" and asks for R/Stata/Matlab/Python** — for the compass it
beats the Executive Office PSA desk this file previously singled out on edge fit. **Hunter's read is
now Research Group first, Executive Office PSA second**, and it is a real trade: PSA is where he is
most likely to be *selected*, Research is where the seat *compounds* — it is the standard feeder
into the Markets Group Junior seat above.

**🪤 A scraper trap recorded:** the NY Fed landing page's HTML still carries a **commented-out
legacy date, `February 17th, 2023 (11:59 am EST)`**, invisible to a human and inside `<!-- -->`.
**A naive text extractor reads it as a deadline.** The `*` after the real deadline has no footnote
anywhere in the posting — an orphaned asterisk, not a hidden condition.

**Two net-new Reserve Bank items, both boarded at 69 — below the packet bar, for different reasons.**

| Role | Score | Status | Why below the bar |
|---|---|---|---|
| **SF Fed · 2027 Summer Internship** | 69 | `watch` | *"expected graduation date between **December 2027 – June 2029**"* — contains him, eligibility 35/35. Opens **2026-09-14**, closes **2026-10-15**. **Logistics 3/10 and that is the entire gap: San Francisco or LA, 40 hrs/wk for 10.5 weeks, no housing stated.** One decision from Kenneth flips it to 75 and a packet. |
| **Richmond Fed · Summer Business + Technical 2027** | 69 | `open`, rolling | **No class-year gate stated on either requisition**, and Richmond's own site names sophomores. But career vector 10/20 — no trading desk, onsite Richmond VA, $23.50/hr. **Unlike SF Fed the gap is not only geography, so this is an accurate 69, not a near-miss.** Useful only as a no-deadline fallback. |

> **⚠ AND RICHMOND'S OWN WEBSITE CONTRADICTS RICHMOND'S OWN ATS.** The requisitions went live
> 2026-08-27/28; `richmondfed.org` still says *"Applications Opening Soon!"* and *"will open in the
> Fall."* **Anyone tracking Richmond off its website is twelve days behind its hiring system.**
>
> **This is today's Goldman lesson arriving from the opposite direction.** There the marketing domain
> **blocked** and the ATS rendered; here the marketing domain **renders and is stale** while the ATS
> is current. **In both cases the ATS is the truth and the careers page is a brochure.**

**Board of Governors: Summer 2027 internships are NOT yet posted** — its Taleo instance shows **0 open
Intern and 0 open Research Assistant requisitions** out of 25 (filter proven working). Its own text:
*"The majority of our internship opportunities will be posted each **September**."* **No class-year
restriction is stated** and its RA FAQ confirms sophomores are in scope. **Two things to price
before he applies there:** the RA return-offer path is for *"eligible rising juniors"* — he is a
rising junior in Summer **2028**, not 2027 — and, verbatim, *"All Board employees, their spouses,
and their minor children cannot own or control certain prohibited assets… stock or bonds issued by
banks and their affiliates, as well as financial service sector funds."* **For someone targeting
markets and running two companies, that is a real constraint, not a footnote.**

**Rest of the system: a September-to-December rolling front, not a deadline.** Cleveland (posts
Sept–Nov), Atlanta (early fall, $18.75/hr, US citizen or green card), St. Louis (September), Dallas
(fall, **3.0 GPA minimum** — he clears), Chicago (Oct–Jan), **Boston (mid-December — its silence now
is not a miss)**. **Philadelphia is the closest to NJ/NY and publishes no timing at all**; its only
live posting is a Facilities co-op gated to *"juniors and seniors"*. Minneapolis publishes nothing;
Kansas City blocks retrieval and still references a **2025** programme.

**Class-year-blocked across the system, recorded so they are never re-sourced:** all seven other NY
Fed Junior/Graduate reqs (*"Winter 2027 – Spring 2028"*, all closing 2026-10-05) · Kansas City
Analyst + four SRM internships (*"graduation date between May 2027 - May 2028"*) · **every Research
Assistant programme system-wide** — these are two-year post-bachelor's jobs, not internships, and
**his cycle for them is autumn 2028.** Worth knowing two years early: **Boston's RA requires two
recommendation letters, one from an economics professor, plus a 3–5 page writing sample.** That is a
relationship to start building now, and it belongs to extro.

## PwC / Big Four / MBB — sweep still in flight at write-up

Dispatched first-party-only and had not returned when this pass wrote its files. **Not guessed at
here; it lands next pass.**

---

# 🟢 PRIORITY 3 — THE BROAD SWEEP, AND ITS HONEST HEADLINE

**The bulge-bracket Summer 2028 requisitions are NOT open yet.** What is open is the **pipeline
layer that gates them** — early-ID series, spotlights, externships — and it is running **September
to November 2026**. The requisitions follow, roughly December 2026 – February 2027.

**Missing October costs him the front door, not the application.**

## Net-new and eligible, verified first-party

| Employer | Item | Score | Closes |
|---|---|---|---|
| **Goldman Sachs** | 2026 Emerging Leaders Series | **87** | 2026-10-04 |
| **PGIM** | Public & Private Credit Sophomore Externship | **87** | rolling |
| **PGIM Real Estate** | Sophomore Externship | 83 | rolling |
| **BMO Capital Markets** | Global Markets Spotlight — *"Second-year undergraduate students … Summer 2028"* | 78 | **2026-09-09** |
| **Prudential Financial** | Finance Internship Program (FIP) | 78 | 2026-09-28 |

## Confirmed class-year-blocked — recorded so they are never re-sourced

**Citi** Markets S&T 2027 (grad Fall 2027/Spring 2028, and already closed) · **Bank of America**
Global Markets S&T 2027 (*"Penultimate year"*) · **UBS** Summer Internship **and** Tomorrow's Talent
(*"second-to-last year"* — the sophomore version of Tomorrow's Talent exists only in APAC/EMEA, a
genuinely useful negative) · **BlackRock** 2027 (Sept 2027–July 2028) · **IMC** Quant Trader 2027 ·
**Akuna**, **DRW**, **Old Mission**, **Nomura**, **RBC**, **BNP Paribas**, **SMBC**, **Wells Fargo**,
**Ares**, **Evercore Wealth Management** (*"Undergraduate – Junior (Class of 2028)"*).

**Structurally dead, not merely closed:** **Warburg Pincus** runs no undergraduate internship at all ·
**HPS** and **Ducera** show zero openings · **TPG** has 17 openings and no internships · **Rothschild**
US path 404s, all 50 postings EMEA · **Jane Street** FTTP is first-year-only and has passed ·
**Jump** early-ID is first-year-only, closed April 2026.

## ⚠ Where the record is thin — unswept, not empty

**403 or empty JS shell, and nothing was inferred to fill the gap:** Morgan Stanley, Blackstone,
KKR, Carlyle, Citadel Securities (including headless), Ares, Jump, BNP Paribas, Houlihan Lokey
campus, Perella Weinberg, Guggenheim, Neuberger Berman, Blue Owl, Golub, Antares, Barclays, PJT
students portal, Wolverine.

**Contradictions left unresolved rather than guessed:** Mizuho's 2027 postings reportedly say
*"current sophomore … expected graduation date of Spring 2028"*, which is internally impossible ·
Apollo's own site says roles post "in the fall" while aggregators say its Sophomore Summer Analyst
opened Jan–Feb 2026.

---

# 📋 DEUTSCHE BANK — WHAT HAPPENED TO THE 09-07 DEADLINE, AND A DEFECT IT EXPOSED

**The Early Careers Info Session registration closed 2026-09-07, 11:59pm EST. It was not registered
for. Recorded as missed rather than quietly rolled forward.**

**The cost is one month, exactly as predicted.** All three repeat instances re-verified first-party
today, each with its own deadline and its own URL:

| Session | Registration deadline (verbatim) | Status |
|---|---|---|
| 2026-09-08 | *"11:59pm EST, September 7th, 2026"* | **PASSED — missed** |
| **2026-10-08** | ***"11:59pm EST, October 7th, 2026"*** | **LIVE — `closes:` rolled here, `apply_url` repointed** |
| 2026-11-10 | *"11:59pm EST, November 9th, 2026"* | Live |
| 2026-12-10 | *"11:59pm EST, December 9th, 2026"* | Live |

## ⛔ And a separate DB defect: the tracked date did not match the tracked link

The **Virtual Insight Series** file carried `closes: 2026-09-18` while its `apply_url` pointed at the
session closing **2026-09-08 at 8PM EST**. Both fields were individually correct and together they
were misleading — 09-18 is the *last* of three deadlines, and the queue sorts on `closes`, so the
role sat ten days further down the action page than its own link allowed.

> **New rule, applied to both DB files and to BMO today: when a role file bundles several sessions,
> `closes:` takes the NEAREST live deadline, never the furthest.** Setting it to the last one makes
> the queue's ordering silently wrong while every individual field passes inspection. **This is the
> shape of les-00001 — a wrong deadline fails loud, a wrong *ordering* fails silent.**

---

# 🧪 THE REVIEWER BLOCKED THE ONE NEW PERSUASIVE PACKET, AND THE DEFECT REPEATED

The Goldman packet went to a fresh-context reviewer holding only the posting, the **verbatim
`content.py` blocks**, the draft and the ATS output. No score, no rationale. **It returned two
blocking findings and both were correct.**

1. **"I have spent two years building…"** — every campus activity starts Aug/Sep 2025. **Thirteen
   months.** In the opening line, falsifiable against the dates on the PDF attached to the same
   application.
2. **"I go to Seton Hall, which Goldman does not recruit on campus, and this series is the honest
   way in — I get judged on what I have done rather than where I enrolled."** — an unverified claim
   about **Goldman's own recruiting footprint**, welded to an invented statement of **Goldman's
   selection criteria**. Cut entirely.

> ### ⛔ SECOND CONSECUTIVE PASS WHERE THE BLOCKING DEFECT WAS A FABRICATION ABOUT THE **EMPLOYER**, NOT ABOUT KENNETH.
> 09-07 invented a JPMorganChase quotation. Today invented Goldman's recruiting footprint and
> selection posture. **The profile fact-check does not look at that side of the page.** The
> disclosure audit must run over every sentence asserting something about the firm or its process,
> not only over sentences asserting something about him. **Two in two passes is a defect in how
> hunter drafts, not bad luck.**

**Two further reviewer findings were structural and improved the packet most:** the track is *FICC
and Equities* and the draft contained **no FICC** (the Stillman Exchange rate-decision and policy
writing now carries it); and a programme named **"Emerging Leaders"** had **no leadership case in
it** (a "time you led" answer was added, with *"carrying it through the chartering process"*
preserved because the Unity chapter **is not chartered**).

**✅ Handing the reviewer the actual `content.py` blocks worked.** 09-06 and 09-07 each produced a
false positive caused by hunter passing a lossy hand-written fact list. **Zero false positives this
pass.**

## One ATS finding judged real and deliberately not fixed

`sales` and `trading` are absent from the resume text layer on an application to the **Sales and
Trading** track. **That is not noise like `goldman` and `sachs`.** It is not patched, because the
reason those words are missing is that **he has never worked on such a desk**, and writing them in
to satisfy a parser is fabrication under ROLE-SPEC. The gap is closed in prose, where it can be
closed truthfully.

---

# 📊 BOARD

**96 role files · 12 dated qualifiers · 7 rolling qualifiers · queue 5/5 · `--check` PASS**

| Status | Count |
|---|---|
| Live queue (dated, ≤5) | 5 |
| Deferred, dated, packet-ready | 7 |
| Rolling qualifiers (≥70, unrankable) | 7 |
| `watch` | the balance, incl. Evercore 2028 (88), Evercore ISI 2028 (87) |

**Applications submitted to date: 0.** That is still the only number that matters, and the board has
now produced 12 complete packets against it. **The constraint has not been packet quality for some
time.**

## Next pass — in priority order
1. **Evercore 2028 Summer Analyst** — `revisit: 2026-09-09`, check the board again.
2. **Land the two in-flight sweeps** (Federal Reserve system, PwC/Big Four/MBB) and re-verify NY Fed.
3. **Make `queue_query.py` assert on overdue `revisit:` dates.** That is what would have caught
   Goldman on 09-01 instead of 09-08, and it is the highest-leverage remaining change to this lane.
4. **Wire `--check` into the 06:30 `JARVIS-Career-Sweep`** so queue/board disagreement fails
   alongside URL drift.

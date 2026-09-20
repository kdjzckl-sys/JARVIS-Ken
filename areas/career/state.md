---
area: career
owner: hunter
last_pass: 2026-09-19
last_verified: 2026-09-19
next_pass: 2026-09-20
board_status: live
roles_total: 113
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-19, exit 0
sweep_status: 2026-09-19 11:55 — 25 boards, 5,847 postings, 110 student-relevant, net-new 2 (1 killed on first read, 1 filed watch), URL drift 1 (false positive — domain-wide bot wall), CV missing 0
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔻 THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**37 packets drafted · 37 pending review · 0 approved · 0 submitted · 11 passes.**

**On 2026-09-17 a role scoring 89 expired unactioned.** Dorm Room Fund had been item 1 for four
consecutive passes, was class-agnostic, selected explicitly for the founder profile he has, and
needed 25 minutes. **It is the second 85+ role to die this way**, after Pear VC on 2026-08-09, and
**both were blocked on the same missing artifact: one investment pick.**

> **Inventory is not the deliverable. A submitted application is.**
> This pass deliberately added **one** new role to the queue and **killed** the other net-new lead
> on first read. Nothing on the board is blocked on hunter — every queue item has a finished
> packet, a verified deadline, a named resume that passes its ATS gate, and pre-written answers.
> **All five are blocked on one click each.**

**The 09-18 pass did not run.** This pass recovered a two-day gap in which three of five queue
items died.

---

# 1. 🔴 THREE OF FIVE QUEUE ITEMS ARE DEAD. ONE CLOSED SIX DAYS EARLY AND THAT IS THE FINDING.

| Item | Published close | What actually happened |
|---|---|---|
| **Dorm Room Fund** (89) | 2026-09-17 11:59PM ET | **Expired unactioned** during the gap |
| **JPMorganChase edYOU** (84) | *estimated* 2026-09-18 | **Closed** — page now reads *"Registration is closed"* |
| **Prudential FIP** (75) | **2026-09-25** | **Gone from Prudential's own index — six days early** |

## Prudential is the one worth generalising, because a 403 alone would have proved nothing

Three independent signals, taken today:

1. The CXS record for **R-124881** returns **HTTP 403**, where on 09-17 it returned full JSON.
2. A search POST for `R-124881` returns **HTTP 200 with `total: 0`**.
3. A search for *"Finance Internship Program"* returns **8 live siblings** and the FIP is in none.

**On its own, signal 1 is worthless** — `les-00003` says a 403 is an inconclusive fetch artifact,
never evidence of absence. **What makes this conclusive is the controls.** The same CXS endpoint on
the same tenant returned HTTP 200 and full JSON for **two sibling requisitions in the same run**
(Actuarial R-124791; PGIM Credit R-124932), and the same search endpoint returned **11 results**
for a control query. The endpoint works. The requisition is gone.

> **Prudential reserved this in writing:** *"We review applications on a rolling basis and reserve
> the right to close earlier based on volume or role availability."*
>
> ### The board's "work to 09-24" caution was directionally right and still not early enough.
> **On a rolling requisition the published `endDate` is a ceiling, not a date.** Three convergent
> readings on 09-15, 09-16 and 09-17 all said 09-25, and all three were true and useless. **A date
> that has held for three days is not a date that will hold for six.**

## And the edYOU estimate can now never be settled, which is its own lesson

JPMorganChase's own page (HTTP 200, 121,270 bytes) reads **"Registration is closed."** That is a
**state**, not a date — the page publishes no close date and never did. All that is established is
that registration was open on 09-17 and shut on 09-19. **The 2026-09-18 estimate this board carried
for weeks was never corroborated first-party and cannot now be confirmed or refuted.** `closes:` was
emptied rather than back-filled with a plausible number.

**Third role to close inside an estimated window** (PwC, Anthropic, edYOU). **An estimated close
date is a planning aid. It is never a deadline.**

---

# 2. 🆕 THE FIND OF THE PASS: AN ELIGIBLE 81-SCORING SEAT HAD BEEN ON THE BOARD, MIS-TRACKED, FOR SIX WEEKS

**American Express runs two near-identical requisitions** — same function, same New York office,
posted the same day, closing the same night:

| Req | Title | Graduation window | His? |
|---|---|---|---|
| **26011907** | Campus Undergraduate Summer Internship Program — **2027 Finance** | Dec 2027 – Jun 2028 | **No** — class of 2028 |
| **26011904** | Campus Undergraduate Summer Internship Program — **2027 *Sophomore* Finance** | **Dec 2028 – Jun 2029** | **YES** |

`amex-sophomore-finance-2027.md` has existed since **2026-08-03** at `eligible: no`, score 30,
`revisit: 2027-08-01`. **Its `role:` field carries the title of 26011907** — the one he cannot apply
to — **under a filename naming the sophomore programme.**

> ### The class-year check was performed correctly, against the wrong requisition.
> That is a harder failure than getting the class year wrong, because every downstream check agrees
> with itself. **One word — *Sophomore* — separates the two titles, and a board that reads titles
> rather than requisition IDs collapses them.**
>
> **New rule: when an employer runs a sophomore track and a junior track of one programme, assume
> BOTH requisitions exist and enumerate them by ID before scoring either.**

**The eligible twin is now `amex-sophomore-finance-nyc-2027.md` — score 81, `open`, packet written,
ATS PASS (FINANCE, 40.0% coverage — the highest on this board), reviewed, and in the queue at 11
days out.** The old file is retained as the class-of-2028 record and re-titled with its requisition
ID so the two can never be collapsed again.

---

# 3. ✅ SIX DEADLINES RE-VERIFIED BEFORE ANYTHING WAS SOURCED. TWO GAINED A FOURTH CONVERGENT READING.

| Employer | Evidence today | Verdict |
|---|---|---|
| **Churchill** | `endDate` **09-23** (4th consecutive) + countdown **"3 days left"** → 09-22 | **HELD** — work to 09-22 |
| **NY Fed** | prose *"September 28th, 2026 (11:59 PM EST)"* + sibling countdown **"9 days"** → 09-28 | **HELD** |
| **Goldman** | *"will close on Sunday, October 4 at 11:59pm ET"* | **HELD** |
| **Point72 case comp** | *"The deadline for registration is October 1, 2026"* + timeline row | **HELD** |
| **Blackstone** | *"The deadline to apply is 11:59PM EST on Friday, October 9, 2026"* | **HELD** |
| **Deutsche Bank** | *"Registration Deadline: 11:59pm EST, October 7th, 2026"* | **HELD** |
| **Verisk** | *"Application deadline: Friday, Oct 2 @ 11:59pm ET"* | **HELD** |
| **Amex** | `ExternalPostedEndDate` 2026-10-01T03:55**Z** = 09-30 11:55PM **ET** | **HELD** |

## The NY Fed countdown is now genuinely independent, not a re-read

The PSA requisition still publishes **no structured date of any kind** — `endDate: null`. Its only
date is one prose sentence. The corroboration comes from the sibling Corporate Group requisition,
whose countdown read **"11 days"** on 09-17 and **"9 days"** today. **Two readings, two days apart,
on a widget that decrements daily, both resolving to exactly 2026-09-28.** That is a different
quality of evidence than reading the same artifact twice.

## Two method corrections worth keeping

- **Neither Verisk nor Amex is on Workday.** Both run **Oracle Recruiting Cloud**, where
  `endDate` / `timeLeftToApply` / `canApply` do not exist. `verisk.wd1` and `aexp.wd1` return 422 —
  and a **control against a known-good Workday tenant returned 200 with 2,000 postings**, proving
  the payload shape was fine and the 422 was a wrong-tenant signal, not a broken method.
- **Both Oracle end-dates are stored UTC** and land ~03:55 the next day. **Do not "correct" Amex to
  10-01 or Verisk to 10-03.**
- **`db.recsolu.com/external/*` is an auth wall**, not a closed event — it 302s to a CAS login, and
  a control on `/external/jobs` redirects identically. The public surface is the `careers.db.com`
  calendar, which is client-rendered and **defaults to the current month**; it must be advanced to
  October 2026 before the instance appears.

---

# 4. 🔍 THE SWEEP'S TWO NET-NEW ROWS: ONE KILLED ON FIRST READ, ONE FILED AS THE BOARD'S ONLY NON-BLOCKING "2027"

**The path-exists test ran before any scoring, on both.** `perplexity` → no file (genuinely new).
`point72` → two existing files, neither this requisition (genuinely new). **Neither was a
re-surfaced kill, so `sweep.py` defect 7 did not bite this pass** — but it is still unfixed and it
consumed the entire net-new budget on 09-17.

## Perplexity — **KILLED, score 9**, on the posting's own words

> *"Note: this is not a new grad posting. **1+ years of professional software engineering
> experience are expected for all applicants to this role (not including internships).**"*

Full-time, permanent, San Francisco. The parenthetical forecloses the obvious argument — founder
work is not employment. **Recorded so no future pass re-sources it: an "Early Career" title at an AI
lab is not a student seat.**

## Point72 "2027 Investment Services Internship — PIPELINE" — **`watch`, score 67**

The brief flagged this as probable class-of-2028. **It is not, and that matters.** The complete
stated requirement is *"Currently pursuing a bachelor's degree."* **No graduation window, no class
year, nothing.** Per the gate, eligibility is recorded **as stated and never inferred**.

> **This is the only "2027" posting on the board that does not class-year-block him.**
> It is a `watch` because **Investment Services is explicitly the non-investing half of the firm**
> and *"you will be considered for a variety of teams based on... our business needs"* — he cannot
> pick. **Off-compass, not ineligible.** Those are different reasons and the file says which.

## The 403 that was not drift

`future-founders-fellowship.md` was flagged by the sweep. **futurefounders.com returns HTTP 403 with
an identical 75,193-byte body at both `/fellowship/` and the bare site root** — a domain-wide bot
wall. **A URL that 403s identically alongside its own homepage has not moved.** No demotion. It
joins Bank of America and Nomura in the needs-a-real-browser bucket.

---

# 5. 🧪 THE REVIEWER PASS EARNED ITS COST — AND EXPOSED A DEFECT IN HOW HUNTER BRIEFS IT

**Three packets were reviewed from fresh context. All three came back blocked.** The catches were
real:

| Packet | The catch that mattered |
|---|---|
| **Blackstone** | *"I've heard 'no' from operators a lot"* — **unsupported** against a standing record of ~0 sends and ~1 call. Also carried **two different numbers for one claim** — "300+" in a bullet and "150-plus" in the spine, the latter a figure `content.py` **superseded on 2026-09-02**. |
| **Point72** | The entire differentiator was *"rather than picking a company he has never followed"* — **the posting says "Research a company selected by Point72"**. The case is **assigned**. And the packet **omitted the "publicly available sources only" rule, stated twice**, while telling him to lean on AI tooling. |
| **Amex** | *"Roughly a third of the pipeline advanced to pre-LOI on that screen"* — the arithmetic works but the **causal authorship was invented**. And a weakness answer claiming he'd *"never had my work checked against a professional standard"* **on the same page as an investment banking internship**. |

## But four findings across three reviews were FALSE, and all four trace to one cause

The reviewers flagged *"healthcare-sector equity research"*, *"investment committee"*, *"a
deterministic evidence gate"* and the *Next.js/Node/Postgres* attribution as fabrications.
**All four are verbatim lines in `bin/resume/content.py` (228, 57, 58) and ship on his actual
resume.**

> ### The defect is in hunter's reviewer brief, not in the packets.
> The brief hands the reviewer a **hand-summarised fact list**, and a summary that omits a resume
> line makes every use of that line look invented. **A reviewer cannot distinguish "unsupported" from
> "absent from the list I was given."**
>
> **Fix, applied from the Amex review onward: ship the relevant `content.py` block verbatim as the
> fact list, never a paraphrase of it.** The Amex review was run that way and still produced two
> false positives, because the block shipped was the wrong variant. **Next pass: ship the whole
> block.** An unreviewed false positive costs a correct claim — which is worse than a missed one,
> because it makes the packet weaker and the pass feels productive while doing it.

**Nothing was "fixed" on a false finding.** Each rejection is recorded in the role file's log with
the `content.py` line number.

---

# 6. ✅ THE STALE-COUNTDOWN DEFECT IS NOW CHECKED MECHANICALLY, NOT PROMISED

`les-00007` was fixed by hand on 09-17. This pass **scanned all six queue-bound packets** for any
surviving `N days` / `TONIGHT` / `~N HOURS` string. **All six clean.** Three more were stripped in
the process: Blackstone *"39 DAYS"*, Point72 *"31 DAYS"*, Goldman *"26 days"* — **every one correct
on its drafting day and wrong today.**

The regex is three lines and it should live in `queue_query.py --check`. **It is still not there.**

---

# 7. 📊 BOARD

**113 role files · 37 `open` · 46 `watch` · 13 `killed` · 13 `closed` · 1 `applied` · 3 `unverified` ·
queue 5/5 · `--check` PASS exit 0 · `cv_route check` **missing=0** · overdue revisits **0**.**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | **3 replaced** |
| `open` | 37 | −2 |
| Deferred, dated, above cap | 4 | −2 |
| Undated qualifiers (≥70, unrankable) | **20** | — |
| `watch` | **46** | **+1** (Point72 Investment Services) |
| `killed` | **13** | **+1** (Perplexity) |
| `closed` | **13** | **+3** (DRF, edYOU, Prudential) |
| `applied` | 1 | — (Jane Street Bridge, 2026-08-28) |

**Open roles by lane:** `s-and-t` 19 · `ai` 4 · `sales` 3 · `pe-vc` 3 · `fit-other` 3 ·
`corp-dev` 3 · **`founder-edge` 2.**

## Why almost nothing was sourced, stated plainly

`founder-edge` is still the thinnest lane and the sophomore early-insight peer set remains
**~saturated at 23 employers**. **Santander re-probed: `{"searchText":"Sophomore"}` → total 0 for a
second consecutive pass** — and the **control proves the probe works**, since the same endpoint
returned **105** results for "Corporate & Investment Banking". Real absence, not a broken query.
The sophomore window is Sept–Oct 2026 and the prior cycle opened **September 29 — ten days out.**
`revisit` moved to the anniversary.

**`archive.org` is still blocked** on the Req1493623 recovery, but the failure changed: it was
**offline** on 09-17 and returns **HTTP 429 rate-limited** today, on both the availability API and a
CDX fallback. **Reachable but throttled is a different state than down**; retry next pass.

**Underscore VC is the honest non-result.** Its page does state *"Apply by 9/25"* — with **no year**,
on a page that self-describes as *"the 2025-2026 academic year"*. The board's estimated 2026-09-25
matches a real string belonging to the **prior cycle**. **Treating that as corroboration would be
exactly the error the gate exists to prevent.** Held `estimated`.

---

# 8. 🤝 REFERRAL PATHS — THE CRM HAS NAMES AND NOT ONE OF THEM IS WARM

Cross-referenced for all five queue items. Matches exist at **Goldman** (`ashley-ye`, `aidan-kelly`,
`ingrid-tierens`), **Blackstone** (`ben-steiner`, `mark-janiak`), **Point72** (`reha-tutuncu`),
**Nuveen/Churchill** (`stephen-liberatore`) and **NY Fed** (`jeff-garofano`, `julian-gonzalez-murphy`,
plus three research analysts).

**Every single one checked is `status: cold`, `entry: sourced`, with no email, no recorded touch and
an empty `last_touch`.** `mark-janiak`'s `planned_first_touch` is **2026-12-10** — two months after
the Blackstone deadline and a week after the programme ends.

> ### The Blackstone packet called two of them "a referral path." That was false and it is corrected.
> **A sourced name is not a relationship.** Every affected packet now says the application goes in
> cold and should stand on its own.

**Zero new referral asks handed to extro, for the second consecutive pass, and the reason is
unchanged:** the single outstanding ask — `dorothy-lee.md`, the Stillman Executive Mentorship
Program — **has been overdue since 2026-09-02 and is still unactioned.** Extro's constraint is
Kenneth's send action, not draft availability. **Adding a fourth ask to an unsent pile would worsen
the exact bottleneck this board is trying not to worsen.**

---

# Next pass — in priority order

1. **Get one application submitted.** Churchill closes in four days and is the only item inside a
   week. **And pull the transcript PDF** — three minutes, possibly required by three queue items.
2. **Start Blackstone's written half even though it is not in the five.** Its Pymetrics + digital
   interview cannot be done on the last evening, and a date-ordered queue will never surface it in
   time. This is the one case where the cap is the wrong instrument.
3. **Ship `content.py` verbatim as the reviewer fact list.** Four false findings in three reviews,
   one cause. **A false positive is worse than a missed one** — it deletes a true claim.
4. **Put the stale-duration regex into `queue_query.py --check`.** Three more dead countdowns found
   by hand this pass. It is three lines.
5. **Fix `sweep.py` defect 7** — read `status: killed` out of `roles/`. Didn't bite today; cost the
   whole net-new budget on 09-17.
6. **Poll Santander on 09-29.** Prior cycle opened that date; window is live now.
7. **Enumerate sophomore/junior requisition PAIRS at every employer already on the board.** Amex
   proved one exists. **PGIM, Point72, Citi and Stifel all run split tracks** and none has been
   checked for a second requisition ID.
8. **Build the second surface for the 20 undated qualifiers.** Seventh consecutive pass — a 91, an
   87 and an 85 with finished packets are invisible purely for lack of a parseable date.
9. **Bank of America needs a real browser render.** Largest employer with no file; a fetch cannot
   see it. Same bucket now holds Future Founders and Nomura.
10. **Retry `archive.org`** for Req1493623 — throttled today, not down.
11. **Ask Kenneth about Anthropic** (Claude Builder Club closed 09-15): did he submit? Correct
    `applied:` either way. **Carried, unanswered, third pass.**
12. **Decide the `content.py` line 42 wording.** A cold reader read *"sold on a build fee plus a
    monthly retainer"* as a delivering book of business. Ships on ~30 packets. **Kenneth's call.**

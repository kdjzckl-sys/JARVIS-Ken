---
area: career
owner: hunter
last_pass: 2026-09-14
last_verified: 2026-09-14
next_pass: 2026-09-15
board_status: live
roles_total: 106
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-14
sweep_status: FAILED 2026-09-14 — total false zero, zero usable intelligence, see §1
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 1. 🚨 THE SWEEP FAILED TODAY AND REPORTED THE FAILURE AS A MARKET FACT. THIRD NETWORK-TRUST DEFECT IN FIVE PASSES.

`areas/career/leads/latest.md`, generated 2026-09-14 11:55 by `bin/career/sweep.py`, reports
**0 postings across 25 boards · 0 student-relevant · 0 net-new · 0 URL drift.**

**Every one of those zeros is false.** Measured on this box, from this session:

| Check | `sweep.py` said | What actually happened |
|---|---|---|
| 25 job boards | **25/25 `URLError`** | **25/25 returned HTTP 200 and `5,803` postings** when fetched directly from this same machine minutes later |
| ~43 apply-URL drift checks | **all `REFUSED_SSRF`** | The checker **never made a request.** That is not a network result, it is an internal refusal |
| `boards-api.greenhouse.io` | unreachable | `nslookup` → 13.35.107.96 / .124 / .25 / .82 · `curl .../boards/anthropic/jobs` → **HTTP 200** |
| `claude.com/programs/campus` | n/a | **HTTP 200**, page fetched and parsed by this pass |

**A 100% failure rate across 25 independent third-party hosts is an infrastructure fault, not a
market observation.** No plausible world has DRW, Stripe, IMC, Databricks, Point72, Jane Street,
Anthropic, Notion, OpenAI, Figma, Ramp, Robinhood and Cursor all going dark in the same minute and
coming back for `curl`.

> ## The defect class, named: **`sweep.py` trusts its own transport, and reports transport failure as market truth.**
>
> This is the **third instance in five passes** and each one wore a different costume:
>
> | Pass | Costume | What it would have cost |
> |---|---|---|
> | **09-10** | **false-MOVED** — dead requisition 302s to the board root, returns 200, checker calls it moved | A live apply URL rewritten to a dead one |
> | **09-12** | **false-DEAD** — ISP resolver returns a non-routable address for `form.typeform.com` | The only item closing that day, demoted on its last day |
> | **09-14** | **total false-ZERO + blanket `REFUSED_SSRF`** | An entire pass concluding "nothing is open" |
>
> **They are one bug wearing three faces: the checker accepts a single network answer as evidence
> about the world.** A DNS answer, a redirect, or an SSRF guard's refusal are all statements about
> the *fetch*, never about the *posting*. `les-00003` already says this for 403s and client-side
> renders; the rule needs to generalise to every transport outcome.

**Today's sweep contributed ZERO usable intelligence about the market.** The only two sections still
trustworthy are the two that never touched the network, and both are local filesystem reads:

- **§3 resume routing** — `ok 43 / missing 0 / review 0 / PDFs missing: none`. Re-run by this pass:
  **ok=42, missing=0** (the count moved because one role changed state, not because routing broke).
- **§4 review drafts** — 39 live roles with packets → 39 draft files, **39 pending / 0 approved /
  0 submitted**, as of 11:55. That number is real and it is §7 of this file. **After this pass it reads
  38 / 0 / 0** — Anthropic retired out, Prudential written in.

**Consequence: this pass sourced manually**, straight against the first-party board APIs. Method and
results in §5.

---

# 2. 📅 A SECOND PASS WAS MISSED IN FOUR DAYS — AND THIS TIME IT COST SOMETHING MEASURABLE

`next_pass` was **2026-09-13**. It did not run. The pass before that, `next_pass: 2026-09-11`, also
did not run. **Two misses in four days.**

Every date in this file and in `apply-queue.md` was **re-computed from 2026-09-14**, never carried
forward, and every queue deadline was **re-retrieved from the employer** rather than re-read from
the board.

> **The missed pass was not free this time.** See §3: the Anthropic Typeform's own cutoff moved
> **+33 hours** between 09-12 and today. A pass on 09-13 would have caught that as a **live 33-hour
> extension**. Instead this pass caught it as a postmortem, 81 minutes after the extended wall
> expired. **The gap between a monitor and a historian is whether it runs on schedule.**

---

# 3. ⏰ THE ANTHROPIC DEADLINE MOVED +33 HOURS AND THEN EXPIRED. THE BOARD'S FIRST MEASURED MISS.

**`roles/anthropic-claude-builder-club.md` → `status: closed`.**

Re-fetched today, twice, with cache-busting query strings (HTTP 200, 550,108 bytes both times;
response headers `cache-control: private no-cache no-store max-age=0 must-revalidate`). The form's
own renderer state, verbatim:

```
accessScheduling: {"closeScreenData":{},"formCloseTimestampLimit":1789398000,"isFormClosed":false}
```

| | Epoch | UTC | ET |
|---|---|---|---|
| **09-12 pass recorded** | `1789279200` | 2026-09-13 06:00 | **2026-09-13 02:00** |
| **Today reads** | `1789398000` | 2026-09-14 15:00 | **2026-09-14 11:00** |
| Delta | | | **+33 hours, exactly** |

**Anthropic extended the wall by 33 hours and then it expired.** Fetched at 12:21 PM ET — 81 minutes
late.

## The board cannot tell you whether it is still submittable, and says so instead of picking

`formCloseTimestampLimit` has passed. **`isFormClosed` still reads `false`.** Those two fields now
contradict each other and there is no third first-party signal: `api.typeform.com/forms/ghysMPIY`
returns HTTP 200 but exposes `settings` **without** `access_scheduling`, so the renderer block is the
only source and it is internally inconsistent. Rendering the form in a browser to find out is
forbidden — no headless browser against an application surface.

**Operationally: the window is treated as expired, the item is off the live queue, and if Kenneth
wants to open the link and see, that costs him nothing.**

## ❓ THE BOARD CANNOT OBSERVE SUBMISSION, AND THIS IS THE QUESTION THE PASS OWES HIM

**Did you submit the Anthropic Claude Builder Club application?**

Hunter sees role files, not Anthropic's response table. `applied:` is empty because nothing ever
wrote to it — **that is a record of hunter's ignorance, not of his inaction**, and the board will not
claim either way.

- **If he did:** set `applied:` and `status: applied`. The file is corrected and this section is a
  near-miss story.
- **If he did not:** this is **the board's first measured miss** — a complete, ATS-gated,
  cold-reviewed packet, drafted 2026-09-06, that sat for eight days while the window closed. It was
  the highest edge-fit item this board has ever carried in the `founder-edge` lane.

**And it had a second-order cost.** `roles/cursor-ambassadors.md` (score 77, `founder-edge`) had its
packet withheld on 09-06 precisely because Cursor's FAQ prefers ambassadors not hold a competing
programme — the file deferred to Anthropic. **Anthropic then closed.** The founder-edge lane now
holds **two open roles and zero filed applications** because one seat was withheld for another that
expired. *A conditional deferral has to be checked on the clock of the thing it depends on, not on
the clock of the next pass.* Cursor is unblocked in-file with a stated trigger.

---

# 4. ✅ EVERY OTHER DEADLINE RE-VERIFIED FIRST-PARTY. NONE MOVED. TWO POSTINGS DISAGREE WITH THEMSELVES.

Deadline re-verification ran **before** any sourcing, as the mode requires.

| Item | Board said | Retrieved first-party today | Verdict |
|---|---|---|---|
| **Dorm Room Fund** | 2026-09-17 | *"11:59PM ET on 9/17"* for NY & Midwest; *"reviewed on a rolling basis"* | Unchanged · **3 days** |
| **JPMorganChase edYOU** | 2026-09-18 | ⚠ Still unrenderable — see below | **Held → resolved, demoted to `estimated`** · **4 days** |
| **Churchill** | 2026-09-23 | Workday `endDate 2026-09-23`, `canApply true` | Unchanged · **9 days** |
| **NY Fed** (both desks) | 2026-09-28 | *"September 28th, 2026 (11:59 PM EST)"*, both desks | Unchanged · **14 days** |
| **Prudential FIP** | 2026-09-28 | `endDate 2026-09-28`, *"at midnight ET"*, **rolling** | Unchanged · **14 days** |
| **Point72 case comp** | 2026-10-01 | *"The deadline for registration is October 1, 2026."* | Unchanged · 17 days |
| **PwC Deals FDD 2028** | 2026-10-02 `estimated` | Deadlines page unchanged; still no stated date covering this req | **Still an estimate** · 18 days |
| **Goldman ELS** | 2026-10-04 | *"Applications are open now and will close on Sunday, October 4 at 11:59pm ET"* | Unchanged · 20 days |
| **Deutsche Bank info session** | 2026-10-07 | Feed confirms **session 2026-10-08**; no registration-deadline field exists | Session confirmed; **close still inferred** · 23 days |
| **Blackstone Future Leaders** | 2026-10-09 | *"11:59PM EST on Friday, October 9, 2026"* | Unchanged · 25 days |
| **Evercore ISI 2028** | 2026-11-15 | *"open September 9, 2026, and close November 15, 2026"* | Unchanged · 62 days |
| **Evercore M&A 2028** | 2026-11-15 | Same | Unchanged · 62 days |
| **Future Founders** | watch | *"currently closed… applications reopen in October 2026"* | `revisit: 2026-10-06` correct |

## ⚠ Two postings state their own deadline twice and disagree with themselves

Both are recorded, and in both cases **the board carries the earlier number.**

- **Churchill.** Structured `endDate: 2026-09-23`. The same Workday record's own countdown widget
  reads **`timeLeftToApply: "8 days left to apply"`** — which from today lands on **2026-09-22**.
  `closes:` stays at the stated field; **the queue tells him to plan for 09-22.**
- **NY Fed, Corporate Group desk.** Structured `endDate: 2026-09-29`; the description prose says
  **September 28th**. The other desk has **no structured end date at all**. The board carries
  **2026-09-28** — the prose, and the earlier. Recorded so no future pass "corrects" it upward off
  the Workday field and hands him a day that may not exist.

> **This is the Anthropic lesson generalising, and it is now a standing rule:** *where a source
> states its own deadline more than once and the statements disagree, the earlier one governs.*
> Published vs enforced (Anthropic), structured vs prose (NY Fed), field vs widget (Churchill) — same
> shape every time.

## ⚠ JPMC: the hold is resolved in the only direction that costs nothing

JPMorganChase's own programme page (HTTP 200, 122,258 bytes, **full prose extracted this pass**)
states the population verbatim — *"a selective, virtual educational program designed for **college
sophomores** in the United States"* — and states **no deadline at all.**

The Yello registration form remains a **529-byte SPA shell**. Five candidate API paths probed today:
**four return 401**, and the one returning 200 serves the same 529-byte shell — it is the client-side
catch-all, not an API. Rendering it is forbidden.

**So `date_confidence` goes `stated` → `estimated`.** 2026-09-18 was read off a 09-10 render that two
subsequent passes cannot reproduce. **A date hunter cannot re-retrieve is not a stated date, whatever
it was when it was captured** — keeping it labelled `stated` was the quiet error in that file.

> **The operational consequence is the opposite of a demotion.** An unconfirmable near deadline on a
> *free virtual programme with a short registration form* is an argument for filing **today**, not
> for deferring. Downside of being early: zero. Downside of the date being real: a semester.
> **It stays at slot 2 and the instruction is "register today", not "plan around 09-18".**

## New stated facts surfaced by full-text extraction

The 09-12 postmortem found that a **truncated posting extract** handed the cold reviewer a lossy
artifact and produced a false positive. Full-page extraction is now standing, and on its first run it
recovered three things prior passes had recorded as absent or never had:

- **Evercore M&A 2028 now states `Expected Base Salary Range: $120,000 – $120,000`.** The 09-12 pass
  wrote *"None stated on the M&A one."* **That was hunter's extractor, not Evercore's page.**
  **M&A pays $5,000 more than the ISI S&T seat for the same summer** — worth knowing before he spends
  key one of the two Evercore permits.
- **Prudential FIP states `$33.00–$35.00` per hour**, *"Apply to up to three roles"*, and a
  **first-round recorded video interview** as a named stage. None of the three was on the 09-08
  capture.
- **Prudential FIP opens with *"Are you a rising junior or senior…"*** — see §6.

---

# 5. 🔎 MANUAL SOURCING — 5,803 POSTINGS READ, 0 NET-NEW QUALIFY, 3 COHORT KILLS

With the sweep dead, this pass went straight to the first-party board APIs.

| | |
|---|---|
| Boards fetched directly | **25 / 25, all HTTP 200** |
| Total postings retrieved | **5,803** |
| Student-relevant, US/NY/NJ/remote | **117** |
| Not already on the board | **113** |
| Read first-party in detail | **13** |
| **Entering the board as `open`** | **0** |
| **Killed with reason recorded** | **3 cohorts (≈20 requisitions)** |

**Zero net-new is the correct answer and it is not a shrug.** Thirteen postings were pulled
individually and read against the five-field gate. Every one failed, and they failed in exactly two
ways:

### Kill 1 — `roles/robinhood-summer-2027-internships.md` (11+ US requisitions)

New York seats, Kenneth-shaped titles — *Crypto Partnership Intern*, *Crypto Operations Intern*,
*Brokerage Risk Analyst Intern*. On the title line this was the most attractive cohort the sweep
produced. **Every one is gated to *"an expected graduation date of Winter 2027/Summer 2028"*.**
He graduates **May 2029**.

### Kill 2 — `roles/drw-summer-2027-internships.md` (8 requisitions)

**DRW Venture Capital Analyst Intern** was the single most interesting title of the day — a prop
firm's venture arm hiring an undergraduate to *"underwrite and evaluate investments based on risk and
return fundamentals"*, $80,000 annualised. **Gated to *"graduating between December 2027 and June
2028"*, and Chicago-only.** His 3.9 clears their 3.5 floor with room; the window does not contain him.

### Kill 3 — `roles/brex-startups-ambassador.md`

Surfaced on the word **"Ambassador"**, which is one of the few genuinely class-agnostic lanes he has.
**It is a full-time enterprise sales seat**: *"3+ years of experience in venture capital and/or
working at a startup"*, OTE **$135,600–$169,500**, San Francisco.

> ## 🎯 THE FINDING WORTH MORE THAN ANY POSTING TODAY
>
> **A requisition titled "Summer 2027 Intern" is, at almost every firm, the class-of-2028 penultimate
> summer.** Robinhood and DRW both say so in their own words, independently, in the same week.
>
> **Kenneth's Summer 2027 seats do not come from the general intern class at all.** They come from
> two places and only two:
>
> 1. **Sophomore-specific programmes** — NY Fed Sophomore Career Exploration, PGIM's two sophomore
>    externships, Stifel Sophomore Explorers, Goldman ELS (*"second-year undergraduate"*), Blackstone
>    Future Leaders (*"current sophomores graduating between Fall 2028 – Spring 2029"*).
> 2. **The rare posting whose graduation window runs late enough to contain May 2029.**
>    **Prudential FIP is the only one on this entire board that does** — *"December 2027 and May
>    2029"* — which is precisely why it got the free queue slot today.
>
> **A future pass that filters on "Summer 2027" in the title is filtering for the wrong class.**
> Filter on the graduation window, or on the word *sophomore*.

**Second lesson, cheaper but recurring:** *Ambassador*, *Fellow*, *Campus* and *Residency* are title
words that a student-keyword filter reads as signal and that firms also use for senior commercial
roles. **Read the requirements line before the title line.** Three of today's kills were caught by
exactly that check.

**No lane is empty.** Open roles by lane: `s-and-t` 19 · `ai` 4 · `pe-vc` 4 · `corp-dev` 4 ·
`fit-other` 4 · `sales` 3 · `founder-edge` 2. **`founder-edge` dropped 3 → 2 today** — that is the
Anthropic closure, not attrition, and it is the lane where his edge is sharpest.

---

# 6. 📦 ONE PACKET WRITTEN — PRUDENTIAL FIP — AND THE COLD REVIEWER BLOCKED IT ONCE

**`roles/prudential-finance-internship-program-2027.md` · `packet: none` → `drafted` · queue slot 5.**

The file had already recorded, on 09-12, that it was *"the first dated item in"* when a slot freed.
The Anthropic slot freed. It went in. **Sequence run in full: draft → ATS gate → cold reviewer →
one revision → queue.**

**ATS:** FINANCE.pdf, all five hard checks PASS (text layer 4,815 chars, name/email/phone/LinkedIn
parse, section order intact). **Keyword coverage 20.0% of the top 30 terms — reported, not acted on.**
The misses are *corporate finance, FIP, FLDP, accounting, Prudential*; he has not worked in corporate
finance, so those words do not go on the page.

## Re-scored 78 → 75 on a line the 09-08 extraction had truncated away

The posting **opens** with *"Are you a **rising junior or senior** looking to apply your Finance,
Accounting, and/or tech systems knowledge…"* That is marketing preamble, not the requirements block —
the stated gate is *"graduating between December 2027 and May 2029"*, which contains him. **But a
human screener reads the first line.** Eligibility 35 → 32.

> **The resolution is true, and it now leads the cover letter: the programme starts June 7 2027, by
> which point he IS a rising junior.** That one sentence answers the headline objection, and the
> first draft never wrote it.

## 🔬 The cold reviewer blocked on one inflation and found four strategic defects

| # | What the fresh-context read caught |
|---|---|
| **1 — BLOCKING** | *"my Accounts Payable **year**"* against **seven months** — and the same letter states *"For seven months"* four paragraphs earlier. **The packet inflated its own correctly-stated fact and contradicted itself inside one document.** |
| 2 | The letter told a programme whose stated purpose is a Corporate Finance leadership pipeline that he saw the seat as *"one building away"* from markets. Self-defeating. Cut. |
| 3 | **No leadership anywhere in a packet applying to a leadership-development programme** — the Co-Vice President title had been dropped from the bullet describing the work, while *"Experience in leading ideas, teams, and initiatives"* is a named plus in the posting. |
| 4 | The five "tailored" bullets contained **no Accounts Payable line at all**, while the packet's own footer called AP *"the strongest single fact for this posting."* **The bullet set was copied, not tailored.** |
| 5 | Work authorization never stated, though the posting names sponsorship explicitly. |
| 6 | A **"~12 minute"** submit estimate asserting three specific negatives about a Workday form hunter never opened. |

All fixed in **one** revision. Also fixed: a tense-broken bullet, and a "what are you looking for"
answer that dismissed the AP and WOW internships the same letter was built on.

> ## The recurring defect in how hunter drafts, and this is the second time in three passes: **OVERSTATEMENT BY ROUNDING.**
>
> 09-12 was *"**modelled** an oil and gas transaction"* for *"produced the M&A analysis"*.
> Today it was *"**year**"* for *"seven months"*.
> **Both were upgrades of a fact the packet itself stated correctly somewhere else.**
>
> **The tell is a document that disagrees with itself — and that is checkable without a reviewer, so
> it should be.** A self-consistency pass over every packet before it reaches the reviewer would have
> caught today's for free and left the reviewer's budget for the four strategic findings, which is
> where it actually earned its cost.

## And a CRM defect worth more than the packet

The 09-08 entry said *"None in CRM at Prudential Financial."* **That was a search defect.** The query
matched the literal employer string `prudential`. **PGIM is Prudential**, and the posting itself
places FIP interns *"within Global Retirement & Insurance, **PGIM**, and International."*

Searching `prudential|pgim` returns **four named contacts**: `jordan-rosenhouse.md` (PGIM Fixed
Income), `ken-dsouza.md` (MD, PGIM Quantitative Solutions), `michael-gormally.md` (PGIM Credit ED),
`rory-cummings.md` (MD, PGIM Quant Solutions). All four cold, all four `last_touch` empty.

**None of them is a referral into FIP and the packet says so plainly** — a PGIM portfolio manager
cannot move a Corporate Finance application in Newark. What they are is the evidence behind *"why
Prudential."* **One ask only handed to extro** (Rosenhouse — most junior, closest to a peer ask),
because extro's queue is deep and unsent.

> **Standing fix: search the CRM on the corporate FAMILY, not the employer string.**
> PGIM/Prudential, Evercore ISI/Evercore, Churchill/TIAA are all one-entity-two-names on this board.

---

# 7. 🔻 38 PACKETS DRAFTED. 0 SUBMITTED. THIS IS THE PROBLEM AND IT IS NOT INVENTORY.

**106 role files · 40 open · 38 open roles carrying a finished packet · 38 exported to `drafts/` ·
38 pending review · 0 approved · 0 submitted · 4 retired.** *(`bin/career/drafts.py`, re-run at the
end of this pass: `live_with_packet=38 written=1 unchanged=37 no_packet=4 retired=4`. The sweep's
11:55 figure of 39 predates the Anthropic retirement and the Prudential write.)*

**The constraint is not inventory, and it has not been for seven passes.** No lane is empty. Twelve
dated qualifiers and nineteen undated ones are sitting with finished, ATS-gated, cold-reviewed
packets. **The constraint is Kenneth's review throughput**, and today it has a measured cost attached
for the first time: **a window expired behind a finished packet** (§3).

This is extro's failure precisely — 23 drafts, 0 sent — reproduced one lane over, at nearly twice the
inventory.

> ## The single highest-value submit this week: **Dorm Room Fund, item 1, 3 days out.**
>
> Highest score on the queue (**89**), **reviewed on a rolling basis** so early genuinely helps,
> **class-agnostic** so no eligibility argument can kill it, and it selects explicitly for the
> founder profile he actually has. **If exactly one thing gets submitted this week, it is that one.**
>
> **Second, and it is nearly free: JPMorganChase edYOU, item 2, ~6 minutes.** A short registration
> form for a virtual sophomore programme whose only gate is being a sophomore.
>
> **Three days, two submissions, under half an hour of total keyboard time.** That would take this
> board from 0 to 2 and end the comparison to extro.

**One packet was added today, not five, and that is deliberate.** Adding to a pile he is not
consuming makes the pile harder to start. `roles/cursor-ambassadors.md` (77, rolling, now unblocked
by the Anthropic closure) is **deliberately left without a packet**, with a stated trigger: *next pass
writes it unless at least one application has been submitted by then.*

## The 4 live roles the sweep says have no packet — named, and why each stays that way

All four are **below the ≥70 packet bar** and therefore are not owed a packet by ROLE-SPEC. The
sweep's draft index counts packet-less live roles without checking the score gate, which is why it
reads as a debt.

| Role | Score | Eligible | Why no packet |
|---|---|---|---|
| Stryker — Summer 2027 Internship, Finance (NJ) | **48** | yes | Below 70. `watch` in substance — tracked, no packet. |
| Blackstone — 2027 BXPE Summer Analyst | **30** | **no** | Class-year blocked. Below 40 by construction. |
| Truist Securities — 2027 IB Summer Analyst | **28** | **no** | Class-year blocked. |
| Nomura — Explore Nomura Freshman & Sophomore | **0** | unclear | Gate not cleared; no first-party eligibility retrieved. |

**The real packet-less debt is one role, not four: `cursor-ambassadors` at 77** — the only role above
the bar without a packet. It is deferred on purpose, above, with a trigger.

---

# 8. 📊 BOARD

**106 role files · 12 dated qualifiers · 19 undated qualifiers · queue 5/5 · `--check` PASS ·
`cv_route ok=42 missing=0 review=0` · overdue revisits 0 · 2 revisits due today, both answered ·
drafts 38 pending / 0 approved / 0 submitted**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (Anthropic out, Prudential in) |
| `open` | 40 | −1 |
| Deferred, dated, above the cap | 7 | −1 |
| Undated qualifiers (≥70, unrankable) | **19** | — |
| `watch` | 45 | — |
| `killed` | **11** | **+3** |
| `closed` | **8** | **+1** |
| `unverified` | 2 | — |

**Applications submitted to date: 0.** Still the only number that matters.

> **Three passes running, the binding constraint has been the board's own hygiene, not its
> inventory.** 09-10: two dead queue slots and an invented employer rule. 09-12: a false-DEAD URL
> check, a deadline wrong by an hour, four items stating two countdowns each, three packets citing a
> resume line that is not on the resume. **Today: a sweep that reported 25 live boards as dead and
> called it a market, a deadline that moved 33 hours and expired unwatched, two postings disagreeing
> with themselves, a CRM search that could not see a subsidiary, and a packet that inflated its own
> verified fact.**
>
> **None of that is a sourcing problem, and every one of them would have been made worse by sourcing
> more.**

---

# Next pass — in priority order

1. **Fix `sweep.py`'s transport-trust defect once, not three times.** The `REFUSED_SSRF` guard is
   firing on 25 legitimate third-party board APIs and on ~43 employer apply URLs — it needs an
   allowlist or it is not a guard, it is an outage. Then fold in the 09-10 false-MOVED (redirect to a
   board root or `?error=true` ⇒ DEAD) and the 09-12 false-DEAD (use a public resolver, never the
   system one). **One rule covers all three: a transport outcome is never evidence about a posting.**
   **And make the sweep fail LOUD** — 25/25 unreachable must print `SWEEP INVALID`, not a table of
   zeros with a "boards unreachable" footnote.
2. **Get one application submitted.** Dorm Room Fund, 3 days. Everything else on this list is
   second to that, and §7 is why.
3. **Ask Kenneth about Anthropic** (§3) and correct `applied:` either way. The board's first measured
   miss should be recorded accurately, not assumed.
4. **Build the second surface for the 19 undated qualifiers.** Unchanged for four passes because it
   is a design problem, not a sourcing one. **A 91 and an 87 with finished packets have now been
   invisible for four passes** while 84s hold slots, purely for lack of a parseable date.
5. **Add a self-consistency check to the draft step, before the reviewer** (§6). A packet that states
   a fact two different ways is catchable with a diff, not a model — and it has now happened twice in
   three passes.
6. **Use Prudential's other two application slots.** The posting invites three; hunter verified one.
   Same resume, same answers — cheap.
7. **Start recruiting the Point72 case-competition team.** Registration closes 2026-10-01 and needs
   2–4 Seton Hall first- or second-years plus a captain. **The form is not the lead time; the team is.**
8. **Decide the FINANCE resume question.** Primerica, Seton Hall Accounts Payable and Crowe are absent
   from the shipped variant. **Today's packet made it concrete:** AP is the single most relevant fact
   for Prudential and it exists on the PDF only inside the Skills line. Regenerating is Kenneth's call
   (`bin/resume/fit.py`, never a hand edit); the packets are correct either way.
9. **BMO Recruiter Insights (2026-09-24)** still returns *"The event has already ended"* for a future
   date. Needs a real browser render and is therefore out of reach. **Not asserted either way.**

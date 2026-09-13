---
area: career
owner: hunter
last_pass: 2026-09-12
last_verified: 2026-09-12
next_pass: 2026-09-13
board_status: live
roles_total: 103
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-12
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# ⏰ THE HEADLINE: ITEM 1 CLOSES TONIGHT, IT IS LIVE, AND THE DEADLINE THE BOARD WAS CARRYING WAS WRONG BY 59 MINUTES

**Anthropic PBC · Claude Campus Ambassador (Builder Club). Re-verified first-party before anything
else this pass. OPEN. 0 days.**

`claude.com/programs/campus` returns HTTP 200 and still reads *"Applications now open"* and
*"Applications close 11:59pm PT on September 12."* **The Typeform carries its own hard cutoff and it
is earlier.** Verbatim from the form's own renderer state:

```
accessScheduling: {"closeScreenData":{},"formCloseTimestampLimit":1789279200,"isFormClosed":false}
```

**`isFormClosed: false`** — accepting responses right now.
**`1789279200` = 2026-09-13 06:00:00 UTC = 11:00 PM PT tonight = 2:00 AM ET Sunday.**

> ## The marketing page says 11:59pm PT. The form stops at 11:00pm PT. **The form accepts the submission, so the earlier one governs.**
>
> The board has carried **"2:59am ET"** since 09-06. **Wrong by an hour, and on the wrong side** —
> filing at 11:30pm PT trusting the published deadline lands on a closed form. Corrected in
> `apply-queue.md`, `roles/anthropic-claude-builder-club.md` and `drafts/`.
>
> **A published deadline and an enforced deadline are different facts.** Where the form exposes its
> own cutoff, the form wins. That is a new standing rule and it generalises past this role.

## 🚨 And the sweep reported this exact role as a broken URL. It is not. The box's DNS is.

The 11:20 sweep raised `[FAIL] anthropic-claude-builder-club.md  URLError`.
`form.typeform.com` resolves through the machine's ISP resolver to **167.206.37.145** — an
Optimum-owned address that refuses :443. Through 1.1.1.1 and 8.8.8.8 it resolves to
**98.85.143.141 / 52.87.113.145 / 100.29.197.54**. Fetched against the real address: **HTTP 200,
550KB, `<title>Claude Campus Ambassadors | Application</title>`.**

> **A URL checker that trusts the system resolver reports a live page as DEAD for any domain the ISP
> mangles.** That is a **false-DEAD** — the exact mirror of the Greenhouse **false-MOVED** logged on
> 09-10, and the second resolver/redirect-trust defect in `sweep.py` in three passes. **Had it been
> believed, the only item closing today would have been demoted on its last day.** Fix both together.

---

# 📅 A PASS WAS MISSED. ALL FIVE DEADLINES RE-VERIFIED FIRST-PARTY, NONE MOVED — BUT THE PAGE WAS CONTRADICTING ITSELF

`next_pass` said 2026-09-11. It did not run. Every date was re-computed from 2026-09-12 rather than
carried forward, and **every queue deadline was re-retrieved from the employer, not re-read from the
board.**

| Item | Board said | First-party today | Verdict |
|---|---|---|---|
| **Anthropic Builder Club** | 2026-09-12 | claude.com 200; form `isFormClosed:false`, cutoff 11:00pm PT | **Open. 0 days. Time corrected.** |
| **Dorm Room Fund** | 2026-09-17 | *"11:59PM ET on 9/17"* for NY & Midwest; *"reviewed on a rolling basis"* | Unchanged. **5 days** |
| **JPMorganChase edYOU** | 2026-09-18 | ⚠ **Could not re-render** — Yello SPA 529 bytes, API 401 | **Held. See below.** |
| **Churchill** | 2026-09-23 | Workday CXS `endDate 2026-09-23`, `canApply true` | Unchanged. **11 days** |
| **NY Fed** (both desks) | 2026-09-28 | *"September 28th, 2026 (11:59 PM EST)"* | Unchanged. **16 days** |

**Also re-verified:** Prudential FIP (*"Monday, September 28, 2026, at midnight ET"*, **rolling**),
Point72 (*"deadline for registration is October 1, 2026"*), both Evercore requisitions, Future
Founders.

## 🔴 Four of five items stated two different countdowns for the same deadline

| Item | Header said | Body said | Truth |
|---|---|---|---|
| Anthropic | 2 DAYS | **5 DAYS** | **0** |
| Dorm Room Fund | 7 DAYS | **17 DAYS** | **5** |
| Churchill | 13 DAYS | **17 DAYS** | **11** |
| NY Fed | 18 DAYS | **22 DAYS** | **16** |

Headers were updated pass to pass; the bodies never were. **An item that states its own deadline
twice, differently, is worse than one that states it once** — he cannot tell which to believe, so he
trusts neither and defers the page. **All countdowns are now computed once, from today.**

## ⚠ JPMC is the one date this pass could not re-confirm, and it is said plainly

JPMorganChase's own page states **no deadline at all.** 2026-09-18 exists only on the Yello/recsolu
form, which renders client-side (**529 bytes of shell**) and whose API returns **401**. The 09-10
pass read *"The registration deadline is Friday, September 18th"* off a render this pass could not
reproduce. **A client-side wall is an inconclusive fetch, not evidence the date moved (les-00003).**
The date stands as captured on 09-10 and is flagged as the weakest field on the page.

---

# ⚖️ THE EVERCORE DECISION IS CLOSED, AND THE REASON IT WAITED TWO PASSES DOES NOT SURVIVE INSPECTION

**Read CONFIRMED: Equities S&T (90) is key one. M&A New York Generalist (88) is key two.
Both packets are written, ATS-gated, cold-reviewed and revised.**

The 09-10 pass withheld them because *"writing three packets to spend two keys is padding."*

> **There was never a third packet.** The read already named exactly two. **Two packets for two keys
> is the arithmetic, not padding.** A strawman third blocked two real applications for two passes —
> on the highest-scoring role this board has ever carried. **The self-justifying deferral is the
> failure mode to watch for: it reads like discipline and behaves like drift.**

Both requisitions re-verified today, HTTP 200, unchanged: open 2026-09-09, close 2026-11-15,
*"graduation date between December 2028 and June 2029"* (**he graduates May 2029 — stated**),
*"maximum of two applications"*, *"will not be reviewed on a rolling basis"*, withdrawal
non-refundable. **Base salary stated on the ISI requisition: $115,000. None stated on the M&A one.**

**New from the posting and it reshaped the packet:** *"At the end of the summer, each intern will be
required to complete an in-depth stock pitch."* The Merck thesis and the Li Auto case are the only
two pitch artifacts he owns — **two, not a cadence** — and the packet now says so instead of
implying otherwise.

---

# 🔬 THE REVIEWER PASS CAUGHT TWO REAL FABRICATIONS AND ONE CONFLATION. ALL THREE SHIPPED IN THE FIRST DRAFT.

| Packet | What the cold reviewer blocked |
|---|---|
| **ISI S&T** | *"That is the part of this job I have already been doing **on a deadline**"* — fused the weekly Stillman Exchange **column** cadence onto **pitch** production to manufacture a frequency he does not have. Same equivalence appeared twice more, including *"every week for a year"*. |
| **M&A** | *"what the **add-backs** were doing"* — **"add-backs" appears nowhere in `content.py` or on the resume**, which lists exactly four diligence dimensions. It was the most banker-flavoured detail in the letter and the one thing he could not source. |
| **M&A** | *"**modelled** an oil and gas transaction"* — the resume says he **produced the M&A analysis** and **walked** the transaction. The three-statement model is **Li Auto's**. A one-word promotion in the answer most likely to be read back to him. |
| **M&A** | The packet staked its one-liner **and** its opening line on the posting's *"new business development"* — **which at a sell-side firm means originating mandates, not buy-side target screening.** Every banker knows the difference. Rewritten onto *due diligence* and *industry analysis*, which the posting also names. |

**All fixed in one revision pass. Also added from the review:** the Hall Street Fund leadership half
restored to the ISI bullet (the only evidence on the page for the posting's stated *"strong
interpersonal skills and ability to articulate ideas"*, and the first draft had cut it); Evercore
named in the M&A letter (the first draft never used the word); the restructuring franchise addressed;
chess and Tamil against the stated *"diverse interests"* qualification; a real structured
Exxon/Pioneer answer replacing a coaching note; and an explicit warning that **Auctus has never
signed or charged a client.**

## ⚠ One reviewer finding was a FALSE POSITIVE, and it was hunter's fault

The reviewer flagged the **$115,000** salary as unsourced. **It is on the live 2028 requisition** —
*"Expected Base Salary Range: $115,000 – $115,000"* — but hunter's posting-text extraction truncated
at the EEO paragraph, which sits immediately above it. **The reviewer was handed a lossy artifact and
returned a correct conclusion about the wrong input.**

> **This is the 09-10 lesson in a new costume.** That pass recorded: *"handing the reviewer the actual
> `content.py` blocks worked; a lossy hand-written fact list produced false positives."* **The fix was
> applied to the profile side and not to the posting side.** `hunter/postings/*.txt` are now extracted
> in full. **Pass the reviewer the real artifact — on both sides of the page.**

---

# 📌 RESUME DEFECT: THREE PACKETS CITED A BULLET THAT IS NOT ON THE ATTACHED PDF

**Verified in both the `.pdf` text layer and the `.docx` XML**, so it is a build outcome, not an
export artifact. The shipped `Lionel, Kenneth Resume - FINANCE.pdf` (built 2026-09-10) contains
**no Seton Hall Accounts Payable entry, no Primerica, and no Crowe/AuraFlow.**
**`make_all.finance()` builds all three by default** — `fit.py` dropped them silently to hold one
page, and nothing surfaced it.

**Three role files listed the Accounts Payable line as a tailored resume bullet while instructing him
to attach FINANCE:** Churchill (**live, slot 4**), NY Fed (**live, slot 5**), Houlihan Lokey.
**All three flagged in-place.** The fact is true and belongs in a letter; it is not a resume line,
and a screener reading a bullet that is not on the PDF in front of them reads a discrepancy.

> **The resume was NOT regenerated.** `bin/resume/README.md` forbids hand-editing the `.docx`, and
> changing the file he attaches to every finance application mid-cycle is a decision, not a fix.
> **Worth knowing before deciding: Primerica is the only quota-carrying, client-facing line he has,
> and it is missing from the variant that goes to sales-and-trading desks.**

---

# 🔎 SOURCING — 0 NET-NEW, AND THAT IS THE CORRECT OUTCOME

Sweep: **25 boards, 5,793 postings, 81 student-relevant, 0 net-new.** Nothing entered the board and
nothing should have. **103 role files, 41 open, 40 finished packets, 0 applications submitted.**

**No lane is empty** — among open roles: ai 4 · pe-vc 4 · s-and-t 18 · sales 3 · corp-dev 4 ·
founder-edge 3 · fit-other 3. **The constraint is not inventory and has not been for six passes.**

**Nothing killed this pass.** Nothing new entered, so nothing new failed the gate; the 8 prior kills
stand and were not re-litigated.

---

# 📊 BOARD

**103 role files · 13 dated qualifiers · 19 undated qualifiers · queue 5/5 · `--check` PASS ·
`cv_route` ok=43 missing=0 · overdue revisits 0 · drafts 39 pending / 0 approved**

| Status | Count |
|---|---|
| Live queue (dated, ≤5) | **5** |
| Deferred, dated, above the cap | 8 (**incl. both Evercore packets, now written**) |
| Undated qualifiers (≥70, unrankable) | **19** |
| `watch` | 45 |
| `killed` | 8 |
| `closed` | 7 |

**Applications submitted to date: 0.** Still the only number that matters. The board has now produced
**43 role files carrying a finished packet** against it — 39 of them exported to `drafts/` for review.

> **Two passes running, the binding constraint has been the board's own hygiene rather than its
> inventory.** 09-10: two dead queue slots and an invented employer rule. Today: a false-DEAD URL
> check on the only item closing, a deadline wrong by an hour, four items stating two countdowns
> each, three packets citing a resume line that is not on the resume, and the highest-scoring role on
> the board sitting packet-less behind an argument that does not hold. **None of that is a sourcing
> problem, and more sourcing would have made all of it worse.**

## Next pass — in priority order

1. **Fix both `sweep.py` resolver defects together.** The Greenhouse **false-MOVED** (dead req 302s
   to board root, returns 200) and today's **false-DEAD** (system resolver hijacked by the ISP).
   Same root cause class: the checker trusts a network answer it should corroborate. **Use a public
   resolver and treat a redirect to a board root or `?error=true` as DEAD.**
2. **Build the second surface for the 19 undated qualifiers.** Unchanged since 09-10 because it is a
   design problem, not a sourcing one. **A 91 and an 87 with finished packets have now been invisible
   for three passes** while 84s hold slots, purely for lack of a parseable date. A dated queue cannot
   rank them by construction.
3. **Prudential FIP still has no packet** and is the first dated item in when a slot frees. It is
   rolling, so early genuinely helps — unlike Evercore. `revisit: 2026-09-20`.
4. **Decide the FINANCE resume question.** Primerica, Seton Hall AP and Crowe are absent from the
   shipped variant. Regenerating is Kenneth's call; the packets are corrected either way.
5. **BMO Recruiter Insights (2026-09-24)** still returns *"The event has already ended"* for a future
   date. Needs a real browser render. **Not asserted either way.**
6. **Pass the reviewer the real artifact on BOTH sides** — profile blocks *and* full posting text.
   The 09-10 fix was applied to one side only and it cost a false positive today.

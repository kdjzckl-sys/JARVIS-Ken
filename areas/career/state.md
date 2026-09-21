---
area: career
owner: hunter
last_pass: 2026-09-21
last_verified: 2026-09-21
next_pass: 2026-09-22
board_status: live
roles_total: 116
queue_live: 5
queue_method: bin/career/queue_query.py (query, not hand-assembled) — --check PASS 2026-09-21, exit 0, now including the les-00007 decaying-duration scan
sweep_status: 2026-09-21 13:58 — 25 boards, 5,854 postings, 113 student-relevant, net-new 3 (all 3 killed on first read), URL drift 3 (1 false positive on a bot-wall surface, 1 real closure, 1 real closure), CV missing 0
---

# Career — opportunity board

Hunter owns openings. Extro owns people. `belfort` owns interview prep once something converts.

---

# 0. 🔻 THE ONLY NUMBER THAT MATTERS: **0 SUBMITTED**

**35 packets live · 35 pending review · 0 approved · 0 submitted · 12 passes.**

*(Was 37. It is 35 because **two of the missing packets belong to roles that died this week**, not because anything shipped.)*

**Churchill closes tomorrow, 2026-09-22.** That is not the published `endDate` — it is what
Workday's own countdown resolves to, read twice, two days apart. It needs **~20 minutes**, most of
which is creating a TIAA Workday account.

> **Nothing on this board is blocked on hunter.** Every queue item has a finished packet, a
> first-party verified deadline, a named resume whose ATS gate was **re-run this pass against that
> resume**, and pre-written short answers. **All five are blocked on one click each.**
>
> **Seven roles have now expired unactioned. Two of them died this week.**

**The 2026-09-20 pass did not run.** Every countdown in `apply-queue.md` was 48 hours stale when
this pass opened. **Re-verification, not sourcing, was the whole job — and it found two deaths, one
false alarm, and a gate that had never been run on the file Kenneth attaches.**

---

# 1. 🔴 TWO MORE ROLES DIED. BOTH HAD FINISHED PACKETS. NEITHER HAD A CLOSE DATE.

| Role | Score | Evidence |
|---|---|---|
| **Houlihan Lokey — Portfolio Valuation Research Intern (R3535)** | **87** | Detail record **403**; two siblings on the **same endpoint 200**; search for its req ID **`total: 0`** against controls returning **9** and **29** |
| **Optiver — Quantitative Intern, Summer 2027** | **80** | **Chicago and Austin both 404**, byte-identical; jobs index **200**; a sibling on the identical path shape **200** |

**Neither was demoted on a failed fetch.** `les-00003` forbids that, and it is the reason the
Future Founders 403 was correctly *held* on 09-19 and has now been vindicated (§4). What makes
these two conclusive is the **controls**: in both cases the endpoint, the tenant and the path shape
were proven to work on the same run, against sibling records that returned full JSON.

## The finding is not that they closed. It is *which* roles closed.

> ### Both were in the 20 undated qualifiers. Houlihan Lokey was the highest-scoring of them.
>
> Neither published a close date. A date-ordered queue cannot rank an undated role, so neither was
> ever surfaced, so neither was ever submitted. **"Build the second surface for the 20 undated
> qualifiers" has been on the next-pass list for seven consecutive passes.**
>
> **It has now cost an 87 and an 80.** That is no longer a visibility complaint — it is a measured
> loss, and it is the single highest-value unbuilt thing on this board. **A 91 (Quadrillion Labs),
> an 87 (PGIM Credit) and an 85 (Point72 coffee chats) are sitting in the same blind spot right
> now.**

**And Houlihan Lokey's replacement seats do not take his class year.** HL labels class year *in the
requisition title*: the live Summer 2027 campus set reads *"Summer 2027 Financial Analyst **(Class
of 2028)**"*. R3535's window (Dec 2027 – Jun 2029) was the only one containing his May 2029.
**Recorded so no pass re-sources the HL Campus board before ~August 2027.**

---

# 2. 🟢 THE AMEX 404 WAS A FALSE ALARM, AND THE CONTROLS ARE WHY WE KNOW

This was the drift line that mattered most: **a 404 on a requisition that was live two days ago is
the exact Prudential shape**, and Prudential turned out to be real. This one is not.

| Check | Result |
|---|---|
| Oracle CXS record for **26011904** | **HTTP 200**, `ExternalPostedEndDate: 2026-10-01T03:55Z` — **unchanged** |
| Amex's own search index, `keyword="Sophomore"` | **`TotalJobsCount: 1`** — and it **is** 26011904 |
| `apply_url` (eightfold) | 404 |
| **CONTROL** — sibling **26011907** on the same surface | **404**, byte-identical (3,541) |
| **CONTROL** — bare `/careers`, no pid | **404** (3,545) |
| **CONTROL** — nonsense pid | **404** (3,606) |

**Four URLs, four 404s, one of them a page that unquestionably exists.** The eightfold front end
does not serve a non-browser fetch at all.

> **Standing note so this is never re-litigated: `aexp.eightfold.ai` will always 404 to `sweep.py`.
> Verify Amex against the Oracle CXS record, never against the apply URL.**
>
> Note the contrast with Prudential, which is what makes this trustworthy rather than convenient:
> there, the search for the requisition returned `total: 0`. **Here it returns the requisition.**
> Same method, opposite answer.

**HELD. Closes 2026-09-30 11:55PM ET** (the Oracle date is stored UTC and lands 03:55 the next day —
do not "correct" it to 10-01).

---

# 3. 🔵 THE DEADLINE FIELD THIS BOARD HAS BEEN READING IS THE WRONG ONE

Churchill's Workday record publishes `endDate: 2026-09-23` and a countdown reading **"1 day left to
apply."** On 09-19 that same widget read **"3 days left."** Two readings, two days apart, on a
control that decrements daily — **both resolve to 2026-09-22.**

Then the same pattern appeared on a **second, independent tenant**: the NY Fed Corporate Group
requisition publishes `endDate: 2026-09-29` with **`timeLeftToApply: "7 days left"` = 09-28.**

| Tenant | `endDate` | countdown resolves to | gap |
|---|---|---|---|
| TIAA (Churchill) | 2026-09-23 | **2026-09-22** | −1 day |
| NY Fed (Corporate Group) | 2026-09-29 | **2026-09-28** | −1 day |

> ### New standing rule: where Workday publishes both, the countdown is the deadline and `endDate` is the ceiling.
> The board had been carrying "work to 09-22" on Churchill as a *caution*. **It is a date.** The
> error was conservative by one day and cost nothing here — but it is the same shape as the
> Prudential failure, where a published `endDate` was trusted as a date and the requisition vanished
> six days early.

**Four deadlines re-verified and HELD**, each on the source's own words: NY Fed **09-28** (fourth
convergent reading), Amex **09-30**, Point72 **10-01** (*"The deadline for registration is October 1,
2026"*, structurally corroborated by a published assignment date of October 2), Goldman **10-04**
(*"will close on Sunday, October 4 at 11:59pm ET"*, stated identically on the Avature project page
**and** the programme page).

---

# 4. ✅ THE FUTURE FOUNDERS 403 CLEARED — AND HOLDING IT OPEN WAS THE RIGHT CALL

`futurefounders.com/fellowship/` returned **HTTP 200** today. On 09-19 it returned 403 with a
domain-wide identical body, and the pass **refused to demote on it** under `les-00003`. This is the
payoff for that discipline, and it is worth naming because the same restraint was applied to two
roles today and produced the opposite verdict.

Verbatim, now first-party:

> *"Applications for the Fellowship are **currently closed**. Join our waitlist to be the first to
> know when **applications reopen in October 2026**."*
>
> *"Applications Open **October 2026** · Founder Interviews **January – February 2027** · Program
> Dates **March – November 2027** · Weekly Sessions Tuesdays 4pm CT · Retreats April & November 2027"*

The board's `estimated` "opens September 2026" **did not hold** and is now replaced by the
employer's own words. **Stays `watch`, score 63** — unchanged, and now better evidenced: a
**nine-month commitment, weekly on Tuesdays at 4:00pm CT, with two mandatory Chicago retreats**,
running through his sophomore spring, his summer internship and his junior fall.

**One silent-failure risk flagged, not fixed blind** (`les-00001`): `apply_url` points at
`/fellowship-interest/`, whose only form is captioned **"School Workshop Inquiry."** The waitlist
CTA lives on `/fellowship/`. Recorded for the October revisit.

---

# 5. 🧪 THE ATS GATE HAD NEVER BEEN RUN ON THE FILE KENNETH ATTACHES

This is the defect of the pass, and it was found on the item closing tomorrow.

**The Churchill packet carried two contradictory attach instructions on consecutive lines** — the
header said `BUYSIDE-SELLSIDE.pdf`, the next sentence issued a bare imperative naming FINANCE. Worse, the
`ats: "pass"` verdict it was quoting had been **measured on `FINANCE.pdf` on 2026-09-07**, before
`cv_route.py fix` re-pointed the role to BUYSIDE-SELLSIDE.

> ### 'ATS: PASS' in a packet is a claim about one specific PDF. When the PDF changes underneath it, the claim stops being about anything.
>
> **Nine open roles were in that state. Two were in the live queue.** `cv_route.py prose` could not
> see it — it only ever matched the `Resume - X.pdf` filename form and the `the X PDF` form, and
> the Churchill defect used neither.

**Both queue items re-gated today, against posting text retrieved this pass:**

| Role | Variant re-run | Result | Coverage |
|---|---|---|---|
| Churchill | **BUYSIDE-SELLSIDE** | all 5 hard checks green, **exit 0** | 13.3% |
| NY Fed | **S&T** | all 5 hard checks green, **exit 0** | **40.0%** |

**NY Fed's coverage rose to 40.0% on S&T** — evidence the FINANCE→S&T re-route was *correct*, not
merely different. No keyword was added to either resume; the misses are proper nouns and benefits
boilerplate, and coverage is a report, never an instruction.

## Three checks added so this is caught mechanically, not by grep

1. **`cv_route.py prose` now detects the bare imperative form** (`Attach FINANCE`). It **reports and
   deliberately does not auto-rewrite** it — the bare form lives inside a reasoning sentence, and a
   blind substitution turns it into a contradiction that still reads as fluent prose, which is worse
   than leaving it because it stops being visible.
2. **`cv_route.py ats` is new**: it flags every role whose stored `ats:` verdict names a different
   PDF than `cv_variant:` does. **6 remain** (was 9), none in the queue — listed in §8.
3. **`queue_query.py --check` now runs the `les-00007` decaying-duration scan.** Promised for three
   passes, three lines, done. **Verified against a deliberately corrupted copy of the queue**: it
   caught `"4 days left"` and `"TONIGHT"`, and the queue was restored. Not a no-op.

---

# 6. 🧱 14 ROLE FILES WERE NOT STRICT-YAML-PARSEABLE AND NOTHING NOTICED

A YAML scalar containing a colon-space is a mapping, not a string. So:

```
location: New York, NY (posting: "excited to work in our New York office")
```

is a **parse error no one ever sees**, because `queue_query.py` and `cv_route.py` both use a lenient
line-splitter. Anything reaching for `yaml.safe_load` raises, and in the usual `try/except` silently
skips the entire role.

**14 of 116 files were in that state — including the board's top-scoring role (Quadrillion Labs, 91)
and the Citi Markets S&T seat.** The board looked complete because every tool that reads it happens
to be lenient. **This is the same defect class as the JARVIS workflows bug**, where an unquoted `: `
in a `description:` field silently unregistered agents.

Fixed by `bin/career/yaml_quote_fix.py` (new, mechanical, `--write`-gated). **Proven lossless:
`queue_query.py --check` and `cv_route.py check` produce byte-identical output before and after.**
**0 strict-YAML failures remain.**

---

# 7. 🔍 THE SWEEP'S THREE NET-NEW ROWS — ALL THREE KILLED ON FIRST READ

The path-exists test ran before any scoring on all three; none was a re-surfaced kill, so
`sweep.py` defect 7 did not bite. **Three fetches, zero board additions, and that is the correct
outcome when the leads are genuinely bad.**

| Lead | Score | The posting's own words |
|---|---|---|
| **Figma — PhD Intern, Data Science (2027)** | **8** | *"**Currently pursuing a PhD** … with demonstrated experience conducting independent research (e.g. thesis or equivalent research milestone)"* |
| **Jane Street — Dean of Students, AMP** | **5** | *"NYC, **Full-Time: Experienced**"* |
| **Jane Street — Teaching Assistant, AMP** | **5** | *"NYC, **Full-Time: New Grad**"* |

**AMP is a programme Jane Street runs *for* high-school students; these two are the staff who run
it.** And **"New Grad" is a class-year statement in disguise** — the application form asks *"What
year did you graduate from high school?"*, a question for someone whose schooling is behind them.

**Recorded so no future pass re-sources them:** an *"Intern (2027)"* title at an AI company is not
evidence of a student seat — read the degree line. Same class of error as the Perplexity kill on
09-19, where *"Early Career"* fronted a role requiring 1+ years of professional experience.

## Bank of America: the render worked, the probe did not, and the control is why I know

**First real browser render of BofA's student surface** (a fetch has never been able to see it —
the page is 7,870 characters of client-rendered text). Result: `careers.bankofamerica.com/en-us/
students/programs` contains **no occurrence of "sophomore" at all**; it is organised by line of
business, not class year.

**But the job-search probe is INCONCLUSIVE and is recorded as such.** A query of
`?search=sophomore` returned *"0 relevant jobs"* — **and so did the control, `?search=summer
analyst`.** A control that returns zero proves the query parameter is wrong, not that the roles are
absent. **This is the Santander test failing where Santander passed it** (there, a control returned
105 results, which is what made the zero real).

**Next pass: type the term into the search box rather than passing `?search=`.** Do not record a
BofA absence on the current evidence. BofA stays in the needs-a-real-browser bucket alongside
Nomura.

---

# 8. 📊 BOARD

**116 role files · 35 `open` · 46 `watch` · 16 `killed` · 15 `closed` · 1 `applied` · 3 `unverified` ·
queue 5/5 · `queue_query --check` PASS exit 0 · `cv_route check` missing=0 · overdue revisits 0 ·
strict-YAML failures 0.**

| Status | Count | Δ today |
|---|---|---|
| Live queue (dated, ≤5) | **5** | — (same five; all re-verified) |
| `open` | **35** | **−2** (HL, Optiver → closed) |
| Deferred, dated, above cap | 4 | — |
| Undated qualifiers (≥70, unrankable) | **18** | **−2 — and both losses were deaths, not promotions** |
| `watch` | 46 | — |
| `killed` | **16** | **+3** (Figma, 2× Jane Street AMP) |
| `closed` | **15** | **+2** (Houlihan Lokey, Optiver) |
| `applied` | 1 | — (Jane Street Bridge, 2026-08-28) |

**Open roles by lane:** `s-and-t` 17 · `ai` 4 · `corp-dev` 3 · `pe-vc` 3 · `fit-other` 3 ·
`sales` 3 · **`founder-edge` 2.**

## Roles whose stored ATS verdict names a PDF they no longer attach (6, none in the queue)

`blackstone-bxpe-summer-analyst-2027` · `deutsche-bank-early-careers-info-session` ·
`moelis-discovery-and-ldp` · `pgim-credit-sophomore-externship-2027` ·
`pgim-real-estate-sophomore-externship-2027` · `sig-discovery-program`

**Re-run `ats_check.py` on each before it ships.** `cv_route.py ats` now lists them on demand.

## Why nothing was sourced, stated plainly

**Sourcing was deliberately near-zero and the 09-19 saturation judgment stands.** The sophomore
early-insight peer set remains ~saturated at 23 employers; the sweep surfaced three net-new rows
and all three were bad on first read. **The pass was spent on re-verification, and re-verification
is what produced every finding above.** Two deaths, one false alarm corrected, one 403 vindicated,
one gate hole closed, 14 silently-broken files repaired.

## The `drafts.py` "hunter owes these" list is wrong and should be ignored

`areas/career/drafts/README.md` lists **3 live roles with no packet** as debts. They score **65, 28
and 0.** ROLE-SPEC gates packets at **≥70**. **All three are correctly packet-less**, and a
generated index that reads "hunter owes these" about deliberately-skipped sub-threshold roles
manufactures work. Fix the wording in `drafts.py` or filter by score.

---

# 9. 🤝 REFERRAL PATHS — UNCHANGED, AND STILL NOT WARM

Cross-referenced for all five queue items. Matches exist at **Goldman** (`ashley-ye`, `aidan-kelly`,
`ingrid-tierens`), **Point72** (`reha-tutuncu`) and **NY Fed** (`jeff-garofano`,
`julian-gonzalez-murphy`). **Every one is `status: cold`, `entry: sourced`, no email, no recorded
touch, empty `last_touch`.**

**A sourced name is not a relationship.** No packet describes any of them as a referral path; each
application goes in cold and stands on its own.

**Zero new referral asks handed to extro, for the third consecutive pass.** The single outstanding
ask — `dorothy-lee.md`, Stillman Executive Mentorship — **has been overdue since 2026-09-02, now 19
days, and is still unactioned.** Extro's constraint is Kenneth's send action, not draft
availability. Adding a fourth ask to an unsent pile of 23+ would worsen the exact bottleneck this
board exists not to worsen.

---

# Next pass — in priority order

1. **Churchill closed last night. Confirm whether he submitted, and set `applied:` either way.**
   If it expired, that is the eighth unactioned expiry and the third this week.
2. **Build the second surface for the 18 undated qualifiers.** Eighth consecutive pass, and it has
   now cost an 87 and an 80 in seven days. **A 91, an 87 and an 85 are in the same blind spot.**
   This outranks everything else on this list.
3. **Start Blackstone's written half.** Pymetrics + digital interview cannot be done on the last
   evening, and a date-ordered queue will never surface it in time (closes 10-09).
4. **Re-run `ats_check.py` on the 6 roles in §8** before any of them ships.
5. **Re-probe Bank of America by typing into the search box.** The `?search=` parameter is proven
   not to work — the control returned zero.
6. **Poll Santander on 09-29.** Prior cycle opened that date; window is live now.
7. **Enumerate sophomore/junior requisition PAIRS** at PGIM, Point72, Citi and Stifel. Amex proved
   one exists and none of these has been checked for a second requisition ID (`les-00008`).
8. **Fix `sweep.py` defect 7** — read `status: killed` out of `roles/`. Didn't bite today.
9. **Retry `archive.org`** for Req1493623 — 429 rate-limited on 09-19, offline on 09-17.
10. **Ask Kenneth about Anthropic** (Claude Builder Club closed 09-15): did he submit? **Carried,
    unanswered, fourth pass.**
11. **Decide the `content.py` line 42 wording.** A cold reader read *"sold on a build fee plus a
    monthly retainer"* as a delivering book of business. Ships on ~30 packets. **Kenneth's call.**

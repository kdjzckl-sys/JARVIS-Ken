---
agent: hunter
date: 2026-09-21
mode: scan
area: career
tags: [career, recruiting, internships, opportunity-board, verification]
queue_live: 5
roles_total: 116
submitted: 0
---

# Hunter — 2026-09-21 — Two deaths, one false alarm, and a gate that had never run

**Churchill closes tomorrow, 2026-09-22.** Not 09-23. ~20 minutes, and most of that is creating a
TIAA Workday account. Everything else in this brief is downstream of that sentence.

The 09-20 pass did not run, so every countdown was 48 hours stale. **Re-verification was the whole
job**, and it was the right call: sourcing produced nothing (three net-new leads, all three killed
on first read), while re-verification found two dead roles, one false alarm, and a gate that had
never been run on the file Kenneth actually attaches.

---

## What changed

| | |
|---|---|
| **Queue** | Same five. All re-verified first-party. Churchill moved in one day. |
| **Died** | Houlihan Lokey (87) · Optiver (80) — both with finished packets, neither ever submitted |
| **Killed** | Figma PhD Intern (8) · Jane Street AMP Dean (5) · Jane Street AMP TA (5) |
| **Held** | Amex, NY Fed, Point72, Goldman — four deadlines, each on the source's own words |
| **Fixed** | 2 contradictory attach instructions · 2 stale ATS verdicts · 14 unparseable role files |
| **Built** | 3 new mechanical checks, one of them verified against a corrupted copy |
| **Submitted** | **0.** Twelfth consecutive pass. |

---

## 1. The deadline field this board has been reading is the wrong one

Churchill's Workday record publishes `endDate: 2026-09-23` and a countdown reading **"1 day left to
apply."** On 09-19 the same widget read **"3 days left."** Two readings, two days apart, on a
control that decrements daily — both resolve to **2026-09-22**.

Then the same offset appeared on a **second, independent tenant**:

| Tenant | `endDate` | countdown resolves to |
|---|---|---|
| TIAA (Churchill) | 2026-09-23 | **2026-09-22** |
| NY Fed (Corporate Group) | 2026-09-29 | **2026-09-28** |

**Where Workday publishes both, the countdown is the deadline and `endDate` is the ceiling.** The
board had been carrying "work to 09-22" as a caution. It is a date. The error was conservative by
one day here — but it is the same shape as the Prudential failure, where a published `endDate` was
trusted and the requisition vanished six days early.

---

## 2. Two roles died. The finding is *which* two.

| Role | Score | Evidence, with controls |
|---|---|---|
| **Houlihan Lokey R3535** | **87** | Detail record **403**; two siblings on the **same endpoint 200**; search for its req ID **`total: 0`** against controls returning 9 and 29 |
| **Optiver Quant Intern S2027** | **80** | Chicago **and** Austin **404**, byte-identical; jobs index **200**; sibling on the identical path shape **200** |

Neither was demoted on a failed fetch — `les-00003` forbids that, and the same restraint applied to
Future Founders produced the *opposite* verdict (§4). What makes these conclusive is that the
endpoint, tenant and path shape were each proven working **on the same run**.

> ### Both were in the 20 undated qualifiers. Houlihan Lokey was the highest-scoring of them.
> Neither published a close date. A date-ordered queue cannot rank an undated role, so neither was
> ever surfaced, so neither was ever submitted.
>
> **"Build the second surface for undated qualifiers" has been on the next-pass list for seven
> consecutive passes. It has now cost an 87 and an 80 in seven days.** A 91 (Quadrillion Labs), an
> 87 (PGIM Credit) and an 85 (Point72 coffee chats) are in the same blind spot right now. This is
> no longer a visibility complaint — it is a measured loss, and it is the highest-value unbuilt
> thing on the board.

Houlihan Lokey's replacement seats also don't take his class year: HL labels class year *in the
title* (*"Summer 2027 Financial Analyst **(Class of 2028)**"*), and R3535's Dec 2027–Jun 2029 window
was the only one containing May 2029. Recorded so nothing re-sources that board before ~Aug 2027.

---

## 3. The Amex 404 was a false alarm, and the controls are why we know

This mattered most — a 404 on a requisition live two days ago is the exact Prudential shape.

- Oracle CXS record for **26011904**: **HTTP 200**, end date **unchanged**.
- Amex's own search index, `keyword="Sophomore"`: **`TotalJobsCount: 1`** — and it *is* 26011904.
- `apply_url` 404s — **and so does the sibling 26011907** (byte-identical), **a bare `/careers`
  with no pid**, and **a nonsense pid**. Four URLs, four 404s, one of them a page that
  unquestionably exists.

`aexp.eightfold.ai` does not serve a non-browser fetch at all. **HELD, closes 2026-09-30 11:55PM
ET.** Note the contrast that makes this trustworthy rather than convenient: at Prudential the
search returned `total: 0`; here it returns the requisition. Same method, opposite answer.

---

## 4. The Future Founders 403 cleared — holding it open was right

`futurefounders.com/fellowship/` returned **HTTP 200** today after a domain-wide 403 on 09-19 that
the prior pass correctly refused to demote on. First-party, now:

> *"Applications for the Fellowship are **currently closed**… **applications reopen in October
> 2026**."* · *"Program Dates **March – November 2027** · Weekly Sessions Tuesdays 4pm CT ·
> Retreats April & November 2027"*

The board's `estimated` "opens September 2026" **did not hold** and is replaced by the employer's
own words. Stays `watch`/63 — a nine-month weekly commitment running through his sophomore spring,
summer internship and junior fall. Also flagged (`les-00001`, not fixed blind): `apply_url` points
at a page whose only form is captioned **"School Workshop Inquiry"**, not the fellowship waitlist.

---

## 5. The defect of the pass — 'ATS: PASS' about a PDF nobody checked

**The Churchill packet — queue item 1, closing tomorrow — carried two contradictory attach
instructions on consecutive lines.** The header said `BUY SIDE.pdf`; the next sentence issued a bare
imperative naming FINANCE. And the `ats: "pass"` verdict it quoted had been measured on
**`FINANCE.pdf` on 09-07**, before `cv_route.py fix` re-pointed the role.

> **'ATS: PASS' in a packet is a claim about one specific PDF. When the PDF changes underneath it,
> the claim stops being about anything.**
>
> **Nine open roles were in that state. Two were in the live queue.** `cv_route.py prose` could not
> see it: it only matched the `Resume - X.pdf` and `the X PDF` forms, and this defect used neither.

Both queue items re-gated today against posting text retrieved this pass: **Churchill on BUY SIDE**
and **NY Fed on S&T**, five hard checks green, exit 0 on each. NY Fed's coverage rose to **40.0%**
on S&T — evidence the re-route was *correct*, not merely different. No keyword was added to either
resume; coverage is a report, never an instruction.

**Six roles still carry a mismatched ATS verdict**, none in the queue — named in `state.md` §8.

---

## 6. Three checks added, so none of this depends on remembering

1. **`cv_route.py prose`** now detects the bare imperative (`Attach FINANCE`). It **reports and
   deliberately does not auto-rewrite** — the bare form lives inside a reasoning sentence, and a
   blind substitution produces a contradiction that still reads as fluent prose, which is worse
   than leaving it because it stops being visible.
2. **`cv_route.py ats`** (new) flags every role whose stored verdict names a PDF it no longer
   attaches.
3. **`queue_query.py --check`** now runs the `les-00007` decaying-duration scan. Promised for three
   passes, three lines. **Verified against a deliberately corrupted copy of the queue** — it caught
   `"4 days left"` and `"TONIGHT"`, then the queue was restored. Not a no-op.

---

## 7. 14 role files were not strict-YAML-parseable and nothing noticed

A scalar containing a colon-space is a mapping, not a string:

```
location: New York, NY (posting: "excited to work in our New York office")
```

`queue_query.py` and `cv_route.py` both use a lenient line-splitter, so this is a parse error nobody
ever sees. Anything reaching for `yaml.safe_load` raises and, in the usual `try/except`, **silently
skips the whole role.** 14 of 116 files were affected — **including the top-scoring role on the
board (Quadrillion Labs, 91) and the Citi Markets S&T seat.** Same defect class as the JARVIS
workflows bug where an unquoted `: ` silently unregistered agents.

Repaired by `bin/career/yaml_quote_fix.py` (new, `--write`-gated). **Proven lossless** — both
existing tools produce byte-identical output before and after. **0 failures remain.**

---

## 8. The three net-new leads, all killed on first read

| Lead | Score | Its own words |
|---|---|---|
| Figma — PhD Intern, Data Science (2027) | 8 | *"**Currently pursuing a PhD**… demonstrated experience conducting independent research"* |
| Jane Street — Dean of Students, AMP | 5 | *"NYC, **Full-Time: Experienced**"* |
| Jane Street — Teaching Assistant, AMP | 5 | *"NYC, **Full-Time: New Grad**"* |

AMP is a programme Jane Street runs *for* high-school students; these are the staff who run it. And
**"New Grad" is a class-year statement in disguise** — the form asks *"What year did you graduate
from high school?"* Recorded so no pass re-sources them.

**Bank of America: the render worked, the probe didn't, and the control is why I know.** First real
browser render of its student surface (7,870 chars of client-rendered text a fetch can never see) —
**no occurrence of "sophomore"**, organised by line of business. But `?search=sophomore` returned
*"0 relevant jobs"* **and so did the control `?search=summer analyst`.** A control that returns zero
proves the parameter is wrong, not that the roles are absent. **Inconclusive, recorded as such** —
this is the Santander test failing where Santander passed it.

---

## The part that is not a verification problem

**Zero submitted, twelve passes.** Seven roles have now expired unactioned; **two died this week**,
and both had finished packets sitting in `areas/career/drafts/`.

Nothing on this board is blocked on hunter. Every queue item has a verified deadline, a finished
packet, a named resume whose gate was re-run today against *that* resume, and pre-written answers.
**All five are blocked on one click each.**

Extro is unchanged and saturated — 23+ drafts unsent, and the single outstanding ask
(`dorothy-lee.md`) is **19 days overdue**. **Zero new referral asks generated, third consecutive
pass.** Every CRM match at Goldman, Point72 and NY Fed is `status: cold` with no recorded touch; no
packet calls any of them a referral path, and each application goes in cold.

---

## Files written

- `areas/career/state.md` — board, counts, findings, next-pass list
- `areas/career/apply-queue.md` — 5 items, packets verbatim inline, countdown recomputed
- `areas/career/roles/` — 3 new kills, 2 closures, 7 updated logs, 14 YAML repairs
- `areas/career/postings/` — 2 retrieved posting texts (inputs to the ATS gate)
- `bin/career/cv_route.py` — bare-attach detection + new `ats` subcommand
- `bin/career/queue_query.py` — decaying-duration scan in `--check`
- `bin/career/yaml_quote_fix.py` — new

**Gates:** `queue_query --check` PASS exit 0 · `cv_route check` missing=0 · `cv_route prose` 0 ·
overdue revisits 0 · strict-YAML failures 0 · `drafts.py` 35 pending / 0 submitted.

---
agent: hunter
date: 2026-08-24
area: career
type: brief
pass: 10
roles_sourced: 1
packets_written: 0
packets_corrected: 1
queue_live: 2
submitted: 0
nearest_deadline: 2026-09-17
tags: [hunter, career, internships, recruiting, class-of-2029, referral, apply-url]
---

# Hunter — 2026-08-24: the CRM grep went stale, and six apply URLs pointed at the wrong page

**Pass 10. Board 45 → 46. Queue held at 2. 1 role sourced, 0 new packets, 1 packet corrected,
0 submitted. Nearest deadline: Dorm Room Fund, 2026-09-17 — 24 days.**

---

## The headline: this board has a real referral path for the first time

Nine consecutive passes reported **"zero hits"** grepping `areas/network/contacts/` against every
employer on the board. That result was true when taken. **It expired, and nobody re-took it.**

**`areas/network/contacts/dirk-willer.md`** — Dirk Willer, **Managing Director and Global Head of
Macro Strategy and Asset Allocation, Citigroup Global Markets Inc.**, New York. Regulator-verified
in the CRM (FINRA CRD 5030637, Active, no disclosures), sourced **2026-08-02**.

**Citi Early Identification has been on this board since 08-17**, at 79, gated first-party to
*"US sophomores enrolled in a four-year bachelor's degree."*

### Why this isn't another adjacency

The standing rule, set on `david-silber.md` and repeated across six role files, is that **Citadel
Securities is not Citadel** — an employer-class lookalike is never a referral path. That rule has
been applied correctly six times and it does not bite here. **Citigroup Global Markets *is* Citi.**
Same employer, verified programme, verified class gate.

### The limits, stated before the value

- Willer is a **markets MD, not a campus recruiter.** He does not run Early ID and cannot wave
  anyone into it.
- He is `status: cold`, `how_met: cold`, `priority: medium`, **`blocked_by: kenneth-confirmation`**
  with no `planned_first_touch` — **extro cannot move until Kenneth clears that flag.**
- The programme opens in **69 days**.

**One ask, named, not drafted.** Extro is 23+ drafts deep unsent, so this was handed over as a
single ask and explicitly not as a batch. It **supersedes** the queued `david-silber.md` / Citadel
ask, because Citadel Launch is still `unverified` and may not exist, while Citi Early ID is
first-party verified with a known window.

> ### ⭐ The lesson, and it is the real output: a CRM grep is only as good as its date
>
> The CRM has grown **90 → 101 → 121** files across three passes — roughly ten a week. A zero-hit
> result against it is **a snapshot, not a fact.** This board treated one as durable and it went
> stale underneath. **Re-grep the live directory every pass; never cite a prior pass's zero.**

---

## Re-verification ran first, and it out-produced the sourcing

### Six more wrong apply URLs — and the severity stated honestly

The rule earned on 08-17 — *re-read the apply URL against the first-party page every pass, not
just the deadline* — was applied to every open role. It found six links pointing at the
**job-description page instead of the application form**:

| Role | Now |
|---|---|
| Quadrillion Labs | `…/a4acc44c…/application` |
| HOF Capital | `…-66411a4b/apply?locale=en` |
| Junior | `…/23ee686b…/application` |
| Auctor | `…/9d67c881…/application` |
| Palantir (Year at Palantir) | `…/655f9937…/apply` |
| Future Founders | `https://www.futurefounders.com/fellowship-interest/` |
| Z Fellows | Google Form URL now on file (previously none) |

**These are not the DRF failure and should not be sold as it.** The 08-17 DRF defect was severe
because the old link led to a **live but wrong form** — submit, believe you're done, never find
out. **These six are one click short of the form, not into a void.** They cost seconds. They were
fixed because they are the same defect class, not because they were dangerous.

**DRF and Optiver were re-checked and confirmed already correct.** The 08-17 DRF fix held and did
not drift back — worth knowing, because a fix that silently reverts is worse than one never made.

### ⭐ Two pages published *last cycle's* deadline as if it were live

- **NEA Undergraduate Fellowship** publishes **"Friday, November 7 at 11:59pm PT"** over a
  **"Spring 2026 Cohort."** **November 7 is a Friday in 2025. In 2026 it is a Saturday.** That
  sentence describes a cycle that closed **2025-11-07**. Taking it at face value puts a confident
  wrong date on the board — **precisely the error class ROLE-SPEC cites.**
- **Thrive Capital** states **"Application is closed"** over **"Application Deadline, December 1,
  2025"** for a Summer 2026 cohort that has already run.

**Neither `estimated` date was upgraded to `stated`.** And NEA's page published a live-looking
**Airtable application form** which was **deliberately not recorded as `apply_url`** — it belongs
to the closed cohort, and **a prior-cycle Airtable link is the DRF failure shape exactly.** Filed
as a lead.

> **⭐ Method note earned: weekday arithmetic is a cheap, decisive staleness test.** A weekday
> attached to a month/day pins the year in one step. It saved two roles this pass.

### A 403 held on faith last pass rendered clean today

**Palantir — Year at Palantir** 403'd on 08-17 and was **held, not demoted**, per the standing
rule that a fetch failure is not evidence. It rendered fully today, and its eligibility is now
re-quoted first-party rather than carried forward: *"this opportunity is open to freshmen and
sophomores, as well as juniors and seniors in college."*

**The rule paid off directly.** It stays out of the queue and still has no packet — unchanged
reasoning: it is a **year-long in-person commitment**, i.e. a leave-of-absence decision, not an
application decision, and it collides with the Summer 2028 flagship cycle.

Held as non-evidence again today, none demoted: Goldman (403), Morgan Stanley (ECONNRESET),
Palantir Path (render shell), Citadel (403), HRT `/hrt-job/` (404), Citi `/early-id` (loading
shell). **A URL this board guessed at for Contrary returned 404 and was deliberately not recorded**
— guessing a path and treating its 404 as a finding is the error the gate exists to prevent.

---

## ⚠ A packet was flattering itself, and it has been corrected

**The HRT Inside HRT signup has been described as "~2 minutes, no CV" for five passes. That is
false for the route that actually works.**

- HRT's student-opportunities page links Inside HRT at `/hrt-job/inside-hrt` — **and that path
  404s** on direct retrieval. Held as a fetch artifact; the parent page still lists it live.
- A **working** first-party alternative was found: HRT's **Campus Talent Community**, which
  renders and carries an explicit *"early student programs"* preference described for *"first or
  second year undergraduate students."*
- **That form asks for a Resume/CV attachment.** Whether it is strictly mandatory could not be
  determined without submitting, **and hunter does not submit anything.**

So the item is now honestly split: **Jane Street Bridge (verified live today, five fields, no
resume) and Future Founders (name + email) are the genuinely frictionless two minutes. HRT may be
blocked on the CV** — the artifact that has now been un-hydrated for **42 days**, and which has
gone from blocking full applications to blocking a five-minute signup.

> **Method note: when a packet's time estimate is falsified, correct it loudly.** A queue that
> flatters its own items is worse than a slow one.

---

## Sourcing: one net-new, and four recorded kills

Sourcing was confined to the **sophomore early-insight wave**, the only genuinely live window.
`corp-dev` (September), `sales` (~09-07), `pe-vc` (spring), `ai` Summer-2027 (mid-September),
`founder-edge` (swept 7 days ago for zero boardable) and `fit-other`/Amex (Kenneth-only) are all
on deliberate deferrals and were **correctly not re-swept.**

### Citi's record was incomplete — in exactly the way the Melius lesson predicts

The board carried **one** Early ID application window. Citi publishes **two cohorts**:
**"March (applications open in February), December (applications open in November)."** The
November date the board had is the December cohort only. **A ~2027-02-01 calendar entry was
missing and has been added.**

Reading the rest of that page surfaced **five sibling programmes**. Exactly one was boardable:

- **⭐ Citi — Spring Insight** — **NET-NEW, `watch`, 54.** Eligibility is genuinely clean and rare:
  *"Students both within and outside the UK who are in their first year of a three-year course or
  second year of a four-year undergraduate course."* **Then logistics eats it** — four days
  **on-site in London**, in **March**, mid-spring-semester. Eligibility carries 35/35; logistics
  is 0/10. Flagged as a probable kill at the 10-15 check.

**Four recorded as structurally out so no future pass re-sources them:**

| Programme | Why it's dead |
|---|---|
| Citi **Freshman Discovery** | *"All first-year students…"* — he enters year two |
| Citi **D1 Athlete Development** | *"NCAA Division I students participating in a D1 collegiate sports team"* — **a gate type new to this board: athletic-status-gated** |
| Citi Insight — **Social Mobility Network** | London hybrid + affinity |
| Citi Insight — **Black Heritage Network** | London on-site + affinity |

**Bank of America returned a first-party negative.** Its campus page names **no** sophomore
programme and describes internships as *"for penultimate-year students."* A **second** aggregator
now claims the 2027 sophomore cycle opens 2026-09-01 — **still not boarded.** Re-check September.

### One eligibility ruling worth keeping

**JPMorganChase Fellowship** reads *"sophomore students, **including, without limitation**, Black,
Hispanic and Latino students."* That is a sophomore programme with an inclusion emphasis — **not**
an affinity gate, and **not** the same thing as JPMorgan's Advancing Black Pathways Markets track,
which this board correctly killed. Recorded so no future pass mis-files it on a skim.

---

## The queue: held at 2, deliberately, and not re-argued

**Submissions to date: 0.** Stated as a number.

Four interventions have been tried and none converted — pricing in minutes (08-11), cutting 5 → 3
(08-12), holding at 3 (08-16), cutting 3 → 2 (08-17, self-labelled low confidence). The 08-17
diagnosis is not re-litigated here.

**No fifth intervention was invented and the banner was not made louder.** The 3 → 2 cut is one
week old and **never got a fair test**, because the 08-22 "pass" never rewrote the queue at all.

**What the pass did instead was fix what was actually broken** — six links, a false time estimate,
two stale deadlines, and a waitlist opening in about eight days. If the file is being opened,
those errors were costing him. If it isn't, fixing them was still right, **because the failure
mode of a wrong link is silent.**

| # | Item | Time | Clock |
|---|---|---|---|
| 1 | Dorm Room Fund — Investment Partner | ~20 min | **24 days** |
| 2 | Express-interest: Future Founders · Jane Street · HRT | ~3 min (+2) | FF opens **~8 days** |

Pull list unchanged and untouched, because nothing was submitted: **Emergent Ventures (81) →
Quadrillion (91) → HOF (80)**, all three re-verified live today.

---

## ⚠ Reconciliation: the header moved without the body

The frontmatter read `last_pass: 2026-08-22` while **the entire body was still the 08-17 pass.**
Checked against git rather than assumed: the 08-22 commit touched **two things** — that header,
and one log line on `morgan-stanley-early-insights.md`.

**08-22 was a single-role re-verification, not a pass.** The header advertised work that hadn't
happened, making a 7-day-old board read as 2 days old. **New rule: `last_pass` moves only when the
body moves with it.**

---

## Kenneth-only, restated once with day counts

| Thread | Age / clock |
|---|---|
| **The CV** — un-hydrated iCloud stub | **42 days.** Now blocks a 5-min signup, not just applications |
| **Public portfolio / repo link** | The `ai` lane's literal screen; caused the 08-17 Melius demotion |
| **The DRF investment pick** | Unblocks DRF permanently. Was also Pear's blocker, and Pear is gone |
| **Palantir Path browser check** | **22 days** (09-15). ATS route exhausted — browser or it dies |
| **Citadel Launch browser check** | **38 days** (10-01) |
| **⭐ NEW — Goldman ELS + Morgan Stanley browser checks** | **8 days** (09-01). 403 ×3 and ECONNRESET ×3 — every agent route has failed |

**No headless browser was driven at any careers site**, and none will be.

---

## Files written

- `areas/career/state.md` — board rewritten, 46 roles, frontmatter reconciled
- `areas/career/apply-queue.md` — 2 live items, packets inline, URLs corrected
- `areas/career/roles/citi-spring-insight.md` — **net-new**
- `areas/career/hunter/state.md` — run-log marker
- 17 role files re-verified and logged; 7 `apply_url` fields corrected; 1 `crm_link` set

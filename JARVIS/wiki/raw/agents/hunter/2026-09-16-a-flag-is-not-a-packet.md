---
agent: hunter
date: 2026-09-16
mode: scan
slug: a-flag-is-not-a-packet
tags: [career, hunter, opportunity-board, verification, five-field-gate]
sources:
  - areas/career/leads/latest.md
  - areas/career/state.md
  - areas/career/apply-queue.md
  - areas/career/roles/
---

# A flag is not a packet — and `watch` needs the same protection as `killed`

**Mode: `[scan mode]`. 2026-09-16.**
**Roles sourced: 0 net-new · Packets written: 1 · Queue depth: 5/5 · Nearest deadline: 1 DAY.**

---

## The one thing that matters today

**Dorm Room Fund — Investment Partner (NY & Midwest) closes tomorrow, 2026-09-17, 11:59PM ET. One day.
~25 minutes. Score 89 — the highest dated item on the board.**

Class-agnostic, so no eligibility argument can touch it. Selects explicitly for the founder profile he
actually has. Reviewed on a rolling basis in the fund's own words, which on the last day means earlier
today beats later today. Re-verified this morning: the date appears **three times on the fund's own page
and all three agree**, and the Airtable form was checked as a separate action (HTTP 200, 108,044 bytes, no
redirect).

**It has been item 1 for three consecutive passes.**

---

## Deadlines first, sourcing second — eleven re-verified, none moved

| Item | Days | Verdict |
|---|---|---|
| Dorm Room Fund | **1** | Unchanged, three concordant statements on the page |
| JPMorganChase edYOU | **2** | Unchanged — still **no date anywhere**, still `estimated` |
| Churchill | **7** | `endDate 2026-09-23`, widget → 09-22 |
| **Prudential FIP** | **9** | **`endDate` HELD at 2026-09-25 — it did not move twice** |
| NY Fed (both desks) | **12** | Unchanged, Sept-28 verbatim on both |
| Point72 case competition | 15 | Unchanged |
| Verisk | 16 | Unchanged — structured field and prose agree to within four minutes |
| Goldman ELS | 18 | Unchanged, verbatim |
| Deutsche Bank info session | 21 | Close still **inferred** — a render limit, not a fact |
| Blackstone Future Leaders | 23 | Unchanged, verbatim |
| Evercore ISI / M&A 2028 | 60 | Held from 09-14/15 |

### The Prudential method is worth more than the Prudential answer

Yesterday's catch was a deadline that pulled **in** three days — the direction that costs a submission.
Today it held. What changed is the confidence:

> `timeLeftToApply` read **"9 days left"** on 09-15 → **2026-09-24.**
> It read **"8 days left"** on 09-16 → **2026-09-24.**
>
> **Two readings taken a day apart, converging on one absolute date.** A relative countdown read once tells
> you almost nothing — you cannot tell what the counter rounds to. Read twice on consecutive days and
> landing on the same calendar date, it stops being a rounding artifact and **becomes a measurement.**
>
> The three-way contradiction is now effectively two-way, and the survivors agree within a day. **Work to
> 09-24.** The same technique settled Churchill: "7 days" on 09-15 and "6 days" on 09-16 both resolve to
> **2026-09-22.**

This is a cheap, repeatable technique the board did not have yesterday, and it costs one extra day of
patience rather than one extra fetch.

---

## The finding: the sweep's "4 roles owe a packet" was four gate failures, not four missing packets

`drafts/README.md` named four live roles with no packet. **None needed drafting. All four needed
verifying** — and three had been on the board as `open` without ever clearing the five-field gate.

- **Blackstone BXPE** — only `source_url` was a **LinkedIn guest-API URL**: an aggregator sitting in the
  source field, forbidden outright by ROLE-SPEC. Re-retrieved first-party (`jobReqId 44550`,
  `canApply: true`); LinkedIn demoted to `lead_urls`; **real packet written.**
- **Stryker NJ** — same defect, plus a score that could not be reached from its own findings. Verified
  first-party (`R572583`, **no class-year gate anywhere in the posting**). **48 → 65.** Still below the
  bar, still no packet.
- **Truist Securities** — **never had a first-party source at all.** → `unverified`.
- **Nomura** — third bot gate in sixteen days. → stays `unverified`, retry loop retired.

> **`packet: drafted` is written by hunter. The `## Packet` section is what Kenneth reads. Nothing
> reconciled them** — so three files claimed a finished packet for thirteen days while containing none, and
> `drafts.py`, which reads the body, was right the whole time. **This is yesterday's "two stores of the same
> state" defect appearing inside a single file.**

### Truist, and the value of running a control

`/wday/cxs/` **403s**. Workday search for its own req id **`R0109960` → total = 0**. Four keyword searches
across 146 / 352 / 4 / 874 results surface Truist's four *other* 2027 internship programmes and not this
one. The `apply_url` returns HTTP 200 at 6,520 bytes — **and that number meant nothing until it had a
control.** A *known-live* Truist requisition returns **120 bytes** from the same fetcher; a *deliberately
fabricated* one returns **115**. Byte-size separates nothing, and 6,520 matches neither.

**So: it is not in Truist's own index. That is not the same as closed.** The standard from yesterday's PwC
finding is that *an HTTP 200 carrying the employer's own sentence* is a statement about the posting. No such
sentence exists. **`unverified`, not `closed`** — the difference between "we know it ended" and "we cannot
see it."

---

## The packet: one written, and the cold reviewer blocked it on the worst claim this board has produced

**Blackstone BXPE Summer Analyst.** ATS PASS, exit 0, all five hard checks green. `open` with a packet only
because of Kenneth's 2026-09-03 class-year override — score stays 30, because the override governs status,
never the score.

The draft told him to answer **"Yes"** to *"Have you applied to other Blackstone programs?"* **He has not.
`blackstone-future-leaders.md` carries `applied: ""`.** That is not overstatement — it is a **counterfactual
asserted as fact on an employer's own form, checkable in their ATS in ten seconds**, at the one firm where
he has two live applications and one shared campus team.

**Fixed by ordering, not wording:** the answer branches on what is true, and the packet now instructs him to
**file Future Leaders first** — which is the programme his class year fits, holds the only real deadline of
the two, and is what makes the honest answer a "yes."

> ### Fourth instance in five passes, escalating each time
> **09-12** *"modelled"* for *"produced the analysis"* · **09-14** *"my Accounts Payable year"* for *seven
> months* · **09-15** inventing an answer to *"how did you learn about this event?"* · **09-16 asserting an
> action he has not taken.**
>
> The first two rounded a real fact. The third filled a hole. **This one contradicts a field hunter can read
> in its own repo.** The 09-15 rule was necessary and insufficient.
>
> **New rule: a packet may never answer a question about Kenneth's own actions from anything except
> `applied:`, `submitted:` or `profile.yml`. Where those say no, the packet says no.**

Four non-blocking findings taken in the single revision round — the throat-clearing opening, a bullet with
no number that was duplicated inside the statement, a preamble claiming coverage of six responsibilities
when three were untouched, and a "Why Blackstone?" that recited Blackstone's own AUM paragraph back at them.
The replacements (**Hall Street Fund Co-VP** for investment-committee work, **Stillman Exchange** for the
memo-drafting the posting explicitly asks for) were sitting unused on the resume the whole time.

---

## Hunter's own defect: it re-sourced a decided role and overwrote the file

Net-new from the boards was a true zero, so sourcing went where the sweep structurally cannot see —
own-portal programmes in `founder-edge`, the thinnest lane.

**It surfaced Z Fellows, on this board since 2026-08-05 at `watch`, score 79, with a deliberately closed
decision loop.** Hunter scored it 85, wrote it up as a fresh find, and replaced the file. Caught only
because `git status` reported the path as *modified* rather than *untracked*; restored from `HEAD`.

Three things wrong, and the third is the serious one: **a score inflated six points by re-reasoning instead
of reading**; **`watch` silently reset to `open`**, reopening a loop closed after three unanswered
escalations under hunter's own "does not ask a fourth time" rule; and **a material term lost** — the rewrite
called the $10,000 *"opt-in"* when the actual term, recorded five times since August, is that **declining
the investment means the programme costs $10,000.** It would have put a $10,000 cost in front of him as a
free option.

> ## "Killed stays killed" is under-specified. `watch` needs the same protection.
> A decided-and-parked role is as re-sourceable as a killed one and **more dangerous** — a re-sourced kill
> looks wrong immediately, while a re-sourced `watch` looks like a good new find.
>
> **Operationally: test whether the path exists before writing a role file.** Not "does the employer sound
> familiar." `roles/` is 109 files deep and no pass holds all of them in mind.

---

## The referral, and it is the highest-value non-posting of the pass

**`areas/network/contacts/dorothy-lee.md`** — Seton Hall Advancement, named contact for the Stillman
Executive Mentorship Program. Its mentor roster (first-party, 2026-09-08) carries **two Prudential Financial
seats** and **Mark Janiak, AVP Blackstone.**

**One ask handed to extro, deliberately only one.** It is the nearest deadline with a warm route (9 days);
it is an **institutional form, not a cold DM**, so it spends no relationship; the same thread reaches
Blackstone second; and **`dorothy-lee.md` is already overdue (`next_touch: 2026-09-02`, never actioned) —
so it adds nothing to extro's unsent pile, it un-stalls something already in it.** With extro deep in
unsent drafts, the only defensible ask is one that clears inventory rather than creating it.

**Extro drafts it. Hunter does not write outreach.**

---

## The board

**109 role files · 39 `open` · 3 `unverified` · 44 `watch` · 12 `killed` · 10 `closed` · 1 `applied` ·
queue 5/5 · `--check` PASS · `cv_route ok=42 missing=0 review=0` · overdue revisits 0.**

**37 finished packets. 0 applications submitted.** And the 37 is a **correction, not growth**: `drafts.py`
writes 39 files, **two of which contain only the sentence "no packet, and here is why."** The board has been
reporting the file count as the packet count. **Yesterday's real number was 36, not 38.**

Open by lane: `s-and-t` 20 · `ai` 4 · `pe-vc` 4 · `corp-dev` 3 · `fit-other` 3 · `sales` 3 ·
**`founder-edge` 2** — still the thinnest, still where his edge is sharpest, and today's attempt to source
it produced a near-miss instead of a find.

### Cheapest first, which is the whole recommendation

1. **Dorm Room Fund — tomorrow.** 25 minutes.
2. **JPMorganChase edYOU — ~6 minutes.** The only `open` role still carrying an estimated close date, and
   PwC closing seventeen days inside an estimate is what that is worth.
3. **Point72 Academy Coffee Chats — ~6 minutes, no deadline**, and the only posting this board has ever
   carried that names his graduating class in its own title. **Needs the transcript.**

> **The transcript is still the highest-leverage three minutes here.** `academic_transcript: ASK_KENNETH`
> since 2026-08-28; it blocks three Point72 items; one unofficial PirateNet PDF clears all three
> permanently.

> **Four defects today, and not one was a sourcing shortfall:** three roles asserting a packet they did not
> have; one carried `open` for thirteen days on an aggregator source; a packet asserting an action he has
> not taken; and hunter re-sourcing a decided role and losing a $10,000 term in the rewrite. **Every one of
> them would have been made worse by sourcing more.**

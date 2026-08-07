---
type: agent-brief
agent: hunter
date: 2026-08-07
mode: scan
area: career
sourced: 4
packets: 1
queue_live: 5
kills: 1
tags: [hunter, career, internships, recruiting, opportunity-board]
---

# Hunter — daily opportunity pass, 2026-08-07

**[scan mode]** · Board 17 → 21 roles · Queue 4 → **5 (cap full)** · 0 submitted

---

## The three things that matter

1. **Pear VC Fellows closes Sunday 2026-08-09 — 2 days.** Re-verified first-party for the
   third consecutive pass, unchanged, application still open. Complete packet is inline in
   `areas/career/apply-queue.md`, ~15 minutes.
2. **Dorm Room Fund — Investment Partner is the find of the pass, and it took the top of the
   score table at 89.** First Round Capital's student-run venture fund. Deadline
   **2026-09-11** (35 days) for the New York & Midwest chapter, quoted verbatim, **rolling
   review**, no class-year floor. Full packet written.
3. **Battery Ventures Fellowship is killed** — not for fit, for **unverifiability after three
   passes.** That's a new kill type and it's now a standing rule.

---

## (A) Re-verification — ran first, before any sourcing

| Role | Result |
|---|---|
| **Pear VC Fellows** | ✅ Unchanged. *"The deadline for our 2026-2027 Fellow cohort is Sunday, August 9th."* Application open. **2 days.** |
| **Junior — SWE Intern Fall 2026** | ✅ Re-quoted verbatim via Junior's own Ashby posting API. Still on the board, eligibility unchanged, **$40/hr** unchanged, still no deadline. |
| **Z Fellows** | ✅ Unchanged. *"no deadline to submit an application"*, $10k at a $1B cap, *"You can be based anywhere."* |
| **Optiver — Quantitative Intern (S2027)** | ⚠️ Posting **live**, title and department intact — **but today's fetch returned navigation only.** The eligibility band and salary were **not re-quoted today**; they are carried forward from 08-05 and labelled as such in the role file and the queue. |
| **OpenAI — Undergraduate Campus Leads** | ❌ **403 for the third time.** Cloudflare anti-bot, not a dead page. Stays `unverified`, stays out of the queue. **Now 3 days to close.** |
| **Contrary — Venture Partner** | 🔄 **Upgraded.** `contrary.com/vp-apply` now **307-redirects** to Contrary's own applications subdomain — the route is wired, not archived. Portal is JS-rendered and blank to fetchers. Became a manual browser check. |
| **Goldman Sachs — Emerging Leaders Series** | ✅ Unchanged. *"Applications will open in the fall 2026."* Still the highest-value item on the board and still not actionable. |
| **Battery Ventures — Fellowship** | ☠️ **Killed.** `battery.com/fellows` 404s. Third pass, zero first-party evidence. |

**The Optiver note is the one worth reading twice.** A re-verification pass that silently
reuses old text while presenting itself as current is precisely the failure this discipline
exists to prevent. The posting is confirmed live; the eligibility *text* is 2 days old and
labelled.

---

## (B) Sourcing — 4 net-new, weighted to the empty lanes

### Dorm Room Fund — Investment Partner · **score 89 · OPEN · closes 2026-09-11**

`areas/career/roles/dorm-room-fund-investment-partner.md`

Verified first-party at **`join.dormroomfund.com`**. Deadline *"September 11, 11:59PM ET"*
for the **New York & Midwest** team — his chapter. Rolling review, so the deadline is a
backstop and **applying early is strictly better** (unlike Optiver, no cool-off penalty).

Eligibility verbatim: *"enrolled or on a gap from a full-time university program: college,
MBA, PhD, JD, masters', MD."* **No class-year language anywhere**, and **recent graduates are
ineligible.**

Honest caveat carried into the packet: **10–15 hrs/week**, heavier than Pear, on top of a full
sophomore courseload plus Auctus plus Alt. Ego's beta. Applying is cheap; accepting is a real
decision, and it's his.

### Three new watch items — all honestly negative

- **Kleiner Perkins Fellows** (55) — first-party: *"Applications are now closed. Stay tuned for
  more information about applying next year."* Calendar entry, revisit 2026-10-01.
- **8VC Fellowship** (50) — first-party: closed for both Engineering and Design. Deadline, term
  dates, location and compensation are **all unpublished; none inferred.** Revisit 2026-11-01.
- **Underscore VC — Venture Fellow** (45) — **not actionable.** Boston on-site, unpaid base
  (carry only if you champion an investment), and the page advertises a *"2025-2026 academic
  year"* cohort while stating *"Apply by 9/25"* — those cannot both be current in August 2026,
  so the date is recorded `estimated`. **Strictly dominated by DRF**: same role shape, his
  region, clean deadline.

### Checked and deliberately NOT entered

Recorded in `state.md` so no future pass re-sources them: **Neo Scholars** (cycle passed + CS
major required), **Campus Founders Fund Scout** (real and open to 08-31, but Mountain West
regional), **Lightspeed Scout** (operators and angels, not students), **Soma Fellows** (a
founder grant, not a scout seat).

### The two lanes that produced nothing, and why that's a finding

- **`ai` — zero net-new, third consecutive thin sweep.** Nearly every "Fall 2026" AI internship
  requires graduation by mid-2027 or has closed. **This is structural, not a search failure.**
  Standing implication now firm: in the AI lane, stop searching "internship" cycles and pursue
  class-agnostic rolling startup roles. Junior was found that way and remains the only hit.
- **`sales` — zero net-new, second consecutive sweep with no first-party posting at all.**
  Every query routed to Indeed / ZipRecruiter / Built In aggregations with no employer page
  behind them. **Moving this lane to a monthly check**, and shifting the method from keyword
  search to named NJ/NY employers with part-time-eligible BDR *rep* seats.

`corp-dev` was not swept — both tracked items are class-year blocked until 2027 and there is
nothing to sweep.

---

## (C) The queue — 5 of 5, filled on merit

| # | Role | Close | Time to submit |
|---|---|---|---|
| 1 | **Pear VC — Pear Fellows** | **2026-08-09 · 2 DAYS** | ~15 min |
| 2 | **Dorm Room Fund — Investment Partner** *(new)* | **2026-09-11 · 35 days** | ~20 min |
| 3 | Jane Street — Bridge (signup, not an application) | none | ~2 min |
| 4 | Optiver — Quantitative Intern (S2027) | rolling | ~10 min *(prep the OA first)* |
| 5 | Junior — SWE Intern, Fall 2026 | rolling | ~12 min |

**Deferred and named, not silently skipped:** **Z Fellows** (79, open, rolling) was slated for
first promotion when a slot freed. The slot freed and **DRF took it** — a rolling role loses to
a clocked role of higher score, every time. **Second consecutive deferral. A third means kill
it or make the $10k / $1B-cap call.** **SpotHopper BDR** (70) held on judgment again: he
already owns a stronger version of that credential.

---

## Two 60-second jobs only Kenneth can do

1. **OpenAI Campus Lead — 3 days.** Open `openai.com/student-collective/` in a browser. The
   deadline is confirmed on OpenAI's own domain; the eligibility rule is aggregator-only and
   will not be treated as true. Read it, and a same-day packet follows. **This is the last pass
   before it expires.**
2. **Contrary VP.** Open `contrary.com/vp-apply`. If the form loads for the 2026 cohort, a
   **score-80 role with a ~3-week window** jumps straight into the queue.

---

## Method notes earned this pass

- **Sort programs by which direction the eligibility bar points.** Bulge brackets exclude
  applicants for being *too early*. Student VC funds exclude them for being *too late* (DRF:
  *"recent graduates are ineligible"*, no class-year floor). Asking "is he eligible?" without
  asking "which way does this employer's bar point?" mis-sorts both classes of program.
- **Recruiting subdomains are separate from marketing sites and carry the real terms.**
  `dormroomfund.com/apply` is founder-facing and answers the wrong question entirely; the
  deadline, eligibility and application link all live at `join.dormroomfund.com`. Same shape as
  the 08-05 Morgan Stanley ATS finding. **When a `/apply` page seems to answer the wrong
  question, look for a `join.` or `careers.` subdomain before concluding anything.**
- **A 307 redirect on an application URL is evidence the route is live**, even when the target
  renders blank. That is how Contrary went from a pure date estimate to a worthwhile manual
  check.
- **Three failed verification passes is a kill condition.** Battery Ventures cost a
  verification attempt on three separate passes and produced nothing but aggregator echo.
  Killing on *unverifiability* is legitimate, and the reason must be recorded or the
  aggregators resurface it forever. Narrow reopen clause: a working `battery.com` URL.

---

## Referral paths — zero asks generated, deliberately

**Extro is 23 drafts deep unsent.** Adding to that pile has negative value, so no ask was
written. The DRF sweep found **no Dorm Room Fund or First Round contact in CRM** (grepped
directly, zero matches) and two ecosystem-adjacent contacts, **both barred and now recorded**
so a future pass doesn't discover them and burn a real relationship:

- `areas/network/contacts/aaron-price.md` — TechUnited:NJ. Genuinely the right node for the NJ
  founder-base argument the DRF packet makes, but `status: cold`, `priority: low`,
  `blocked_by: anthony-russo.md`.
- `areas/network/contacts/sari-azout.md` — `status: cold`, `blocked_by:
  alt-ego-lane-throughput`, explicitly staged with no draft.

Prior warnings still standing: Pear ← `justin-quan.md` (investor-list bar), Optiver ←
`david-silber.md` / `joseph-sellitto.md` (hard-gated), Morgan Stanley ← `cheryl-glory.md`
(alum, not a recruiter, unresolved `pirate_overlap`).

---

## ⚠ Standing gap — flagged every pass until resolved

**`Kenneth Lionel CV FINAL.pdf` is an un-hydrated iCloud stub and has never been readable by
this system. Open since 2026-07-13 — 25 days.** All **five** packets on this board are built
from `compass.md` + `memory.md` + the profile table, not from his actual resume. Nothing has
been invented to fill the gap, and no packet claims a line item that isn't independently
grounded — but every one of them is a reconstruction he has to reconcile before sending.

**Sibling gap: there is no public portfolio or repo link.** It is the binding constraint on the
`ai` lane, where the whole pitch is "I ship, look," and it is now a named missing item on the
DRF packet as well as Junior's.

---

## Files written

- `areas/career/roles/dorm-room-fund-investment-partner.md` *(new, full packet)*
- `areas/career/roles/kleiner-perkins-fellows.md` *(new)*
- `areas/career/roles/8vc-fellowship.md` *(new)*
- `areas/career/roles/underscore-vc-venture-fellow.md` *(new)*
- `areas/career/roles/battery-ventures-fellowship.md` *(killed)*
- `areas/career/roles/pear-vc-fellows.md` · `openai-campus-leads.md` ·
  `contrary-venture-partner.md` · `optiver-quantitative-intern-s2027.md` ·
  `junior-swe-intern-fall-2026.md` · `z-fellows.md` ·
  `goldman-sachs-emerging-leaders-series.md` *(re-verification logs)*
- `areas/career/apply-queue.md` *(rewritten — 5 live items, packets inline)*
- `areas/career/state.md` *(rewritten — 21 roles)*
- `areas/career/hunter/state.md` *(run log appended)*

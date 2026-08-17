---
agent: hunter
date: 2026-08-11
area: career
pass: 6
slug: missed-pass-two-expired-two-exceptions-corrected
roles_total: 43
roles_delta: +9
queue_live: 5
packets_new: 3
submitted: 0
tags: [hunter, career, internships, recruiting, class-of-2029, post-mortem]
---

# Hunter — 2026-08-11

## The headline is a failure, not a find

**The 08-10 pass did not run. Two roles expired in the gap and both appear unsubmitted.**

| Role | Score | Closed | Status |
|---|---|---|---|
| Pear VC — Pear Fellows | 88 | 2026-08-09 | `closed`, apparently unsubmitted |
| OpenAI — Undergraduate Campus Leads | 74 | 2026-08-10 | `closed`, expired `unverified` |

`state.md` read `next_pass: 2026-08-10`. It never fired. Pear's deadline had been re-verified
first-party **correctly, for five consecutive passes** — the sixth, the one on the morning
after, is the one that never happened. **The monitoring was right; the calendar was wrong.**

"Apparently unsubmitted" is verified rather than assumed: **zero `applied` flags across all 43
role files, no career commit since 08-09, and no signal from Kenneth.**

**P0, and it is not something a pass can fix from the inside: verify hunter's scheduled task
actually fires daily.** Everything in this brief is downstream of a pass that did not run.

### The Pear residual, handled honestly

`pear.vc/fellows` **still** renders the unchanged line *"The deadline for our 2026-2027 Fellow
cohort is Sunday, August 9th"* with a live Apply link — and the Airtable form behind it returns
Airtable's no-JavaScript notice to every fetcher. **Neither open nor closed.** That is the same
client-rendered ambiguity this board already ruled on for Contrary: not evidence of absence, not
evidence of presence.

So it is recorded as a **60-second long shot** with the complete packet preserved in the role
file, and **deliberately kept off the queue.** A long shot presented as an action is exactly how
a board loses its credibility.

---

## The finding that outranks every role on the board

**Six passes. Nine complete packets. Queue at cap for four consecutive passes. Zero
submissions.**

That is hunter reproducing extro's precise failure mode. Extro sits at **23 drafts / 0 sent**;
this board now sits at **9 packets / 0 submitted**. Same disease, different lane.

**Opportunity supply has never been the binding constraint, and adding to it does not help.**

**What changed this pass:** the queue is now priced in **minutes, not items**.

| # | Item | Time |
|---|---|---|
| 1 | Dorm Room Fund — Investment Partner | ~20 min · **31 days** |
| 2 | Two express-interest signups (Jane Street Bridge + HRT Inside HRT) | **~4 min** |
| 3 | Quadrillion Labs — SWE Intern (Summer 2027) | ~12 min |
| 4 | HOF Capital — VC Investment Intern *(NEW)* | ~15 min |
| 5 | Emergent Ventures — grant | ~25 min |

**76 minutes for the entire board.** The queue file now leads with *"if you do exactly one
thing, do #1; if you do two, add #2."*

**Junior (75) was cut** despite being live and packet-complete — same lane, same city, same ~12
minutes and same missing portfolio link as **Quadrillion (91)**, which scores 16 higher, names
his class as *preferred*, and has no degree-field gate.

---

## Two standing class-year exceptions were wrong. Both corrected.

This is the most valuable output of the pass after the post-mortem, because both were being
used to direct sourcing.

**1. "Prop shops don't gate Summer 2027 to class of 2028" was a pattern built from one data
point.** Eight shops swept directly on graduation language — IMC, CTC, Akuna, PEAK6, Virtu SWE
and HRT's Summer 2027 seats **all gate to class of 2028**. And decisively: **Optiver's own
"sophomore standing or higher" does not replicate across Optiver's own board** — their Trading
Automation and SWE Summer 2027 reqs both require junior standing. **It is one requisition, not
an employer class.**

**2. "The word 'Sophomore' in a title is a signal worth chasing" has a clean counter-example.**
**bp's "Supply, Trading & Shipping Sophomore Experience" gates to *"graduating between December
2027 and June 2028"*** — class of 2028. **Read the graduation window, never the title.**

### And one new rule earned: an ABSENT class gate is not an OPEN one

Virtu's Quantitative Researcher req carries **no** class language — while its sibling SWE req on
the same board says *"Rising juniors."* That reads as a drafting omission.

**Contrast Hudson River Trading, which on a single page gates "Explore HRT" to *"2028
graduates"* and opens "Inside HRT" to *"first and second-year students."*** That is a firm
demonstrating it knows how to write a class gate and choosing differently.

**Deliberate asymmetry is an invitation. A missing paragraph is not.** HRT was queued; Virtu was
scored 65 and left on watch. Promoting on a drafting gap is the same error class as promoting on
an aggregator's word.

---

## Top find: HOF Capital (80) — the cleanest expression of his edge yet

**"Venture Capital Investment Intern Fall 2026"** — verified first-party on HOF's own Workstream
ATS. Class year **`stated: none`**, rolling, **New York or remote**, $1,000–6,000/month.

The reason it matters is one requirement line:

> **"Experience building software applications/infrastructure and/or AI/ML models"**

**In a venture capital investing requisition.** That intersection is exactly where Kenneth sits
and almost nobody else applying does — the finance applicants haven't shipped anything, and the
people who have are applying to engineering roles. ~$10B+ AUM; portfolio includes SpaceX,
OpenAI, Anthropic, Neuralink, xAI.

**Three caveats written into the packet rather than buried:** *"top-tier university"* is a soft
brand screen Seton Hall may not clear on name alone, so the two companies have to carry it; no
class gate means competing head-on with juniors and seniors; and a fall term on a full
courseload is only survivable because of the stated remote option. The $1,000 floor is a
stipend, not a wage.

---

## Five more net-new, and three expire with his sophomore year

- **Hudson River Trading — Inside HRT (79).** *"first and second-year students"*, express-interest
  form **live now**. Merged with Jane Street Bridge into one 4-minute queue slot.
- **Two Sigma — New Seekers Summit (80).** *"first-and second-year undergraduates."* **His last
  eligible year.** Found by grepping the CRM — **the first role `areas/network/contacts/` has
  ever produced**, which upgrades the referral grep from a verification step to a discovery
  surface.
- **JPMorganChase Fellowship Program (78).** *"All sophomore students who are interested… **regardless
  of background**, are welcome to apply."* **JPM is the compass north star**, and this is
  materially distinct from the affinity-gated bank programmes already rejected. Verification
  debt flagged: no dates published, and **no confirmed Markets/S&T track**.
- **Future Founders — Fellowship (79).** *"School enrollment is not a factor in Fellowship
  eligibility"* — remote, free, no equity taken. **Reopens ~September 2026: the nearest-term
  calendar item on the board.**
- **Palantir — "Year at Palantir - SWE Internship" (71).** *"open to freshmen and sophomores"*,
  NYC, $5,900–10,500/month, and Math Finance clears the stated degree list directly. **Boarded
  with NO packet and NO queue slot: it is a year-long in-person commitment that means stepping
  away from Seton Hall, and the year overlaps the early-to-mid 2027 opening of the Summer 2028
  flagship SA cycle.** A leave-of-absence decision, not an application decision — the Z Fellows
  rule. One sentence from Kenneth produces a packet; hunter will not ask twice.

---

## Two unverified entries, boarded with NO score and a DROP-DEAD DATE

| Program | Block | Drop-dead |
|---|---|---|
| Palantir Path / Accelerate | JS-gated to a sitemap stub | **2026-09-15** |
| Citadel Launch / Discover Citadel | HTTP 403, Cloudflare, even with full browser headers | **2026-10-01** |

**The drop-dead date is the direct process fix from the OpenAI post-mortem written the same
day.** OpenAI sat at `unverified` for four passes behind a 60-second check that was escalated
more loudly each time, was never answered, and then expired. **A banner is not a process.**
These are asked once, with a date, then written off without further escalation.

**Neither is scored, deliberately.** American Express's "provisional 66" hardened into a quoted
fact across four passes. That will not be repeated.

**A headless browser was explicitly not driven at either careers site** — barred by `CLAUDE.md`
§6 and this board's hard rules. Citadel is where it would have been most convenient, which is
exactly when the rule matters.

---

## Lane read — honest

- **`s-and-t`: still effectively zero live applications, and that is the truthful answer.** One
  express-interest form (HRT) is the only thing actionable. Every genuine Summer 2027 markets
  seat opened this pass gates to class of 2028. **But the lane gained five tracked programmes
  and is now seven deep on the fall calendar** — the correct work here is calendar discipline,
  not applications.
- **`ai`: the finding is calendrical, not competitive.** Summer 2027 startup postings largely
  haven't opened — startups post 2–4 months ahead, putting the wave at **Sept–Nov 2026**. Most
  of what is currently visible is expired Summer 2026 stock. **The literal-word filter itself
  works** (~90 ATS boards grepped via raw Ashby/Lever/Greenhouse JSON in one pass). **Method
  right, calendar wrong — re-run mid-September, not weekly.**
- **`founder-edge`: between cohorts, not empty.** Future Founders opens in ~3 weeks.
- **`corp-dev` and `sales`: correctly not swept** (September re-run; ~09-07 monthly).

**KKR Scholars recorded as permanently missed** — its *"rising sophomores"* 2026 edition was his
and has already run. **Third window closed unwatched**, after Collide Capital and Pear. The
required spring sweep now widens from VC fellowships to sophomore-designated bank and fund
programmes.

---

## Referrals — zero asks generated, deliberately

Extro is **23 drafts deep unsent**. All **85** CRM files (up from 74) grepped for every new
employer — HOF, HRT, Virtu, JPMorganChase, Palantir, Citadel, Two Sigma, Future Founders — **all
zero.**

Two adjacencies recorded as explicitly **not** referral paths:
- **`abe-ejilemele.md` (Two Sigma)** — a cold outreach target **extro already owns**, with
  `planned_first_touch: 2026-10-20`. Hunter must not reach around extro to use him. Worth
  flagging to extro as context only: the October touch and the summit's likely fall posting land
  in the same window, and the summit is a far better reason to write than a resume is.
- **`david-silber.md` (Citadel Securities)** — employer-class adjacency, now recorded across
  four role files.

**One ask queued as a future action rather than spent: when Citadel Launch verifies and a cycle
opens, `david-silber.md` is the single best referral ask on the board.**

---

## Still blocking every packet

1. **The CV** — un-hydrated iCloud stub, **29 days**. All nine packets built from `compass.md` +
   `memory.md`.
2. **No public portfolio or repo link** — now the **named highest-leverage item on the HOF
   packet**, where the requirement being tested is literally the ability to build.
3. **The investment pick** — one company unblocks DRF permanently. It was also Pear's blocker,
   and Pear is gone. That is what leaving it open costs.

**Note which queue item needs none of these: #5, Emergent Ventures.**

---

## Files written

- `areas/career/state.md` — board recounted directly off the directory: **43 roles**
- `areas/career/apply-queue.md` — 5 items, priced at 76 minutes, packets inline
- `areas/career/hunter/state.md` — run log
- **New role files:** `hof-capital-vc-investment-intern.md` ·
  `hudson-river-trading-inside-hrt.md` · `two-sigma-new-seekers-summit.md` ·
  `jpmorganchase-fellowship-program.md` · `future-founders-fellowship.md` ·
  `palantir-year-swe-intern.md` · `virtu-quantitative-researcher-intern-2027.md` ·
  `palantir-path.md` · `citadel-launch.md`
- **Updated:** `pear-vc-fellows.md` (closed) · `openai-campus-leads.md` (closed) ·
  `dorm-room-fund-investment-partner.md` · `quadrillion-labs-swe-intern-s2027.md` ·
  `junior-swe-intern-fall-2026.md` · `emergent-ventures.md` · `optiver-quantitative-intern-s2027.md` ·
  `scale-ai-builder-intern.md` · `auctor-swe-intern.md` · `melius-swe-intern.md` ·
  `goldman-sachs-emerging-leaders-series.md`

**Nothing was submitted. Nothing ever is — the click is Kenneth's.**

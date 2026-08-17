---
agent: extro
mode: campaign
date: 2026-08-08
network: mixed
people_count: 6
top_priority: Tucker Silva — the closest true near-peer this CRM has sourced
---

# Daily networking pass — 2026-08-08

**6 net-new contacts · 3 net-new drafts · 1 existing draft repaired · 1 concurrency
incident.** Counts reconciled from disk at the end of this brief, not self-reported.

---

## ⚠ Read first — three findings that outrank the sourcing

### 1. Sourcing is no longer this lane's binding constraint. Throughput is.

Staging the three new drafts required walking the whole send queue week by week, and
the result is the most useful thing this pass produced:

| Week (Mon) | Sends already staged | Count |
|---|---|---|
| 08-10 | Traub, Wakiyama, Gildea, Ndoro | **4** |
| 08-17 | Gormally, Chizmar, Kolchin | **3** |
| 08-24 | Unger, Cahn, Figueroa, Kirkos | **4** |
| 08-31 | Tang, Roche, Merino | **3** |
| 09-07 | Mackintosh, Oelz | 2 |
| 09-14 | Lombardi, Freeman | 2 |
| 09-21 | Rosario, Bader | 2 |
| 09-28 | Aarons, **Siekerka (concurrent run, 09-30)** | 2 |
| 10-05 | Curnutt | 1 |
| 10-12 | Pell, Ramsay | 2 |
| 10-19 | — | **0** |

**The standing rule is "at most two sends in any week." Four consecutive August weeks
already breach it, before the five overdue drafts (Droussiotis, Wood, Reddy, Nur,
Amatelli) are placed anywhere at all.** Those five have no home: every week they could
land in is full.

**This changes what the next pass should do.** For fourteen passes the diagnosis has
been that extro needed to find more people or write better drafts. Both are now false:
the 08-05 audit closed draft quality, and the queue is booked solid to mid-October.
**The `s-and-t` lane cannot absorb another draft before 2026-10-20** — which is why
`abe-ejilemele.md` is staged there, and that is late against the corrected
December-2026 recruiting clock. **The honest read: adding contacts to this lane now
costs Kenneth nothing and buys him nothing. The constraint is sends per week, and it
is a Kenneth constraint, not an extro one.**

### 2. Two drafts have a six-day fuse and nothing else in the CRM is closer.

- **`vina-reddy.md`** and **`aubrey-amatelli.md`** — both expire **2026-08-21**,
  **practical send-by 2026-08-14.** Both propose a meeting *"the week of Aug 17."*
  After 08-21 they are not late, they are **wrong** — naming a week already gone.
  **Both were deliberately not rewritten** (per the 08-06 decision: the dated window
  *is* the ask and it is right for these two). **Six days left. If they are unsent on
  08-14, re-date the window — it is a one-word edit.**
- **`chris-droussiotis.md`** — still the most time-critical item in the CRM. Asks which
  course to register for; **Seton Hall add/drop closes 2026-09-08.** Overdue since
  07-29. **Send before 08-31.**

### 3. The 08-06 and 08-07 briefs are not on disk.

`state.md` cites `JARVIS/wiki/raw/agents/extro/2026-08-06-daily-networking-pass.md`.
**That file does not exist**, and neither does an 08-07 brief. The newest brief in the
Obsidian-visible directory before this one is **2026-08-05**. The repo-root `wiki/`
mis-file path was checked and is also empty — so these were not misfiled, they were
**never written or were lost.** Two passes' worth of reasoning exists only as the
summaries inside `state.md` and `extro/state.md`. **Flagging, not fixing: extro will
not reconstruct a brief it did not write.**

---

## ⚠ Concurrency incident — a second extro instance ran during this pass

`runtime/locks/extro-4776.lock` was created **2026-08-08 10:14** and held by a process
that is not this one. At **10:26**, mid-run, two contact files appeared that this pass
did not write: **`michele-siekerka.md`** and **`kevin-flanagan.md`**.

**Consequences, stated plainly:**

- The disk counts below include **8 net-new files, of which 6 are this pass's.**
- **Of the 39 `## Draft` blocks now on disk, 3 are this pass's.** The other 2 net-new
  came from the concurrent run and **have not been reviewed here** — not for
  one-door-per-house collisions, not for send-queue week-cap breaches, not for hook
  decay. `michele-siekerka.md` is an `auctus` contact and this pass also added one
  (`ayisha-miles.md`); **whether those two collide on category or on the week cap is
  unchecked.**
- **`state.md` may be rewritten by the other instance after this pass appends to it.**
  This brief may likewise be overwritten at its own path.

**This is the third recorded concurrency incident** (07-31, and the 08-02 pass
declared the lock "FIXED — stop re-flagging it," closing open thread 13). **That
closure was premature.** A lock that one instance takes and another ignores is not a
lock. **Reopen thread 13.** The fix is not a lock file; it is that the lock must be
*checked* before writing, and this run had no mechanism to do so.

---

## What was sourced — 6 contacts, 3 drafted

| Person | Lane | Seat | Status |
|---|---|---|---|
| **Tucker Silva** | `college` | Analyst, IT sector — Fordham SMIF; **BTIG IBD intern, summer 2026** | **DRAFTED** — email, send 10-22 |
| **Ayisha Miles** | `auctus` | **Director of Operations, Programs, and Education**, CREDA NJ | **DRAFTED** — email, send 10-06 |
| **Abe Ejilemele** | `s-and-t` | **Quantitative Researcher**, Two Sigma | **DRAFTED** — LinkedIn, 267 ch, send 10-20 |
| Matthew Tirabasso | `college` | Healthcare Analyst — Fordham SMIF; BNP Paribas ER intern | gated · `blocked_by: tucker-silva.md` |
| Maria Scaminaci | `college` | PM, Financials — Fordham SMIF; incoming BNP Paribas GM analyst | gated · `blocked_by: seat-currency` |
| Shamara Gatling-Davila | `auctus` | **Education Manager**, ACCNJ (Edison) | gated · `blocked_by: ayisha-miles.md` |

**Three of six entered with no draft, and all three gates are category or currency
gates rather than verification failures** — which is the healthier reason, and the
same pattern as 08-05.

**Zero new `faculty` (sixth consecutive pass, deliberate) and zero new `alt-ego`
(third consecutive, deliberate).** The `alt-ego` lane remains throughput-gated behind
Azout and Chou at three unsent touches; a fourth cold consumer-AI note would be
inventory. The `faculty` lane still needs the professors Kenneth actually sits in
front of, and only he can name them.

---

## The method finding: the careers blog is the surface, not the team page

**Five consecutive passes tried to find junior private-sector people on *team*
pages and failed** — Silvercrest (vein closed 08-06), Sidoti, Chardan, HRT, Clear
Street, Royce, Pzena, Gabelli. The 08-04 note concluded the gate filters juniors out
*by construction*. The 08-06 pass half-corrected it: research institutions publish
verbatim titles on signed posts.

**The full correction is broader.** Two Sigma is not a research institution — it is a
quant fund — and it published a **named, titled, dated career narrative of a
first-year Quantitative Researcher** because that profile is recruiting collateral
aimed at MIT sophomores. **Organisations that recruit hard on campus publish their
most junior people on purpose. That page is the careers/life blog, and nobody had
looked at it.**

**Untried and likely productive next pass:** Jane Street life pages, Optiver, IMC,
Flow Traders, DRW, Point72 Academy stories, and the bulge brackets' early-careers
profiles.

**Second finding — student-managed investment funds are the peer surface for the
`college` lane.** One retrieved page (`fordhamsmif.com/current-members`) delivered
**all five gate fields plus a published `.edu` destination for three people** — the
cleanest clearance in this CRM outside Liberty Street Economics. Funds publish full
rosters as a credibility signal to donors; clubs publish only an inbox. ⚠ **But
one-door-per-board caps the yield at one draft per fund**, so sweeping Villanova,
Lehigh, Fairfield, Baruch, Stevens and TCNJ buys ~6 drafts, not ~30. Plan accordingly.

**Third finding — a new rejection category: the *premature* seat.** Every previous
seat failure in this CRM was **stale** (a first-party page describing a past that has
ended — Holowczak, Zobel, Karagozoglu, John W. Kennedy). `maria-scaminaci.md` is the
inverse: a first-party page describing a **future that may not have begun** —
*"will be returning after graduation as an analyst."* **The page is authoritative
about what was said in Spring 2026. It is not evidence about August.** Both shapes
produce the same wrong message. Student and early-career rosters are full of this
sentence, and the SMIF sweep proposed above will hit it repeatedly.

---

## The three drafts

### 1. Tucker Silva — `college` — email — send **2026-10-22**

**Channel:** `tsilva12@fordham.edu`, published in readable text on the SMIF roster.
~120 words. **Hook expiry: 2026-12-19** (end of Fordham's fall term); **practical
send-by 2026-11-21**, before finals. **Prerequisites to send: NONE.**

> Tucker — cold email, no mutual. I'm a Seton Hall sophomore, Math Finance, and I found you on the Fordham SMIF member page.
>
> Tiger Global freshman summer, BayCrest sophomore summer, BTIG IBD this one. The BTIG seat isn't the part I'm trying to understand — the freshman one is. Almost nobody has a real seat at eighteen.
>
> One question, answerable in a line: how did the Tiger Global summer actually happen? Cold outreach, a Fordham pipeline, or someone who already knew you?
>
> I run a small ops-consulting business on the side, so if there's ever anything useful from the small-business end, it's yours. Either way I won't follow up more than once.

**Why he is the top priority of this pass.** Figueroa is one rung ahead in a job.
**Silva is two years ahead and still an undergraduate** — he remembers the mechanics
of landing a freshman summer because he did it eighteen months ago, and people lose
the ability to answer that question about two years after it happens.

**The roster-currency problem is solved by construction, not by hope.** The roster says
"Spring 2026" and no Fall 2026 roster exists. **The message therefore asserts no
current title** — it names the SMIF only as where Kenneth found him and builds the
entire hook on internship history, which is biographical and survives turnover. This
is the `katherine-lombardi.md` rule applied preemptively rather than retroactively.

**⚠ Re-staged from 09-30 to 10-22 mid-pass.** The week of 09-28 was the only
uncapped week in the queue when this draft was written. **The concurrent extro
instance staged `michele-siekerka.md` into 2026-09-30 — the same day** — which would
have made three sends in one week and two on one day. Moved to the week of 10-19,
which holds only `abe-ejilemele.md` (10-20). Still inside Fordham's fall term and a
month clear of the 11-21 practical send-by. **This is what the concurrency incident
costs in practice, and it is why open thread 13 is reopened.**

**Follow-up trigger:** no reply by **2026-11-19** → one shorter message, then park.

### 2. Ayisha Miles — `auctus` — email — send **2026-10-06**

**Channel:** `miles@CREDAnj.org`, published in readable text on the chapter's own staff
directory. ~150 words. **Hook expiry: NONE — durable by design.**
**Prerequisites to send: NONE.**

> Ayisha — cold email, no mutual, and I'll be direct about what this is.
>
> I run Auctus Systems & Ops, a small New Jersey firm that puts AI into the day-to-day operations of small and mid-sized businesses. Not strategy decks — the unglamorous middle: lease abstraction, invoice and AP coding, vendor and COI tracking, the reporting a two-person back office rebuilds by hand every month.
>
> You own programs and education for 850+ New Jersey commercial real-estate members, and since the July rebrand the whole calendar is being reintroduced under the CREDA name. If a 30-minute session on what AI actually does and does not do in CRE back office would fill a slot, I'll build and deliver it free — your members, your format, no pitch and nothing sold from the podium.
>
> If it's not a fit, one line back is a complete answer and I won't chase it.

**This opens Auctus's declared priority segment for the first time.** The `auctus`
lane's twelve existing contacts are chambers, SBDCs, manufacturing and innovation
bodies. **CREDA NJ is 850+ commercial real-estate members with a named human who books
the programming** — the segment `bmw` is pointed at, aggregated, with a door.

**The hook was deliberately built to not decay.** The obvious opener was *"congrats on
the new name"* — a freshness claim, stale by the 10-06 send, and the exact
`emily-wood.md` defect this CRM already had to rewrite out once. So the draft
**does not congratulate and never uses the word "new."** It states the rebrand as a
dated historical fact ("since the July rebrand"), which ages into a citation rather
than into an error.

**⛔ One error was caught on the way into this file.** The sourcing sweep attributed a
rebrand quote to the NJ chapter's CEO. The quoted CEO is **Marc Selvitelli**, who leads
the **national** association; **Daniel Kennedy** leads the NJ chapter. **No quotation
from either man appears in the draft.** Same class as the John W. Kennedy / NJMEP
error — plausible, confident, wrong person.

**⚠ What a yes commits Kenneth to:** a real 30-minute session built from scratch.
That is triggered by a reply, not required for the send (the `jim-kirkos.md`
distinction), so it is not a prerequisite — **but if she says yes, the deck exists
within two weeks or the offer should not have been made.**

**Follow-up trigger:** no reply by **2026-10-27** → one message asking whether
programming is her call or a committee's, then park to 2027-01-12.

### 3. Abe Ejilemele — `s-and-t` — LinkedIn connection note — send **2026-10-20**

**Channel:** LinkedIn connection request. **267 characters** (limit 300),
machine-counted. **Hook expiry: NONE — durable.** **Prerequisites to send: NONE.**

> Abe — cold note, no mutual. Seton Hall '29, Math Finance, aiming at markets. In your Two Sigma piece you said research starts either from a phenomenon in the data or from a paper that inspires you. One question: which of the two started more of your work in year one?

**The hook is a direct quote from a named, dated, first-party article** (Two Sigma's
own page, 2026-04-16). A quote is the ideal hook shape because a thing someone said
stays said — the `ken-freeman.md` construction, which `state.md` already calls the
best-built hook in the CRM on the decay axis.

**Destination test: passes.** Two Sigma publishes no address and no profile URL.
*"Abe Ejilemele" + "Two Sigma"* resolves in one step — highly distinctive surname,
unambiguous employer. This is the `will-aarons.md` case, not the `justin-quan.md` case.
**⛔ No `@twosigma.com` address may be constructed. ⛔ No tenure claim may be made** —
the article does not date his start, so "three years ahead" stays in the file's prose
and out of every message.

**Why 10-20, and why that is a cost.** See finding 1: it is the first week in the
entire queue that is not at or over the cap. Under the corrected December-2026 clock
this is late, and it is recorded as a cost rather than hidden.

**Follow-up trigger:** no accept/reply by **2026-11-24** → one narrower question, then
park to 2027-02-16.

---

## Draft repaired in-file — `will-gildea.md`

**The instruction was to find drafts whose expiry precedes their own send date. None
do — that is a verified negative result**, and worth recording as such: all 33 drafted
files carry a `Hook expiry:` field, every dated expiry sits after its send date, and
no drafted contact asserts a seat they no longer hold.

**But one draft was repaired anyway, because its "fix" was a rule violation in
disguise.** `will-gildea.md` read *"Sept 2023 … that's the path I'm on, **two years
back**"* with **Hook expiry: 2026-09-01 (soft)** and the instruction *"slip past 09-01
and change 'two years back' to 'three years back.'"*

**That instruction is a "check X before sending" clause wearing a different hat** —
the precise defect `melissa-rosario.md` was caught for on 08-06, and the
definition-of-done forbids it. **Every draft in this CRM slips; a draft that requires
an edit on slippage is not finished.**

The 08-06 rule was *hedge a counting number to a floor*. **An elapsed-time phrase is a
counting number wearing words, and it cannot be hedged to a floor — so it was cut.**
The sentence now anchors to the date, which never moves:

> Will — cold note, no mutual. Stillman '29, Math Finance, aiming at markets. You went Bucknell econ straight into CJS research in Sept 2023, no detour — that's the path I'm on. One question: what did you do sophomore year that turned out to matter?

**263 ch → 247 ch. Hook expiry: 2026-09-01 → NONE.** Standing rule extended:
**where a counting number cannot be hedged to a floor, cut it.**

---

## Rejected at the gate — 2026-08-08

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Philadelphia Fed — Research Dept / Economic Insights** | s-and-t | **No retrieved source** | `philadelphiafed.org/the-economy/regional-economics` and the dated 2026 regional survey article both return **HTTP 403**. This was the natural successor surface to Liberty Street Economics — the Third District includes southern New Jersey, so the NJ hook would have been as good as Aarons's. **⛔ Add to the walled list.** |
| **Office of Financial Research — 2026 briefs** | s-and-t | **Current seat** | `financialresearch.gov/briefs/` retrieved cleanly; four 2026 briefs with named authors and exact dates. **The OFR publishes author names with no job titles whatsoever.** Fields 1, 2, 4, 5 pass; field 3 is structurally unavailable. Also DC, outside the NJ/NY footprint. |
| **FINRA Office of the Chief Economist / REMA** | s-and-t | **Current seat** | `finra.org/about/office-chief-economist` retrieved. Names three white-paper authors and **no titles for any of them**; no staff roster published. |
| **Point72 Academy** | s-and-t | **Fields 1–4** | Programme pages retrieved and detailed (they publish the $125,000 base salary), but **no named associate profile exists.** The natural counterpart to the Two Sigma find. Recoverable if a named story page appears. |
| **Jane Street "life at" profiles** | s-and-t | **No retrieved source** | No named trader profile surfaced. Only job postings and the general "Who We Are" page. |
| **Bank campus recruiters / early-careers leads** | s-and-t | **Fields 1–3** | Deliberately hunted, because the CRM has **zero recruiters** and the corrected clock makes them valuable. **No bank publishes a named campus recruiter on a first-party page.** Every route ran through job boards and aggregators. **Structural, not effort — stop trying.** |
| **Neuberger Berman / Muzinich signed insights** | s-and-t | **Tier + source** | Both publish signed commentary, but every author surfaced is a Head-of or Portfolio Manager, and no article page was retrieved carrying a junior byline. Wrong tier for the gap this CRM has. |
| **MEMX — Adrian Griffiths, Head of Market Structure** | s-and-t | **Category saturation, not verification** | Would very likely clear all five fields on `memx.com/insights`. **Deliberately not pursued: market structure is closed at four** (Kolchin, Mackintosh, Unger, Kirby — Kirby already gated for exactly this reason). A fifth would be a campaign among people who all attend the same conferences. |
| **Fordham SMIF "Managing Directors"** (Crecco, Nair, Sheth) | college | **Title is fictional** | The fund gives student members the title *Managing Director*. **Entering them would put three fictional MDs into a CRM whose entire discipline is that titles are load-bearing.** Left out. |
| **MetroBCA — Michele Leppard, "Executive Officer"** | auctus | **Category saturation + destination** | Verbatim title on the association's own portal, two future events (09-24, 09-29), org inbox `memberservices@metrobca.org` published. **Would clear on the org-inbox construction.** Not entered: three doors into the NJ construction category from one sweep is the campaign `shamara-gatling-davila.md` exists to prevent. ⛔ Her direct address appears only on ContactOut / ZoomInfo / RocketReach and **must not be constructed.** |
| **Hudson County EDC** | auctus | **Fields 1–3** | `hudsonedc.org` names no staff and publishes no titles; org inbox only. |
| **FDU Student Managed Investment Fund** | college | **Destination** | The Winter/Spring 2026 FDU Magazine names eight students with roles — genuine NJ near-peers. **A magazine publishes no emails**, and the roles are described as the "2025 e-board", a full turnover behind. Recoverable if a first-party FDU SMIF site with contacts exists. |
| **NYU Stern club network** | college | **No named individual** | The ICC directory lists fourteen finance clubs and publishes exactly one address — the council inbox `icc@stern.nyu.edu`. Usable as an org-level destination; names nobody. |
| **NJCU Student Investment Management Group** | college | **Tier** | Publishes one student address, but the seat is *President* — outside the near-peer band this sweep targeted. |
| **Seton Hall's own finance orgs** | college | **No retrieved source** | No officer roster with contacts is published anywhere. The High Finance Club exists only as a LinkedIn company page (banned). **Kenneth's own campus is a blind spot for this method — and the fix is him naming people, not extro sourcing them.** |

**⛔ Add to the walled / do-not-retry list:** `philadelphiafed.org` (403),
`middlesexcountynj.gov` (403), `roi-nj.com` (403). **Working substitute for NJ
real-estate trade coverage: `re-nj.com`, which retrieved cleanly.** Note also
`naiopnj.org/contact` **404s** — the real path is `/Contact-Us`, and `/Staff` is the
productive page.

---

## On-disk verification

Run in `areas/network/contacts/`, before and after:

| Check | Before | After | Δ |
|---|---|---|---|
| `ls *.md \| wc -l` | 66 | **74** | **+8** |
| `grep -h '^## Draft' *.md \| wc -l` | 34 | **39** | **+5** |
| `grep -l '^## Draft' *.md \| wc -l` | 33 | 38 | +5 |
| `grep -l 'Prerequisites to send' *.md \| wc -l` | 33 | 38 | +5 |
| `grep -l 'Hook expiry' *.md \| wc -l` | 33 | 38 | +5 |

**⚠ The deltas are NOT all this pass's.** 8 files and 5 drafts landed; **6 files and 3
drafts are this pass's.** The remaining 2 files (`michele-siekerka.md`,
`kevin-flanagan.md`) and 2 drafts were written at 10:26 by the **concurrent extro
instance holding `runtime/locks/extro-4776.lock`** and have **not been reviewed here.**
This is stated rather than absorbed into a total, because a count that silently
attributes another process's work is exactly the self-report this CRM does not accept.

**Gate audit on this pass's 6 files:** `name` / `network` / `entry` / `role` / `firm` /
`source_urls` present on 6/6. All 6 are `entry: sourced` and all 6 carry a retrieved
source URL. **All 3 drafted files declare `Prerequisites to send: NONE` and a
`Hook expiry:` value.** Every gate field was read off a page retrieved during this run
— the Fordham internship facts were re-confirmed on a **second independent retrieval**
of the same page before being written, and the CREDA staff title and email were read
off `naiopnj.org/Staff` directly rather than taken from any summary.

**Nothing was sent, scheduled, queued, or automated on any channel.** Every draft is
text for Kenneth to copy-paste by hand. `decisions.json`, `compass.md`, `memory.md`
and `decisions/` were not touched. This brief was written to the Obsidian-visible
`JARVIS/wiki/` path, not the repo-root `wiki/`.

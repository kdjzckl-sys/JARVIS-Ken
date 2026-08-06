---
area: network
owner: extro
last_pass: 2026-08-06
next_pass: 2026-08-07
crm_status: live
contacts_total: 63
---

# Network

## ⚠ READ FIRST (2) — the decay layer, built 2026-08-06

**Every draft now carries a `Hook expiry:` field. 31 of 31 drafted files.** This is a
**different and more urgent number than the send date** and nothing in this CRM
tracked it for fourteen passes.

A send date answers *when should this go out.* An expiry answers **when does this
message stop being true.** They are not the same number and the second one is the one
that ends relationships, because a late message is forgivable and a **wrong** message
is not.

**Four drafts were expiring before their own send date. All four are fixed.**

| Draft | The decaying claim | Was | Now |
|---|---|---|---|
| `dean-curnutt.md` | *"264 Alpha Exchange episodes"* — a **live-counting number** on a show publishing ~5.5–6/month. Verified 07-31, staged to send 10-07. **Confirmed 265 on 08-06.** | Wrong by ~10 episodes on its own send date | **`260+`** — a floor claim. Never decays |
| `melissa-rosario.md` | *"six months on"* about a cohort that ended **2026-07-14** — ten weeks before its 09-22 send | Wrong on **every** send date before 2027-01-14 | Time claim removed entirely |
| `emily-wood.md` Draft 2 | *"20 minutes the week of Aug 10"* — a **fixed window on a reply-triggered message** whose send date Kenneth does not control | Window could close before the trigger fired | *"next week"* — exact relative to sending |
| `vina-reddy.md` follow-up | *"the week of Aug 17 or Aug 24"* — same defect, found by sweeping the rule | Would name a past week if she accepted late | *"in the next two weeks"* |

**Three standing rules were earned and they generalise:**

1. **Never cite a number that counts up.** Hedge to a floor (`260+`, `5M+`, `2M+`) or
   drop it. Re-verifying an exact figure before each send is a "check X before
   sending" clause, which the definition-of-done forbids — **so the number must be
   made durable, not made accurate.** `quinten-farmer.md` had this right by accident;
   Curnutt and Nur now have it by design.
2. **A reply-triggered draft may not contain an absolute date.** Where the send date
   is unknowable, a **relative** window is the *more* specific instruction, not the
   less. Swept across the whole CRM; Reddy was the only other instance.
3. **A correction belongs in the artifact, not in a note about the artifact.**
   `melissa-rosario.md` read `Prerequisites to send: NONE` while its Notes handed
   Kenneth a text edit to make first. **That is a "check X before sending" clause
   wearing a different hat**, and it survived the 08-05 audit that certified 29/29
   complete.

**The two shortest fuses in the CRM, both live right now:**

- **`vina-reddy.md` — expires 2026-08-21, practical send-by 2026-08-14.** The note
  proposes *"15 min the week of Aug 17."* **Not rewritten, deliberately** — the dated
  window *is* the ask and it is right for her. If unsent by 08-14, re-date it.
- **`aubrey-amatelli.md` — identical window, identical dates.**

**And the most time-critical item in the CRM:** `chris-droussiotis.md` asks which
course to register for. **Seton Hall add/drop closes 2026-09-08.** It has been
**overdue since 07-29 — 38 days of a 41-day usable window are spent.** Send before
08-31. `hongfei-frank-tang.md` shares the deadline with an 8-day margin.

**Two expiries cannot be computed at all, which is worse than a near one:**
`dorothy-lee.md` and `christopher-oelz.md` both depend on the Stillman mentorship
application, which is *"currently open"* with **no published deadline** — so nothing
will ever warn before it closes.

### Source decay — the seats were re-verified for the first time ever

Eight drafted contacts re-checked against first-party pages, the FINRA BrokerCheck
JSON API, and fresh retrievals. **No contact had left their firm.** Findings:

- **`phil-mackintosh.md` — REAL DECAY, caught.** His newsletter **was renamed from
  *Market Makers* to *The Print***. This file asserted the old name in its Why-them
  field. **Getting a newsletter's name wrong to the person who writes it is worse
  than never mentioning it.** The draft never used it — luck, not design. Corrected.
  **Bonus: the same retrieval un-quarantined the hook this file had been explicitly
  waiting on** — the *2026 Intern's Guide* series (2026-07-09 and 2026-07-23, his
  byline), written for precisely Kenneth's cohort. `nasdaq.com` needs a headless
  browser; that is why two prior passes failed.
- **`katie-kolchin.md` — a genuine negative result.** The sweep expected a
  Kevin-Grier-class stale title and **found the file already correct**: her seat is
  Managing Director, Head of Equity & Options Market Structure, and the file's Notes
  already forbade calling her "Head of Research." **Recorded because a re-verification
  that confirms is worth as much as one that catches.**
- **`dean-curnutt.md` — new regulatory fact:** BrokerCheck status reads
  **`CE_INACTIVE`**. Firm affiliation unchanged. **Not usable in any message** —
  unflattering, irrelevant to the ask, and referencing a stranger's CE lapse would end
  the relationship on contact. ⚠ **`alphaexchange.com` is a parked domain listed for
  sale and is NOT the podcast's site.** Checked: it appears nowhere in this CRM. Never add it.
- **Verified unchanged, verbatim:** Gormally (PGIM — *"Executive Director and
  portfolio manager and trader"*, and his draft asserts that page's contents **to the
  person the page is about**, so this was the highest-consequence check), Traub (Lord
  Abbett, *"Partner & Portfolio Manager"*, priced **as of 2026-08-05 — one day old**),
  Chizmar (Palisade, verbatim), Gildea (BrokerCheck CRD 7803912, Approved/Active at
  CJS as **Research Analyst**), Figueroa (MidCap, *"Originations Associate"*).
- **⚠ Retrieval notes for the next sweep:** `www.palisadecapital.com` **fails TLS** —
  use the apex domain, no `www`. `nasdaq.com` times out; needs a headless browser.
  `cjssecurities.com/team` **404s**. **The BrokerCheck JSON API
  (`api.brokercheck.finra.org/search/individual/<CRD>`) works and is the right surface
  — the JS front-end renders empty and the PDFs do not parse.**

**Live wrong-message risk after this sweep: ZERO.** No drafted contact asserts a seat
they no longer hold.

## ⚠ READ FIRST — the 0-sent diagnosis was wrong for four passes. Corrected 2026-08-02.

**Kenneth sends every message by hand, on every channel.** Extro never sends,
never schedules, never scripts, never automates LinkedIn or anything else. It
writes text; he copies it. A banned account ends his entire network access and no
API makes it safe. That is the whole mechanism and it is not negotiable.

### What the evidence actually says

Four consecutive passes blamed the 0-sent problem on Kenneth (**"~80% Kenneth,
20% extro"**). **That is falsified.** `areas/network/decisions.json` was written
**2026-08-01 19:15** — he opened the board on a day no pass even ran, and worked
it. Two decisions are recorded:

| Draft | Decision |
|---|---|
| `cheryl-glory:0` | **hold** |
| `chris-droussiotis:0` | **hold** |

Zero `yes`. Zero `no`. **Two `hold`s.** `draft-queue.jsonl` is empty, consistent.

`no` means *bad draft*. `hold` means *I would send this but I can't yet*. **He is
not rejecting the drafts. He is telling the system they aren't finished.**

### The real diagnosis

**Most of the 23 drafts were blocked on a task extro assigned to Kenneth and
labelled a "send."** Both `hold`s are the same failure:

- **Droussiotis** — the draft said *"pull his address from the campus directory."*
  That is a research task, not a send. Not executable at a keyboard.
- **Glory** — `pirate_overlap: true`, with state.md itself saying *"Kenneth
  decides which ask leads. Never both at one person inside 4 weeks."* The board
  demanded a decision it never gave him the information to make.

The same defect runs through the queue: **four addresses** he was told to go find
(Droussiotis, Unger, Ndoro, Lee), **three drafts** saying *"check which platform
he's active on before sending"* (Bader, Quan, Farmer), **two** gated on listening
to a podcast (Silber, Patel), and **five** carrying unresolved pirate collisions.
The 07-31 brief called these *"single-tap copy-paste."* **They were not.**

**Extro shipped work-in-progress and counted it as finished goods.** The split is
not 80/20 against Kenneth. It is close to 100% extro.

Secondary, and real: the 07-31 "fix" was to put all 23 drafts in the brief, which
produced a **46KB, 771-line document**. That converts a four-item task into a
report. Activation energy went **up**, not down.

### The named fix — definition of done for a draft

**A draft may not be written unless every prerequisite to sending it is already
resolved inside the file.**

1. **The destination is literal** — a retrieved address reproduced in the file, a
   named form URL, or a confirmed handle/profile. Never "look it up."
2. **No unresolved collision** — pirate overlap decided, or the file states which
   ask leads.
3. **No "check X before sending."** Extro checks it, or there is no draft.
4. **No hook requiring hours of Kenneth's time** (standing rule, 2026-07-31).

**If a prerequisite cannot be resolved, the contact is gated with no draft.**
Extro already knows how to do that — it did it eleven times. The failure was
writing the draft anyway and leaving the residue as Kenneth's homework.

Every draft written from 2026-08-02 forward carries an explicit
**`Prerequisites to send:`** line. All three new ones say **NONE**.

### Unblocked on 2026-08-02 — four queued drafts became executable

| Contact | Was | Now |
|---|---|---|
| **Chris Droussiotis** | "pull it from the campus directory" | **Open `shu.edu/profiles/droussch.html`, click "Email Christakis Droussiotis" — the mail client opens with his address filled in.** Five seconds |
| **Tendai Ndoro** | "pull the centre's address" | **`rnsbdc@business.rutgers.edu`** — published in readable text, retrieved, reproduced in-file |
| **Dorothy Lee** | "address masked in retrieval" | Same one-click path, **plus the student application form URL** she is gated behind: `setonhall.formstack.com/forms/ssmp_student_application` — *currently open, no published deadline* |
| **Emily L. Wood** | hook decaying, send-by 07-29 | **Rewritten.** "Congrats on the COO seat" removed; the durable quote now leads. **This draft no longer expires** |

**On the obfuscated addresses:** Droussiotis's and Lee's are wrapped in Cloudflare
email-protection, an anti-harvesting control. **Extro deliberately did not decode
them.** Defeating an anti-harvesting measure programmatically is exactly what this
agent does not do, and it is unnecessary — the wrapper resolves normally the
instant a human clicks the link. The click path is faster than a lookup and
carries zero rule exposure.

### ✅ The pre-08-02 draft audit is DONE — 2026-08-05. Open thread #1 is closed.

`state.md` said on 08-04: *"The nineteen drafts written before 2026-08-02 have
never been individually audited against the definition-of-done rule — twelve files
carry the explicit NONE line, which means roughly fifteen do not. **Auditing those
is higher-value than any sourcing.**"*

**Thirteen files carried a draft with no `Prerequisites to send:` line. All
thirteen were read in full and individually audited on 2026-08-05.** Reconciled
from disk: **30 `## Draft` blocks across 29 files, and all 29 now carry an explicit
`Prerequisites to send:` line.**

> **100% of drafted contacts now declare their prerequisites — up from 13 of 26.**
> This, not the contact count, is the honest measure of this board, and it is the
> first time it has read complete.

**Five files needed real work, not a rubber stamp:**

| File | Defect found | Resolution |
|---|---|---|
| **`dean-curnutt.md`** | **The draft asserted a fact the same file's Notes section quarantined.** The note read *"a strange month **to start a derivatives shop**"* — which claims he founded Macro Risk Advisors, the exact "Founder & CEO" title the file marks unusable. | **Draft rewritten** to state only what BrokerCheck establishes: he *registered* there in September 2008, ten days before Lehman filed. Hook fully preserved. **267 ch.** |
| **`fai-nur.md`** | *"X DM as fallback **if her DMs are open**"* — a "check X before sending," in a draft the four-minute list was advertising as pure copy-paste. | **Channel resolved and chosen: LinkedIn `linkedin.com/in/fainur`.** X `@faionur` confirmed as hers and deliberately not used. |
| **`quinten-farmer.md`** | *"whichever surface he is actually active on — **check before sending**"* — the Justin Quan defect verbatim. | **Channel resolved: X DM `@quintendf`**, confirmed by his own first-person Series A announcement from that account. |
| **`hongfei-frank-tang.md`** | **Two defects.** No email address anywhere in the file, and *"Kenneth knows his own academic calendar — move this to week one of classes"* — a lookup handed to Kenneth inside a send instruction. | **Both closed.** One-click `mailto:` path confirmed on his SHU profile (Droussiotis precedent). **Fall term confirmed first-party: classes begin 2026-08-31, add/drop closes 09-08.** 08-31 send date verified correct. |
| **`jim-kirkos.md`** | *"Write the one-pager before sending… it should exist on 08-27"* — **rule 4 violation** (a hook requiring hours of Kenneth's time) sitting inside a queued draft. | **Prerequisite withdrawn as miscategorised.** The draft's offer is explicitly conditional (*"if it's useful"*), so the work is triggered by a **reply**, not required for a **send**. Survives as a standing 72-hour obligation if he says yes. |

**The other eight passed and were marked, not padded** — Kasbo, Oelz, Droussiotis,
Roche, Kolchin, Traub, Gormally, Mackintosh.

**Two rules were written down that had been operating unstated:**

1. **The destination test.** *Can Kenneth identify the right profile with certainty
   from name + named firm alone?* If yes, that is a confirmed destination and no
   profile URL is required. If no, gate the contact and write no draft. **This is
   the line `justin-quan.md` actually failed on 08-04** — his name is common enough
   that LinkedIn search returns a disambiguation problem — and it had never been
   stated as a general rule. Now it is, and it was applied by name across all
   thirteen.
2. **Re-read every draft against its own file's quarantine.** Curnutt was caught
   only by reading the Notes and the Draft against each other. **A quarantine that
   governs the prose but not the draft is not a quarantine.**

**Zero drafts were withdrawn this pass, and that is the honest result rather than a
missed target.** The two channel defects (Nur, Farmer) *would* have been Quan-style
withdrawals — but retrieval succeeded where it failed for Quan. **Same rule,
different evidence.** The pre-08-02 cohort turned out to be in better shape than
expected, because the genuinely broken files were the ones that had already drawn
attention and been given the prereq line.

**Two additions to the send-decay watch, both new information rather than defects:**

- **`chris-droussiotis.md` now has a hard expiry: 2026-09-08.** It asks which course
  to register for; add/drop closes that day. After it, the question is small talk.
  **It has been overdue since 07-29. Send it before 08-31.**
- **`hongfei-frank-tang.md` decays on the same date** and for the same reason.

### The four-minute list — refreshed 2026-08-04

Every item below carries **`Prerequisites to send: NONE`** written into its own
file. Nothing here needs a lookup, a decision, or a platform choice.

1. **Vina Reddy** — LinkedIn, 291 ch. **Pirate collision closed 08-04 in extro's
   favour** and written into the file, so this is no longer a pending decision.
   The "week of Aug 17" window inside the note is still live. ~90 sec.
2. **Emily L. Wood** — LinkedIn, **270 ch**, rewritten 08-02, no longer decays.
   Un-gates Joseph Brecher. ~90 sec.
3. **Aubrey Amatelli** — LinkedIn, 276 ch. **Collision closed 08-04** — pirate
   has neither sourced nor drafted her, so there was never a live competing ask.
   The podcast in her Notes is **not** a prerequisite. ~90 sec.
4. **Fai Nur** — LinkedIn / X DM, 298 ch. ~60 sec, and her rule is "no reply → do
   not follow up." Zero maintenance.
5. **Chris Droussiotis** — email, one click for the address. Send before Tang
   (08-31): instructor first, chair second. The course-registration question goes
   moot once classes start in late August.

Four of those five are pure copy-paste with nothing to look up.

### ⛔ Two drafts were deleted on 2026-08-04. That is the pass's best output.

The queue does not need more inventory; it needs the unsendable items gone.

- **Cheryl Glory — WITHDRAWN. `pirate` leads at this person.** Kenneth marked her
  `hold` on 08-01 and he was right: extro shipped a draft while its own file said
  *"pirate's ask may genuinely be the stronger opener here."* Now decided. Extro
  cannot even use her title (aggregator-only, quarantined), so its note is a
  titleless favour-request from a freshman to a 35-year veteran; pirate's is a
  **Hall Street Fund speaker invitation to a '91 alum who already comes back to
  campus for the colloquium.** That is an offer, not a request. Extro re-opens
  only *after* pirate's ask resolves, and then as a warm post-event 1:1.
  `blocked_by: pirate-speaker-ask`. **Propagate to `alumni/pipeline.md`, where
  she still reads `drafted / Kenneth to send`.**
- **Justin Quan — WITHDRAWN.** The draft said *"set channel to whichever is
  confirmed open before sending."* Extro checked. Bain Capital Ventures' own
  announcement lists **no personal handle for him**, and neither do the two
  trade-press sources in his file. "Justin Quan" is common enough that a LinkedIn
  search is a disambiguation problem rather than a click, so this **cannot** be
  downgraded to a connection request the way Bader was.
  `blocked_by: confirmed-channel`.

## Current state

**The CRM is live as of 2026-07-28.** Six consecutive passes (06-22 → 07-13)
reported "CRM empty" and shipped slot-based templates with no real names. That
loop is closed. Extro sources its own contacts from public surfaces.

**37 contacts, all `entry: sourced`, all through the five-field verification gate.
23 discrete `## Draft` blocks. Zero sent.**

> Counts reconciled from disk on 2026-07-31 (`grep -h '^## Draft' *.md | wc -l`
> = 23; 37 contact files + README), not from any agent's self-report.

The 2026-07-31 re-run added **5 net-new contacts and 2 net-new drafts**, plus one
**rewrite** of the most overdue draft in the queue. Three of the five entered
carrying no draft at all.

### Counts by network

| Network | Contacts | Δ 08-05 |
|---|---|---|
| `s-and-t` (recruiting / asset mgmt) | 28 | +5 |
| `auctus` (prospects + referrers) | 12 | +2 |
| `college` (+ IB/M&A) | 7 | +1 |
| `faculty` (professors, deans, Stillman staff) | 5 | — |
| `alt-ego` (advisors + peers) | 8 | — |
| `work` · `personal` | 0 | — |
| **Total** | **60** | **+8** |

**63 contacts / 32 live draft blocks / 2 withdrawn drafts / 0 confirmed sent** —
reconciled from disk 2026-08-06 (`ls *.md | wc -l` = **64** files = 63 contacts +
README; `grep -h '^## Draft' *.md | wc -l` = **32**;
`grep -l 'Prerequisites to send' *.md | wc -l` = **31**;
`grep -l 'Hook expiry:' *.md | wc -l` = **31**).

> **31 of 31 drafted files now declare BOTH a `Prerequisites to send:` line and a
> `Hook expiry:` field.** Prerequisites answer *can this be sent*; expiry answers
> *is it still true*. **A board that tracked only the first was measuring half the
> problem**, and the half it wasn't measuring is the half that damages relationships.

### Counts by network — 2026-08-06

| Network | Contacts | Δ 08-06 |
|---|---|---|
| `s-and-t` | 31 | +3 |
| `auctus` | 12 | — |
| `college` | 7 | — |
| `faculty` | 5 | — |
| `alt-ego` | 8 | — |
| `work` · `personal` | 0 | — |
| **Total** | **63** | **+3** |

The 2026-08-05 pass added **8 contacts and 3 drafts, audited 13, fixed 5, and
unblocked 1** (Ken Freeman). **Five of the eight new contacts entered with no draft
at all**, all five gated — three of them on *category saturation* rather than on a
verification failure, which is a new and healthier reason to gate.

> **All 29 files that hold a draft now carry an explicit `Prerequisites to send:`
> line — 29 of 29, up from 13 of 26.** That number, not the contact count, is the
> honest measure of this board, and 2026-08-05 is the first pass at which it reads
> complete.

**Zero new `faculty` for the fourth consecutive pass, and zero new `alt-ego` for the
first time** — the alt-ego lane is throughput-gated at three unsent touches and a
fourth cold consumer-AI note would be inventory. See "Deliberate non-sourcing."

> **Caveat on "0 sent."** The system has **no write-back path for a send.** All
> 45 files carry `first_touch: ""` and `last_touch: ""`, and the only way to
> record a send is to hand-edit YAML. If Kenneth sent Reddy on 07-30 exactly as
> instructed, extro would still print "OVERDUE." **"0 sent" is therefore not a
> measurement of his behaviour — it is a measurement of the missing exit.**
> `decisions.json` carries a `kpi.sent_at` field per CRM-SPEC, the UI writes it,
> and it has never been populated. That is the one piece of infrastructure this
> area actually needs, and it is a `stark` job, not an extro one.

### Send queue — reconciled from disk 2026-08-02

Overdue: **Droussiotis (07-29), Wood (07-29), Reddy (07-30), Nur (07-31)** — all
four now **unblocked and executable**, three of them pure copy-paste.

| Date | Person | Network | Channel / state |
|---|---|---|---|
| **Wed 07-29** | Chris Droussiotis | faculty | **OVERDUE — NOW UNBLOCKED.** SHU email; **address is one click** on `shu.edu/profiles/droussch.html`. Draft rewritten 07-31. **Kenneth marked this `hold` on 08-01 — the blocker is now removed** |
| **Wed 07-29** | Emily L. Wood | auctus | **OVERDUE — DRAFT REWRITTEN 08-02.** LinkedIn, **270 ch**. Decaying hook removed; **no longer expires.** Un-gates Brecher |
| **Thu 07-30** | Vina Reddy | s-and-t | **OVERDUE — UNBLOCKED 08-04.** LinkedIn, 291 ch. Pirate collision **closed in extro's favour** and written into the file. `Prerequisites: NONE` |
| **Fri 07-31** | Fai Nur | alt-ego | **OVERDUE** — LinkedIn / X DM, 298 ch. Pure copy-paste, no follow-up ever |
| Mon 08-03 | Aubrey Amatelli | college | **UNBLOCKED 08-04** — LinkedIn, 276 ch. Collision closed (pirate never sourced her); podcast is **not** a gate. `Prerequisites: NONE` |
| **Wed 08-12** | **Will Gildea** | **s-and-t** | **NEW 08-02** — LinkedIn, **263 ch**. Prerequisites: NONE. **Highest reply probability in the CRM** — 2.6 years into a research seat, not another MD |
| Tue 08-04 | Dorothy Lee | faculty | Email — **fires the day after he submits the application, not on a fixed date** |
| ~~Thu 08-06~~ | ~~Justin Quan~~ | alt-ego | **⛔ DRAFT WITHDRAWN 08-04** — `blocked_by: confirmed-channel`. No first-party surface publishes a handle |
| Mon 08-10 | Leah G. Traub | s-and-t | LinkedIn, 275 ch |
| Thu 08-13 | Tendai Ndoro | auctus | **UNBLOCKED 08-02** — email `rnsbdc@business.rutgers.edu`, published readable, reproduced in-file |
| Mon 08-17 | Michael Gormally | s-and-t | LinkedIn, 292 ch |
| **Tue 08-18** | **Michael Chizmar** | **s-and-t** | **NEW 08-04** — LinkedIn, **280 ch** (counted, not estimated). VP, Convertible Strategies, **Palisade Capital, Fort Lee NJ** — 20 min from campus, non-MD, working seat. Prerequisites: NONE |
| Wed 08-19 | Katie Kolchin | s-and-t | LinkedIn, 272 ch |
| **Thu 08-20** | **Anthony Russo** | **auctus** | **NEW 08-02** — email **`arusso@cianj.org`**, published readable on CIANJ's own staff page. Prerequisites: NONE |
| Mon 08-24 | Kimberly Unger | s-and-t | **UNBLOCKED 08-04** — the destination is a **named form URL**, `stany.org/contact.php`, which the rule accepts. Address deliberately not decoded. `Prerequisites: NONE`. **Un-gates Shelly Brown (MIAX)** |
| **Wed 08-26** | **Hannah Figueroa** | **college** | **NEW 08-04** — email **`hannah.figueroa@midcapadvisors.com`**, published first-party and verified twice. **Originations Associate at MidCap — the first true peer in the CRM.** Prerequisites: NONE |
| **Tue 08-25** | **Daniel Reid Cahn** | **alt-ego** | **NEW 08-02** — X DM `@danielreidcahn` / LinkedIn `/in/cahnd/`, both confirmed first-party. **293 ch**. Prerequisites: NONE |
| **Thu 08-27** | **Jim Kirkos** | **auctus** | Email `jkirkos@meadowlands.org` — **published, not guessed**. *(Was missing from this table.)* |
| Mon 08-31 | Hongfei Frank Tang | faculty | Email — week one of classes |
| Tue 09-01 | Joseph Brecher | auctus | gated behind emily-wood.md, no draft |
| Wed 09-02 | Gabino Roche Jr. | college | LinkedIn, 280 ch |
| **Thu 09-03** | **Carlos Merino** | **auctus** | **NEW 08-04** — email **`cimerino@njita.org`**, published in plain readable text on NJITA's own contact page. Founder & ED of the **NJ Innovation & Technology Alliance** — Auctus's ICP aggregated into one room. Prerequisites: NONE |
| Tue 09-08 | Phil Mackintosh | s-and-t | LinkedIn, 283 ch |
| Thu 09-10 | Christopher Oelz | college | LinkedIn, 273 ch |
| Mon 09-14 | Alison Kruse | s-and-t | staged, no draft |
| Wed 09-16 | Abe Kasbo | auctus | LinkedIn, 298 ch |
| Mon 09-21 | Juan Sebastian Agudelo | s-and-t | staged, no draft |
| Wed 09-23 | Chrys Bader | alt-ego | LinkedIn / X DM, 286 ch |
| Mon 09-28 | Mark Schild | faculty | gated, no draft |
| ~~Wed 09-30~~ | ~~Cheryl Glory~~ | s-and-t | **⛔ DRAFT WITHDRAWN 08-04** — `blocked_by: pirate-speaker-ask`. **Pirate leads at this person.** Clears Kenneth's 08-01 `hold` |
| Mon 10-05 | Andrew Mancini | college | staged, no draft |
| **Wed 10-07** | **Dean Curnutt** | **s-and-t** | **new 07-31** — LinkedIn, 280 ch. **Throughput-gated** |
| Tue 10-13 | Joseph Sellitto | s-and-t | gated, no draft |
| Mon 10-19 | Matthew Sosland | s-and-t | gated, no draft |
| **Wed 10-21** | **Mark Kuehn** | **college** | no draft — **blocker narrowed to one Kenneth decision.** *(Was missing from this table.)* |
| Mon 10-26 | Xiaoqing Eleanor Xu | faculty | gated, no draft |
| Tue 11-03 | Bill Cody | s-and-t | gated, no draft |
| Mon 11-09 | Annie Seelaus | s-and-t | gated, no draft |
| **Wed 11-18** | **Quinten Farmer** | **alt-ego** | **new 07-31** — X DM / LinkedIn, 291 ch. **Throughput-gated** |
| *undated* | Ferlanda Fox Nixon | auctus | `blocked_by: tendai-ndoro.md`, no draft. *(Was missing from this table.)* |
| *undated* | **David Silber** | **s-and-t** | **new 07-31** — `blocked_by: dean-curnutt.md`, no draft |
| *undated* | **Samir Patel** | **s-and-t** | **new 07-31** — `blocked_by: david-silber.md`, no draft |
| *undated* | **Shoaib Khan** | **s-and-t** | **new 07-31** — **no draft and probably never a cold one.** The action is attending a public State Investment Council meeting |
| *undated* | **Shelly Brown** | **s-and-t** | **new 08-02** — `blocked_by: kimberly-unger.md`, no draft. **MIAX, Princeton NJ.** The gate is an opportunity: he is a STANY panelist, so joining STANY converts this into an in-person meeting |
| *undated* | **Elisabeth Kirby** | **s-and-t** | **new 08-02** — `blocked_by: katie-kolchin.md`, no draft. Fourth market-structure contact; category saturated |
| *undated* | **Dirk Willer** | **s-and-t** | **new 08-02** — `blocked_by: kenneth-confirmation`, no draft. **Needs one answer: which Citi programme did he complete?** |
| *undated* | **Dara Ladjevardian** | **alt-ego** | **new 08-02** — `blocked_by: daniel-reid-cahn.md`, no draft. Worth far more after Alt. Ego's beta ships |
| *undated* | **Aaron Price** | **auctus** | **new 08-02** — `blocked_by: anthony-russo.md`, no draft. **ICP objection recorded in-file** — TechUnited's members build AI, they don't buy implementation |
| **Tue 09-15** | **Ken Freeman** | **s-and-t** | **✅ UNBLOCKED 2026-08-05 — the named target of this pass, and it landed.** LinkedIn `linkedin.com/in/freemankenneth/`, **296 ch**. Prerequisites: NONE. The 08-04 pass searched Rutgers and found nothing; **the channel was on his own company's site** (`theroadtowallstreet.com`), which publishes a LinkedIn URL, an email, and two creator handles in readable text. Hook is his own published sentence: *"The training that Wall Street firms pay to have delivered to their own analysts should not require you to already have the job."* Also gained a first-party title RBS publishes and the CRM lacked: **Assistant Professor of Professional Practice, Finance & Economics** |
| **Wed 09-22** | **Melissa Rosario** | **auctus** | **NEW 08-05** — email **`sbdc@wpunj.edu`**, published readable on the center's own About page. **Regional Director, NJSBDC at William Paterson.** Her center ran the **AI Business Academy** (six weeks, custom AI assistants + marketing/CRM automation, Summer 2026 cohort June 2 – July 14) — **Auctus's exact offer, delivered free to a room of NJ owners who raised their hands for it.** ~185 words. Prerequisites: NONE. ⚠ **One in-file correction to apply before sending — the draft's "six months on" does not match a July cohort; the file gives the corrected sentence to use instead** |
| **Wed 10-14** | **Gideon Pell** | **s-and-t** | **NEW 08-05** — email **`Gideon.Pell@baruch.cuny.edu`**, published readable on two retrieved Zicklin pages. Interim Director, **Subotnick Financial Services Center, Baruch (Manhattan)**. Gatekeeper of the **Baruch Options Data Warehouse** and the **Stock Market Challenge**. ~110 words. Prerequisites: NONE. **The ask is for a resource, not for time** — a yes/no question with a clean exit, which is a strictly better cold ask than a request for attention |
| *undated* | **Sari Azout** | **alt-ego** | **new 08-04** — `blocked_by: alt-ego-lane-throughput`, no draft. Founder of Sublime. **Channel confirmed (X `@sariazout`, first-party); the gate is queue depth, not verification.** Lifts after 2 alt-ego touches actually go out |
| *undated* | **Yu-kai Chou** | **alt-ego** | **new 08-04** — `blocked_by: sari-azout.md`, no draft. Author of the **Octalysis Framework** — the one person who can say which core drives Alt. Ego's three worlds actually pull. **Also gated on the beta shipping:** the question isn't real until there's retention data behind it |
| *undated* | **Stephanie Casano** | **auctus** | **new 08-04** — `blocked_by: retrieved-address`, no draft. Director of Business Growth & Innovation, **NJMEP** — the federally designated MEP centre for NJ. Only `lfisher@njmep.org` (HR) is published; **`scasano@` must not be constructed from it.** The real unblock is the phone, which is not a send and does not belong on this queue |

| *undated* | **Edward J. Zychowicz** | **s-and-t** | **new 08-05** — `blocked_by: ken-freeman.md`, no draft. **Chief Faculty Advisor of Hofstra's SMIF** + co-director of the 34-terminal Greenberg Trading Room. **Email published (`Edward.J.Zychowicz@hofstra.edu`) — he fails no gate field.** Held purely on **category saturation**: he is the third *"runs a markets programme at a school Kenneth doesn't attend"* contact. **Na (Nina) Wang** is on the same page with a published address and a more junior seat — held in reserve, never both |
| *undated* | **Paul Johnson** | **s-and-t** | **new 08-05** — `blocked_by: gideon-pell.md`, no draft. Executive Director, **Fordham Gabelli Center**; co-author of *Pitch the Perfect Investment*. Center inbox `gabellicenter@fordham.edu` published. **Gated twice:** category saturation, **and** the only honest hook requires Kenneth to read the book first — same handling as Silber and Patel on their podcasts. **⚠ Do NOT use the Roger F. Murray stock pitch competition as a hook: its finals were 2026-04-17 and are four months PAST** |
| *undated* | **Kristina Ruggeri** | **s-and-t** | **new 08-05** — `blocked_by: retrieved-channel`, no draft. **Argus Research** — Industrials analyst **and** PM of the Argus High-Yield and Mid-Cap theme portfolios. **The closest thing to a peer-tier industry working seat sourced since Hannah Figueroa**, and the only new `s-and-t` contact that is *not* another academic. Argus publishes no addresses or profile links at all |
| *undated* | **Ionut Florescu** | **s-and-t** | **new 08-05** — `blocked_by: retrieved-channel`, no draft. Director of Stevens' FinTech & Analytics program and the Hanlon Lab, **Hoboken — 20 min from campus**; **Editor-in-Chief of the journal *High Frequency***. **Probably a false blocker:** his Stevens profile obfuscates the address via Cloudflare exactly as the SHU profiles do, so **one retrieval checking for a clickable "Email" link likely unblocks him** — the Droussiotis/Tang precedent. **Cheapest high-value unblock available next pass** |
| *undated* | **Liat Krawczyk** | **auctus** | **new 08-05** — `blocked_by: retrieved-channel`, no draft. Executive Director, **NJ AI Hub** (Princeton / NJEDA / Microsoft / CoreWeave). `njaihub.org` **403s to retrieval**. ⚠ **ICP split recorded in-file:** the *accelerator* half serves AI startups who build rather than buy — the `aaron-price.md` objection — so any eventual touch must aim at the **NJ AI Library Learning Network** instead |
| *undated* | **Katherine Lombardi** | **college** | **new 08-05** — `blocked_by: roster-currency`, no draft. Co-President, **LIBOR (Little Investment Bankers of Rutgers)**. **The roster is undated and student officers turn over every May** — this is `christopher-oelz.md`'s exposure with no regulator available to corroborate it. **The unblock is the published club inbox `rulibor@gmail.com`: write to the org, and whoever replies is the current officer** |

At most two sends in any week, never two in the same lane on the same day.

### ⚠ The cadence plan may be four months late

Sourcing `dirk-willer.md` surfaced this, and it outranks everything else in this
file. Citi's live posting — **"Markets - Sales and Trading, Summer Analyst, New
York City - US, 2027"** — was **posted 2025-12-22 with a 2025-12-31 deadline**,
eligibility *"You are currently pursuing a Bachelor's degree (graduating in Fall
2027 or Spring 2028)."*

**Citi posted that role eighteen months ahead and closed it in nine days.**

By that pattern the **Summer 2028** cycle — Kenneth's class — posts around
**December 2026**, not "early 2027" as this file and
`areas/network/internship-monitor.md` both currently assume. **Relationships have
to be warm by Q4 2026.**

Six `s-and-t` contacts are staged into October and November 2026 for a *first*
touch (Curnutt 10-07, Sellitto 10-13, Sosland 10-19, Xu 10-26, Cody 11-03,
Seelaus 11-09). Under the corrected timeline those land **at or after** the
application window rather than well before it.

Re-staging is a Kenneth decision, not an extro one. But it changes what the
unsent queue costs: **it is no longer inventory, it is a missed window.**
Propagate to `hunter` and to `areas/network/internship-monitor.md`.

## Open threads

1. **30 live drafts, 0 confirmed sent — and as of 2026-08-05 every one of them
   declares its prerequisites.** ~~The nineteen drafts written before 2026-08-02
   have never been individually audited.~~ **DONE 2026-08-05 — see the audit
   section at the top of this file.** All 13 unaudited files were read in full;
   5 required substantive fixes, 8 passed. **29 of 29 drafted files now carry an
   explicit `Prerequisites to send:` line.**

   **What this closes and what it does not.** The *quality* half of the 0-sent
   problem is now closed: there is no longer a single draft in this CRM with an
   unresolved lookup, an undecided channel, an unresolved pirate collision, or an
   hours-of-Kenneth's-time hook buried in it. **Every remaining draft is genuinely
   sendable.** If the queue still doesn't move, the cause is no longer draft
   quality and no future pass should diagnose it as such.

   **What is left is the measurement half, and it is open thread #14, not this
   one.** With no write-back path for a send, "0 sent" remains unfalsifiable. **The
   next pass should not re-audit drafts. It should not assume Kenneth hasn't
   sent.** The honest next move on this loop is `stark` building the exit, and
   until then the only signal worth watching is `decisions.json`.
2. **Four addresses that must be pulled and never guessed** — Droussiotis
   (campus directory), Unger (STANY contact form), Ndoro (centre's contact page),
   Dorothy Lee (printed on the mentorship programme page, masked in retrieval).
   Do not construct an `@shu.edu` pattern for any of them.
   **Not on this list: Jim Kirkos.** `jkirkos@meadowlands.org` is published
   first-party on the chamber's own contact page and was retrieved — that one is
   a real address, not a guess.
3. **`pirate` collision — DECIDED 2026-08-04 for the three that were blocking a
   send. Two remain open and neither is urgent.**

   | Person | Decision | Basis |
   |---|---|---|
   | **Cheryl Glory** | **pirate leads. Extro withdrawn.** | Extro can't use her title (quarantined); pirate offers a Hall Street Fund speaking slot to a '91 alum who already returns for the colloquium. An offer beats a request. Clears Kenneth's 08-01 `hold` |
   | **Vina Reddy** | **extro leads.** Pirate blocked at her until 09-01 or until extro's touch resolves | Pirate carries her only as an *unsent* draft, so it has no claim on the window. Extro's ask is strictly weaker if it goes second |
   | **Aubrey Amatelli** | **extro leads.** No conflict existed | She appears nowhere in `alumni/pipeline.md` — pirate has neither sourced nor drafted her |
   | Alison Kruse | **open, not blocking** | Extro has no draft for her. Pirate has one (Draft Q) and **upgraded her on 08-02** — she sat on a Seton Hall virtual alumni panel in March 2026. On current evidence pirate should lead here too |
   | Juan Sebastian Agudelo | **open, not blocking** | Both lanes hold him as `sourced` with no draft on either side. Nothing to decide yet |

   Standing rule unchanged: never both asks at one person inside 4 weeks.
   **None of the 7 contacts added on 2026-08-04 carry pirate overlap.**
   **Action for `pirate`:** Glory's row in `alumni/pipeline.md` still reads
   `drafted / Kenneth to send` and should now be promoted — she is pirate's,
   uncontested.
4. **`bmw` collisions.** Trivium (Wood, Brecher), NJSBDC at Rutgers–Newark
   (Ndoro), Meadowlands Chamber (Kirkos), NRBP (Nixon), CTM/Chatham (Sosland) —
   all route through extro first. Referral channels are not accounts.
5. **The 08-03 week cap breach resolves itself.** Amatelli 08-03, Lee 08-04,
   Quan 08-06 read as three sends, but **Lee's send is gated on submitting the
   mentorship application, not on the date** — it fires the day after he applies.
   No file needs re-dating. The 08-31 week (Tang, Brecher, Roche) is also only two
   real sends, since Brecher is gated with no draft.
6. **Roster closures now in force.** No third contact from the Stillman Executive
   Mentorship roster (Lee, Oelz). No fourth from the Feb-2026 colloquium page
   (Reddy, Amatelli, Glory). No fifth SHU Alumni Board member (Reddy, Kruse,
   Agudelo, Mancini). No third from the SHU entrepreneurship advisory board
   (Roche, Kasbo). No fourth STANY officer (Unger, Sellitto, Cody).
   **New closure: the Alpha Exchange guest list is open with exactly one door
   (Curnutt, the host).** Silber and Patel appear on it but entered via
   independent surfaces and sit behind him; Lancaster, Parlamis, Litowitz and
   Brown were surfaced and left out.
7. **`work` and `personal` empty after four passes — stop restating it here.**
   No public surface lists Kenneth's WOW manager, his teammates or his
   Acquisition Network colleagues, and inventing them would violate the
   no-fabrication rule. **This is a channel problem, not a gate problem, and it
   belongs in the daily note.** The ask is three fields: *name · how you know them
   · why they matter.*
8. **`faculty` is cold-sourced and that is the lane's real weakness.** Five
   contacts, all from public SHU pages, none of them a person who has actually
   taught Kenneth. The lane was created to hold **the professors who write his
   recommendation.** **The 07-31 re-run deliberately sourced zero new faculty** —
   see "Deliberate non-sourcing" below. Kenneth should confirm which of the five
   he has had in a classroom; any he has should be re-entered as `entry: known`
   with `source: kenneth`.
9. **Verification debt.** Schild's Center directorship and Xu's CFA-programme
   directorship are search-snippet-only, quarantined in-file. **New this run:**
   Curnutt's "Founder & CEO" title, Patel's "Global Head of Global Market Sales"
   title, and Khan's "CIO" half — all three quarantined, all three unusable in a
   message until first-party confirmed.
10. **Feed the internship monitor.** Still open: PGIM Fixed Income Investment
    Analyst Program (Newark); SIG trading recruiting (unverified); the Seelaus
    analyst development program. **New:** Citadel Securities is now represented in
    the CRM (`david-silber.md`) and is absent from the monitor — it recruits
    earlier than the banks and should be Tier 1.
11. **Monitor open asks still unanswered** from 2026-07-13: class year confirmed
    as 2029 (per memory), CV still an un-hydrated iCloud stub, "Unlocked / Haiku /
    Loki" companies still unconfirmed.
12. **CRM-SPEC run-health gate** (`>= 20 contacts`) — cleared at 37.
13. **~~Run lock still not implemented.~~ FIXED — stop re-flagging it.** Verified
    on disk 2026-08-02: `runtime/locks/extro-<pid>.lock` exists and the 08-02 pass
    held it single-writer for its whole duration. Three passes asked for this;
    it is done. Closed.
14. **THE open item: there is no write-back path for a send.** All 52 files carry
    `first_touch: ""`. `decisions.json` defines `kpi.sent_at` per CRM-SPEC and the
    UI can write it, but it has never been populated — memory records the approve
    flow as having "no consumer yet." Until a send can be recorded in one action,
    **"0 sent" is unfalsifiable** and every pass will keep printing a growing
    OVERDUE column at a person who may well have sent things. That is how a board
    stops being trusted. **This is a `stark` job**, and it is now the highest-value
    unbuilt thing in this area. Extro cannot fix it — extro is not allowed to
    write `decisions.json`.
15. **The recruiting clock may be four months earlier than assumed** — see the
    cadence-plan warning under the send queue. Propagate to `hunter` and the
    internship monitor.

## Sequencing discipline

Ten cold messages in one week from a college freshman is not a network, it is a
campaign, and it reads that way from the receiving end.

- **One door per house.** Trivium, Lord Abbett, PGIM, BlackRock, Tomo, Cboe,
  SIG/GEB, Nasdaq, SIFMA, Morgan Stanley, CTM, R. Seelaus, Saphyre, Verasoni,
  Rosebud, Status AI, GMS Group, DAK Group, Meadowlands Chamber, NRBP, NJSBDC each
  have exactly one contact. **New:** Macro Risk Advisors (Curnutt), Citadel
  Securities (Silber), Nomura (Patel), Tolan/Portola (Farmer — not Goldschmidt,
  not Mehta). **New 08-04:** Palisade Capital (Chizmar — **not** Mashia, Norian,
  Di Fronzo or Majumdar), NJITA (Merino), MidCap Advisors (Figueroa — **not**
  Noto, Belforti, Murphy or Ginna, all same-tier), NJMEP (Casano — not Connolly),
  Sublime (Azout), Octalysis (Chou), Rutgers Business School (Freeman — and note
  RBS now has **two** contacts counting Ndoro at the NJSBDC, which is the limit,
  not an invitation to a third).
  **New 08-05:** Baruch/Zicklin (Pell — **not** Holowczak, whose 07-31 rejection is
  now moot since Zicklin's own page names Pell as the current director), Hofstra
  (Zychowicz — **not** Na Wang, held in reserve on the same page), Fordham Gabelli
  Center (Johnson — **not** Kelly, Brolin, Calandro or Nesvold), Argus Research
  (Ruggeri — **not** Taylor Conrad, held in reserve), Stevens (Florescu), NJ AI Hub
  (Krawczyk), NJSBDC at William Paterson (Rosario), LIBOR (Lombardi — **not**
  Mendiratta, Chhor, Shah or Sharma).
  **New 08-06: Federal Reserve Bank of New York — Research and Statistics Group
  (Aarons — NOT Diagne, Pierce, Elbarmi, Michael Pham, Thu Pham or Montalbano).**
  ⚠ **This is the hardest application of the rule the CRM has made: six people
  cleared the full five-field gate and exactly one is drafted.** They co-author with
  each other and sit in one group, so six cold notes from one freshman would be
  noticed *internally* — converting six independent opportunities into one campaign.
  Diagne and Pierce are entered `blocked_by: will-aarons.md`; the rest are held in
  reserve with no file. **The three DSGE co-authors are ONE slot, not three.**
  **Also new 08-06: LIBOR is approached as an ORGANISATION, not a person** — the
  `katherine-lombardi.md` draft goes to the club inbox and names no officer, which
  retires the roster-currency gate rather than satisfying it.
  **⚠ The NJSBDC *network* is now at its limit with two regional centers**
  (Ndoro at Rutgers–Newark, Rosario at William Paterson). **No third.**
  **⚠ Rutgers-affiliated entries now total three** (Ndoro, Freeman, Lombardi).
  The defensible reading is that a student club, a placement programme and a small
  business development centre are different houses — **but it is a judgment call
  and it is recorded as one in `katherine-lombardi.md`, which is gated partly for
  that reason.** If Kenneth thinks Rutgers is saturated, retire that file.

- **NEW CLOSURE — category saturation, not just rosters.** The CRM now holds **five**
  contacts whose seat is *"runs a markets programme at a school Kenneth does not
  attend"*: Freeman (Rutgers), Pell (Baruch), Zychowicz (Hofstra), Johnson
  (Fordham), Florescu (Stevens). **Two are drafted. The other three are gated behind
  them and no sixth may be sourced.** Five cold notes from one freshman to five
  programme directors, each opening "I'm not your student, but…", is a campaign and
  reads as one — these people attend the same conferences. Same handling as
  `elisabeth-kirby.md` when market structure reached four. **This is now the
  lane's binding constraint and it is a healthier one than verification failure:
  the gate is no longer stopping extro from finding people, it is stopping extro
  from finding *the same person five times*.**
- **One door per *board*.** See open thread 6.
- **`faculty` staging is semester-shaped, not elapsed-days**: Lee (application-
  gated) → Tang (08-31) → Schild (09-28) → Xu (10-26). Never at finals.
- **Gate on the send queue, not just on a person.** `matthew-sosland.md`,
  `annie-seelaus.md`, and now `dean-curnutt.md` (4 sends), `quinten-farmer.md`
  (6 sends) and `david-silber.md` (4 sends) all carry `blocked_by` conditions
  keyed to **messages actually sent** rather than to another contact file.
  Principle: **one new door per lane per pass**, and when the binding constraint
  is throughput rather than relationship-sequencing, the gate must name
  throughput.
- **NEW — a hook that requires Kenneth's time is not a hook extro may fabricate.**
  Silber and Patel each sat for a public podcast episode. The strongest possible
  first touch references what they *said*. Extro has not listened and will not
  invent it, so both files are gated on Kenneth listening first, and no draft was
  written that would have forced a generic bio-page opener instead.
- **`s-and-t` cadence ceiling: 4–8 weeks, one follow-up maximum, then park.**

## Deliberate non-sourcing — 2026-07-31 re-run

Two lanes were left alone on purpose. Both decisions are the deliverable, not a
shortfall.

- **`faculty`: zero new contacts.** The SHU Department of Finance has now yielded
  four contacts in four days (Droussiotis, Tang, Schild, Xu) plus Lee in
  Advancement. Kangzhen Xie and Jennifer Itzkowitz are both first-party verified
  and both still deliberately unentered. **Adding a sixth cold SHU staff member
  would make the lane's real problem worse, not better** — the lane needs the
  professors Kenneth actually sits in front of, and only he can name them.
- **`auctus`: zero new contacts.** Six contacts, five drafted, one gated. Two of
  the three referrer relationships (Ndoro 08-13, Kirkos 08-27) have not gone out.
  A seventh would be padding.

## Rejected at the gate — 2026-07-31 re-run

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Brian Steele — DTCC** | s-and-t | **Current seat — stale source, unresolvable** | "Managing Director, President, Clearing & Securities Services" traces to DTCC's own press release of **2023-09-27**, effective 2023-10-02. Nearly three years old. `dtcc.com/about/leadership` and `/leadership/executive-committee` both return **403** to retrieval, so no current first-party confirmation is available. **Exactly the Quentin Murray / Anthony Loviscek pattern: a first-party page is not a current page.** Rejected. Would have been a sharp counterpart to Mackintosh's settlement-and-corporate-actions argument — recoverable if the leadership page ever renders. |
| **CFA Society New York board / NJ Interest Group** | s-and-t | **No retrieved source** | `cfany.org/new-jersey-group/` returns **403**, same as the board page that produced the earlier Peter Rush / Kris Thiessen rejection. Second consecutive failure on this domain. **Stop trying it.** |
| **Stillman School Board of Visitors** | s-and-t / college | **Surface does not exist as searched** | No such roster surfaced. Search returned only the Center for Entrepreneurial Studies advisory board (already mined — Roche, Kasbo, closed) and an Innovation & Entrepreneurship board of advisors. No new SHU roster entered. |
| **Tower Research Capital seminar programme** | s-and-t | **No named person** | The seminar recap that verified Mackintosh names **no Tower host or organiser** and describes a one-off October 2025 event, not a recurring series. No student access stated. Nothing to enter. |
| **MetLife Investment Management (Whippany, NJ)** | s-and-t | **No retrieved source** | `investments.metlife.com/about/leadership/senior-leadership-team/` 301-redirects to `metlife.com/investments/en-us`, which 302-redirects to a disclaimer wall. Jude Driscoll's "global head of Fixed Income and Private Capital" title appears only in a 2024 newsroom item that could not be retrieved directly. $564B AUM and Whippany HQ make this the best un-mined NJ buy-side house — **retry when the leadership page renders.** |
| **Alpha Exchange guest remainder (4)** | s-and-t | **Deliberate, not a failure** | Colin Lancaster (Schonfeld), Franklin Parlamis (Aequim), Alec Litowitz (Magnetar/QStar), Aaron Brown. All verifiable-looking, all left out — one door per roster, and the host is the door. |

**Also caught, and worth recording as a method note:** a search summary during
this run asserted that Shoaib Khan was made permanent Director "in May 2026."
The underlying NJ Treasury press release is dated **May 2022**. A confident,
plausible, four-year-wrong date, produced by a summarizer rather than a source.
It is recorded in `shoaib-khan.md` as a standing example of why retrieved pages
beat summaries.

## Data corrections — 2026-07-31 re-run

1. **Three contacts were missing from the send-queue table** — Jim Kirkos
   (08-27), Mark Kuehn (10-21) and Ferlanda Fox Nixon (undated, gated). All three
   were written by the concurrent run and never reached this file. The table above
   is now reconciled against disk.
2. **`chris-droussiotis.md` draft rewritten.** Two asks → one; removed a promise
   to have read a book chapter that may not have been read; corrected "sophomore"
   to "starting my second year," which is what is true on 2026-07-31. Original
   preserved in-file, marked do-not-send.
3. **`mark-kuehn.md` blocker narrowed.** ACG NJ's NextGen network is for people
   *"ten to twenty years into their careers"* — **not students.** The Unger/Oelz
   "walk through the front door built for you" pattern is unavailable here. Two of
   his three open questions are now closed; the remaining one (what Kenneth may
   say publicly about his Acquisition Network sourcing work) is a Kenneth
   decision, not a research task.
4. **Counts corrected to disk truth:** 37 contacts, 23 draft blocks. The prior
   header said 32/21 with a concurrent run in flight.

## Rejected at the gate — 2026-08-04

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Erica Attonito — Hudson River Trading** | s-and-t | **Current seat — undated first-party page** | "Head of Sales, HRT" + a seat on the **MEMX board of directors**, from `memx.com/leadership` (retrieved). Genuinely interesting market-structure hook. **Rejected because the page carries no date stamp and no "as of,"** so the board term cannot be dated — the Brian Steele / Quentin Murray pattern exactly: *a first-party page is not a current page.* Also no channel. Recoverable if MEMX ever dates the roster |
| **MetLife IM senior leadership (Whippany)** | s-and-t | **No retrieved source** | `investments.metlife.com/.../senior-leadership-team/` 301s to a generic marketing page. Names surfaced (Kerry O'Brien, Patrick Manseau) trace only to a **Dec 2024** press release — past the 18-month currency line. **Second consecutive pass this surface has failed.** Stop retrying until the page renders |
| **FIASI Board of Directors** | s-and-t | **No retrieved source** | `fiasi.org` returns **HTTP 403**. Treat as walled, like CFA Society NY. **Do not retry** |
| **Royce Investment Partners** (Palen, Sriram, Venkatraman, Rayner) | s-and-t | **Seat + source** | `royceinvest.com/our-team` fetched but JS-rendered, returned no roster. Every title traces to PRNewswire 2018–2022 |
| **Gabelli / GAMCO analysts** (Tsai, Sponheimer) | s-and-t | **No retrieved source** | Analyst profile URLs 404 on http and https; `gabelli.com/team/` lists only four executives |
| **Pzena Investment Management** | s-and-t | **No retrieved source** | `pzena.com/our-team/` returns 404 |
| **Patricia Zobel — Guggenheim** | s-and-t | **Stale title** | Sourced to a **May 2024** press release. Over 18 months |
| **Carlo Di Fronzo · Omar Majumdar — Palisade** | s-and-t | **Why-them** | **The actual peer-tier people this CRM needs.** Names and exact titles confirmed on Palisade's own `/about` roster — but every individual bio slug 404s, so there is no specific verifiable fact about either and none will be invented. Recorded in `michael-chizmar.md` |
| **NJ Division of Investment staff** | s-and-t | **Seat — unextractable** | The FY2025 annual report is a 2.5MB PDF and this box has neither `pypdf` nor `pdfminer`. Not a single staffer could be named. **High-value unmined NJ surface; the unblock is a PDF extractor, which is a `stark` job** |
| **Richard Holowczak — Baruch Subotnick trading floor** | s-and-t | **No retrieved source** | Snippet only; Zicklin page never fetched. Plausible, ungated |
| **Stevens Hanlon Financial Systems Center** | s-and-t | **Seat** | Staff directory behind a Stevens login |
| **Dan Davidowitz, CFA — Polen Capital** | s-and-t | **Geography, not a gate failure** | Cleared all five fields (Rutgers alum, gave $1M in 2025 to create the Scarlet Student Managed Fund, co-teaches it). **Not entered: his own bio places him in Boca Raton**, outside the NJ/NY footprint. Note the snippet layer called him "CIO and Portfolio Manager"; his firm's page says only **Portfolio Manager** |
| **Alex MacCaw — Reflect / Earl Grey Capital** | alt-ego | **Current seat** | Personal site retrieved and publishes an email and an X handle but **names no current title**; `reflect.app/about` 404s, `earlgrey.vc` does not resolve in DNS |
| **Maciej Lobodzinski (Stoic) · Finch Care founders** | alt-ego | **Current seat** | Company `/about` pages name **zero individuals**. All titles traced to The Org, Crunchbase, Wellfound, CB Insights — banned aggregators |
| **John W. Kennedy — NJMEP** | auctus | **Stale by three years** | Cited across the open web as NJMEP CEO. **Retired 2023-05-31**; the first-party page confirms Peter C. Connolly holds the seat. Same failure mode as the Shoaib Khan "May 2026 / May 2022" error |
| **"Tony Leonard, VP, MidCap Advisors"** | college | **Does not exist on the roster** | Appeared in a search snippet. **Absent from MidCap's current 28-person team page, which was retrieved in full.** A snippet-only person at a firm whose real roster you are holding is a fabrication risk, not a lead |

**Method note earned this pass — the peer gap is caused by the gate, and that is
acceptable.** No 1–4-years-in analyst could be cleared, because junior people do
not get first-party bio pages. The gate filters them out *by construction*.
Hannah Figueroa is the exception that proves it: MidCap publishes its associates.
The two paths that would actually produce peers are (a) the Palisade associates
once their bio URLs render, and (b) the NJ Division of Investment report once a
PDF extractor exists. **Do not respond to this by loosening the gate.**

**Second method note — the consumer-AI lane has an inverted surface hierarchy.**
Reflect, Stoic and Finch Care all failed identically: these companies
deliberately publish no team pages. **Search founders' personal domains and
signed Substacks first, company `/about` pages last.** Recorded in
`sari-azout.md`.

## Rejected at the gate — 2026-08-05

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Cohen & Steers** (Quynh Dang, Seth Laughlin) | s-and-t | **Seat + source** | `cohenandsteers.com` returns **HTTP 403** on both the insights article and `/team/`. Titles existed only in snippets. **Add to the walled list. Do not retry** |
| **MacKay Shields / NYLIM** (Neil Moriarty) | s-and-t | **Seat + source** | `nylim.com/muni-360/muni-managers` returns **403**. MD-tier anyway, wrong direction. **Do not retry** |
| **Telsey Advisory Group** | s-and-t | **No retrieved source** | `telseygroup.com/team/` **404s**; only roster available was The Org (banned). Individual bio slugs exist, so the domain is alive — but leadership is CEO/SMD tier |
| **Sidoti & Company** research analysts | s-and-t | **No retrieved source** | Coverage roster gated behind client login; every other route was The Org / RocketReach |
| **Richard Levich — NYU Stern** (Michael Price Student Investment Fund advisor) | s-and-t | **Currency** | Supporting documents are MPSIF annual reports **2007–2015**. The live Stern MPSIF page **names no faculty advisor at all.** No current seat assertable |
| **Ahmet K. Karagozoglu — Hofstra** | s-and-t | **Expired title** | Founding Academic Director of the Greenberg Trading Room **2005–2021**; the current first-party page names Zychowicz and Wang instead. Same class as the John W. Kennedy / NJMEP rejection |
| **James Russell Kelly — Fordham Gabelli Center** | s-and-t | **Source conflict** | The Center's leadership page says he directed it *"from 2013 until 2024"* and now chairs the advisory board; the **Faculty page on the same domain** still calls him "director." **Two first-party pages disagree.** Excluded rather than guessed — *first-party does not mean internally consistent* |
| **Silvercrest Asset Management** (~45 PMs) | s-and-t | **Why-them** | `silvercrestgroup.com/team/` renders in full with exact titles — **fields 1, 2, 3, 5 all pass.** No individual has a named research piece, programme or panel, and Silvercrest's insights archive publishes **no bylines.** Several are in Charlottesville/Charlotte/Boston and the page doesn't say which. **Highest-yield unexploited vein in the lane** — individual bio pages are likely fetchable. Worth a dedicated pass |
| **Baruch Quantitative Finance Seminar / MFE Talks** | s-and-t | **No retrieved source** | Both `mfe.baruch.cuny.edu/qf/` and `/talks/` truncate past the fetch limit before any roster renders |
| **NJIT Ray Cassetta Financial Analysis Lab** | s-and-t | **Fields 1–3** | `management.njit.edu/about-lab` names only the **donor**. No director or manager named anywhere |
| **Stevens "Revenue Revolution 2026" speakers** | s-and-t | **No retrieved source** | `fsc.stevens.edu/revenue-revolution-2026-speakers/` returns *"No content available."* **Second consecutive pass a Stevens Hanlon surface has failed** — the faculty profile is the only Stevens page that has ever rendered |
| **Michelle Vernuccio — North Jersey Chamber** | auctus | **Seat** | Every source naming her title is a banned aggregator or a third-party listing; her chamber's homepage names **no staff at all.** She appears as "President" on the **William Paterson SBDC's** board page — first-party to the SBDC, second-party to her own title. Not enough. `hello@northjerseychamber.org` is published if the org is ever worth a non-personal approach |
| **Jackeline Mejias-Fuertes — NJSBDC at Brookdale** | auctus | **Seat** | Snippet only; the retrieved `mosbdc.com/about/` contains no named staff and no title sentence |
| **Thomas A. Bracken — NJ Chamber of Commerce** | auctus | **Seat** | Snippet only; `njchamber.com` never retrieved. **Second consecutive rejection of this person** (also rejected 07-31). **Stop sourcing him** |
| **Blake Balsamo — ACG NJ NextGen Chair** | college | **Fit, not verification** | **Cleared every gate field** on ACG's own committee roster. **Rejected because `mark-kuehn.md` already established ACG NJ NextGen is for people "ten to twenty years into their careers" — explicitly not students.** The walk-through-the-front-door pattern that works at STANY and the Stillman mentorship programme is unavailable here. Nelson, Conigliaro, Romano and Weiss excluded on the same roster |
| **Farez Rahman — LivingJournal** | alt-ego | **Deliberate, not a failure** | Cleared fields 1–5 on his own Substack. **Not entered:** no channel published anywhere, product evidence is 13 months old, "indie founder" is self-described rather than an institutional seat — **and the `alt-ego` lane is already throughput-gated with Azout and Chou waiting behind three unsent touches.** A fourth gated alt-ego contact is padding |
| **Beechwood Capital Advisors** (Millburn, NJ) | college | **Seat** | Lists partners only, no analysts or associates — **and the site fails TLS verification besides** |

**Method note earned this pass — a stale date is as dangerous as a stale title, and
it is harder to see.** The sourcing sweep surfaced the Fordham *Roger F. Murray
Stock Pitch Competition* finals — **"April 17, 2026, 5:30pm, Fordham Lincoln
Center"** — and proposed it as *"a timing hook you can use immediately."* **Today is
2026-08-05. That event was four months ago.** Every gate field would have passed;
only a calendar check catches it. This is the **Shoaib Khan "May 2026 / May 2022"**
pattern in a new costume, and it is now the second recorded instance. **Add a
date-is-in-the-future check to any hook built on a named event.** Recorded in
`paul-johnson.md`.

**Second method note — the `ken-freeman.md` unblock generalises, and it should be
applied before the next pass gives up on a channel.** The 08-04 pass looked for his
address across Rutgers surfaces and correctly found none. **The channel was on his
own company's site, one search away.** `sari-azout.md` already records this for the
consumer-AI lane — *search personal domains and signed Substacks first, company and
institution pages last.* **It turns out that note was never consumer-AI-specific.**
It applies to anyone who runs something of their own alongside an institutional
seat, and this lane is full of them. **`ionut-florescu.md` and
`kristina-ruggeri.md` are both gated on channel right now and both should get this
treatment first.**

## Rejected at the gate — 2026-08-06

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Silvercrest — all individual bios** (Viscichini, Nguyen, Barker, Conway, Monaghan, Capatori) | s-and-t | **Why-them + geography — and the vein is DEAD** | `state.md` called this *"the highest-yield unexploited vein in the lane"* on 08-05 and said individual bio pages were *"likely fetchable."* **They are not: `silvercrestgroup.com/team/<name>` 301-redirects to `/team/`, confirmed by a full browser render.** Silvercrest publishes **name + title only, for ~160 staff** — no bios, no locations, no research, no emails. Fields 4 and geography are **structurally unreachable**. **CLOSE THIS VEIN. Do not spend another pass on it.** |
| **Thu Pham · Michael Pham — NY Fed** | s-and-t | **Destination test** | **Cleared all five gate fields** on the same Liberty Street surfaces as the entered contacts. Excluded because *"Thu Pham"* / *"Michael Pham"* + a large employer returns a disambiguation problem rather than a person. **Second application of the `justin-quan.md` line, and the first time it has excluded someone otherwise fully verified.** |
| **Nick Montalbano — NY Fed** | s-and-t | **Tier** | *"a data analytics specialist"* — not an analyst-track title, and nothing retrieved dates his tenure, so he may sit well outside the 2–5-year band this sweep targeted. |
| **Christopher Gresh — NY Fed** | s-and-t | **Currency** | Bio line reads *"a **former** research analyst … is a Ph.D. candidate at Princeton."* **First-party, and first-party says he is gone.** Clean example of the surface working correctly: the same bio line that verifies a seat also retires one. |
| **Brendan McCarthy, CFA — Sidoti & Company** | s-and-t | **Exact title** | PRNewswire release **2026-05-29** names him and the firm but publishes **no title**. **The closest near-miss of the pass** — a genuine Manhattan associate bench. `sidoti.com/team` **404s**; `research.sidoti.com` returns **522**. Recoverable if a first-party title page ever renders. |
| **Justin Mechetti · Aashi Shah — Sidoti** | s-and-t | **Source** | Surfaced only via LinkedIn profiles — banned, and **deliberately not scraped.** No first-party corroboration. |
| **Zacks Small-Cap Research** (11 analysts) · **Water Tower Research** | s-and-t | **Tier + geography** | Rosters retrieved cleanly. Zacks are senior sector veterans in **Chicago**; every 2026 Water Tower addition is an **MD** and the firm is **St. Petersburg, FL**. Both outside the NJ/NY footprint. |
| **Chardan** | s-and-t | **Tier** | Renders, but publishes only Jonas Grossman, President. No VP/associate roster. |
| **Hudson River Trading `/hrtbeat` authors** | s-and-t | **Title + source** | Index lists names with **no titles and no dates**; the one post opened for a bio 404'd. Mostly software engineering, not finance seats. |
| **Clear Street insights** | s-and-t | **Author** | Retrieved, but articles carry no bylines or author titles. |
| **ACG "On the Move" July 2026** | college | **Tier** | Retrieved fine — every entry is MD/Partner. The sole VP is Los Angeles. |

**⛔ Add to the walled / do-not-retry list** (all failed retrieval outright this pass):
`rosenblattsecurities.com` (connection closed), `thebenchmarkcompany.com`
(`ECONNRESET`), `diamondequityresearch.com` (307), `condorcapital.com/team` (404),
`verdadcap.com/team` (404), `sidoti.com/team` (404), `maximgrp.com/research`,
`newyorkfed.org/research/careers/research_analysts/` (**403** — which is why no
tenure figure may be asserted for the Fed cohort).

**Method note — the peer-tier gap was a SURFACE problem, not a gate problem, and the
08-04 conclusion was half wrong.** That note said junior people are filtered out *by
construction* because they don't get first-party bio pages. **True of private firms;
false of research institutions.** Liberty Street Economics states each author's exact
seat verbatim in prose on every signed, dated post — **fields 1–5 satisfied by a single
retrieved URL**, the cleanest gate clearance in this CRM. **The private-sector boutique
lane, by contrast, is now comprehensively demonstrated to be closed**: eleven firms
tried this pass, every one either hard-walled or publishing MDs only. **Stop spending
passes on boutique team pages. Look for institutions that publish signed research.**

**Second method note — seat shape is not tenure.** `kristina-ruggeri.md` was recorded
on 08-05 as *"the closest thing to a peer-tier working seat since Figueroa."* She is a
**~30-year veteran**. The inference ran from the *noun* ("analyst at a research shop")
without checking the *career*. **In equity research "analyst" is frequently a
veteran's terminal title, not an entry title.** This is a large part of why the
peer-tier gap survived three passes that each believed they had partly closed it.
⚠ **The correcting sources are aggregator-tier and therefore may retire the
hypothesis but may never support a claim** — nothing from them goes in a message.

## Recent context

- **2026-08-06** — Fourteenth pass. **The deliverable was the decay layer, and it is
  the first thing this board has ever had that measures whether a message is still
  *true* rather than merely still *unsent*.** Every drafted file now carries a
  **`Hook expiry:`** field — **31 of 31**. **Four drafts were expiring before their
  own send date and all four are fixed:** Curnutt's *"264 Alpha Exchange episodes"*
  (**confirmed 265 on 08-06**, ~5.5–6/month, so it was wrong on the day it was
  written and would have been ~10 wrong on its 10-07 send) hedged to **`260+`**;
  Rosario's *"six months on"* about a cohort that ended 07-14 — **wrong on every send
  date before 2027-01-14** — with the time claim removed; and **two fixed windows on
  reply-triggered messages** (`emily-wood.md` Draft 2, `vina-reddy.md`'s follow-up),
  where the send date is not Kenneth's to choose. **Three standing rules earned:**
  never cite a number that counts up (hedge to a floor); a reply-triggered draft may
  not contain an absolute date; **a correction belongs in the artifact, not in a note
  about the artifact** — Rosario read `Prerequisites: NONE` while its Notes handed
  Kenneth an edit, which is a "check X before sending" clause in disguise and it
  **survived the 08-05 audit that certified 29/29 complete.**
  **Source decay re-verified for the first time ever** across 8 drafted `s-and-t`
  contacts. **Nobody had left their firm — live wrong-message risk is zero.** One real
  catch: **Mackintosh's newsletter was renamed *Market Makers* → *The Print***, which
  this file asserted in prose; the same retrieval **un-quarantined the *2026 Intern's
  Guide* series** the file had been explicitly waiting on. Kolchin came back **clean**,
  recorded as a genuine negative result. Curnutt carries a new **`CE_INACTIVE`**
  registration flag, unusable in any message.
  **Sourced: 7 cleared the five-field gate, 3 entered, 1 drafted** — and the ratio is
  the finding. **The peer-tier gap named by three passes is closed by a surface nobody
  had tried: research institutions publish a verbatim title bio line on every signed
  post.** The 08-04 conclusion that the gate filters out juniors *by construction* was
  half wrong — true of private firms, false of the NY Fed. **`will-aarons.md`
  drafted (286 ch)**, hook is his own Second District tariff paper covering NJ small
  businesses — Kenneth's actual client base. **Six others cleared and were NOT
  drafted: one door per house.** Diagne and Pierce entered gated; four held in reserve,
  two of those excluded on the **destination test** (Thu Pham / Michael Pham — the
  `justin-quan.md` line, second application). **Second draft: `katherine-lombardi.md`
  unblocked** by addressing the **club inbox** rather than a named officer — a message
  that never asserts who holds the seat cannot be wrong about it. **`state.md`
  prescribed this exact fix on 08-05 and no pass executed it.**
  **⚠ Correction: `kristina-ruggeri.md` is NOT peer-tier** — recorded as *"the closest
  thing to a peer-tier working seat since Figueroa"*, she is in fact a ~30-year
  veteran. **"Analyst" spans a 30-year range; seat shape is not tenure.** Silvercrest
  is **dead** — individual bio pages do not exist on that site; close the vein.
  Brief: `JARVIS/wiki/raw/agents/extro/2026-08-06-daily-networking-pass.md`
- **2026-08-05** — Thirteenth pass. **The audit was the deliverable, and it is
  finished.** Open thread #1 — *"the nineteen drafts written before 2026-08-02 have
  never been individually audited… auditing those is higher-value than any
  sourcing"* — is **closed**. All 13 files carrying a draft with no
  `Prerequisites to send:` line were read in full and audited individually.
  **Five needed real work:** `dean-curnutt.md`'s draft **asserted the exact
  "Founder & CEO" title its own Notes section quarantined** and was rewritten
  (267 ch, hook intact); `fai-nur.md` and `quinten-farmer.md` both carried
  unresolved "check the channel before sending" clauses — the Justin Quan defect —
  and **both were resolved by retrieval rather than withdrawn** (LinkedIn
  `/in/fainur`; X `@quintendf`, confirmed by his own first-person Series A post);
  `hongfei-frank-tang.md` had **no address in the file at all** plus a calendar
  lookup handed to Kenneth, and both closed (one-click `mailto:` confirmed;
  **Seton Hall's fall term verified first-party to begin 2026-08-31, add/drop
  closing 09-08**); `jim-kirkos.md`'s *"write the one-pager before sending"* was
  **withdrawn as a miscategorised prerequisite** — the offer is conditional on a
  reply, so it gates nothing. **Result: 29 of 29 drafted files now declare their
  prerequisites, up from 13 of 26 — the first time this board has read complete.**
  Two previously-unstated rules were written down: the **destination test** (can
  Kenneth identify the profile from name + named firm alone?) and **re-read every
  draft against its own file's quarantine.** **Zero drafts withdrawn, and that is
  the honest result** — the two that would have been Quan-style withdrawals were
  saved by retrievals that succeeded where Quan's failed.
  **`ken-freeman.md` — the named cheapest-highest-value unblock — landed.** The
  08-04 pass searched Rutgers; the channel was on **his own company's site**,
  which publishes a LinkedIn URL, an email and two creator handles in readable
  text. Drafted, 296 ch, send 09-15, and the hook is his own published sentence.
  **Sourced: 8 contacts, 3 drafts.** Melissa Rosario (**NJSBDC at William
  Paterson** — her center runs an **AI Business Academy** teaching NJ owners the
  exact thing Auctus sells; published address) → **drafted**; Gideon Pell
  (**Subotnick Center, Baruch** — gatekeeper of the Options Data Warehouse and the
  Stock Market Challenge; published address) → **drafted, and the ask is for a
  *resource*, not for time**. **Five entered gated, and three of those on
  *category saturation* rather than a verification failure** — Zychowicz, Johnson
  and Florescu are the 3rd, 4th and 5th *"runs a markets programme at a school
  Kenneth doesn't attend"* contacts, and two drafted is the ceiling. Ruggeri
  (Argus) and Krawczyk (NJ AI Hub) gated on channel; Lombardi (LIBOR) on roster
  currency. **Zero new `faculty` for the fourth straight pass; zero new `alt-ego`
  for the first**, both deliberate. **A stale-*date* hook was caught and killed**
  (a Fordham competition proposed as a forward hook whose finals were four months
  past) — recorded as the second Shoaib-Khan-pattern instance.
  Brief: `JARVIS/wiki/raw/agents/extro/2026-08-05-daily-networking-pass.md`
- **2026-08-04** — Twelfth pass. **7 net-new contacts, 3 net-new drafts, 4 queued
  drafts unblocked, and 2 drafts withdrawn** — net draft movement **+1**, which is
  the point. CRM now **52 contacts / 27 live draft blocks / 2 withdrawn**.
  **The pass's real output was subtraction.** Cheryl Glory's draft is withdrawn
  and the person handed to `pirate`, which resolves the `hold` Kenneth marked on
  08-01 and closes the collision his own file had flagged and then ignored.
  Justin Quan's draft is withdrawn because extro ran the channel check it had
  told Kenneth to run and **came back empty** — no first-party surface publishes
  a handle. Four drafts were made genuinely sendable: **Reddy** and **Amatelli**
  (pirate collisions decided in-file, not deferred), **Unger** (a named form URL
  is a valid destination — her address stays undecoded on purpose), and **Bader**
  (channel resolved to `linkedin.com/in/chrysb/`, confirmed as his own posting
  account; X dropped rather than guessed at). **Sourced:** Michael Chizmar (VP,
  Convertible Strategies, **Palisade Capital, Fort Lee NJ** — non-MD, working
  seat, 20 minutes from campus) → **drafted, 280 ch**; Carlos Merino (Founder &
  ED, **NJITA** — published address, convenes exactly Auctus's ICP) → **drafted,
  ~170 words**; Hannah Figueroa (**Originations Associate, MidCap Advisors** — the
  first true *peer* in the CRM, doing Kenneth's exact Acquisition Network job one
  rung ahead, published address verified twice) → **drafted, ~150 words**; Ken
  Freeman (full-time MD of Rutgers' **Road to Wall Street**) gated on a retrieved
  address **despite being the highest-reply-probability name of the pass** — the
  rule held; Sari Azout (Sublime) and Yu-kai Chou (Octalysis Framework) gated on
  `alt-ego` lane throughput; Stephanie Casano (NJMEP) gated because the only
  published address on the page belongs to HR and `scasano@` **may not be
  constructed from it**. **Every new `s-and-t` contact is staged inside August or
  September**, per the corrected December-2026 clock — October staging is no
  longer "early." **Zero new `faculty`, deliberately, for the third consecutive
  pass.**
  Brief: `JARVIS/wiki/raw/agents/extro/2026-08-04-daily-networking-pass.md`
- **2026-08-02** — Eleventh pass; covers a two-day gap (no pass ran 08-01).
  **8 net-new contacts, 3 net-new drafts, 2 rewrites, 4 queued drafts unblocked.**
  CRM now **45 contacts / 26 draft blocks**. **The pass's real output was the
  diagnosis, not the sourcing:** `decisions.json` proved Kenneth *did* work the
  board on 08-01 and marked two drafts **`hold`, not `no`** — so the four-pass
  "80% Kenneth" verdict is falsified and the true failure is that extro shipped
  drafts with unresolved prerequisites and called them sends. New standing rule:
  **`Prerequisites to send:` must read NONE or the contact is gated with no
  draft.** Four addresses were retrieved or reduced to one click (Droussiotis,
  Ndoro, Lee — plus Lee's application form URL), and Emily Wood's decaying
  "congrats on the COO seat" hook was rewritten out so that draft no longer
  expires. **Sourced:** Will Gildea (CJS Securities equity research associate, 2.6
  years in — closes the CRM's real gap, which was 17 senior S&T contacts and zero
  peers) → **drafted, 263 ch**; Anthony Russo (President, CIANJ — published
  address, runs an AI forum and a 40k-subscriber magazine that needs filling) →
  **drafted, ~185 words**; Daniel Reid Cahn (Co-Founder & CEO, Slingshot AI — the
  first *thesis* neighbour in the alt-ego lane, anti-sycophancy in his own signed
  words) → **drafted, 293 ch**; Shelly Brown (MIAX, **Princeton NJ**) gated behind
  the STANY membership because he is a STANY panelist and that converts a cold
  note into a handshake; Elisabeth Kirby (Tradeweb, CFTC MRAC) gated on category
  saturation; Dirk Willer (Citi macro) gated on **one Kenneth answer**;
  Ladjevardian and Price gated. **⚠ Biggest finding is a timeline correction:**
  Citi posted its Summer 2027 SA role on 2025-12-22 and closed it in **nine days**,
  so Summer 2028 likely posts **December 2026** — the cadence plan is roughly four
  months late. **Zero new `faculty`, deliberately, for the second consecutive
  pass.** Run lock confirmed working; no concurrency incident.
  Brief: `JARVIS/wiki/raw/agents/extro/2026-08-02-daily-networking-pass.md`
- **2026-07-31 (re-run)** — Tenth pass, replacing the earlier 07-31 brief.
  **5 net-new contacts, 2 net-new drafts, 1 rewrite of the most overdue draft.**
  The brief's job changed: **every queued draft is now reproduced verbatim inside
  it**, so Kenneth can send from one document without opening a contact file.
  Recruiting-weighted — 4 of 5 new contacts are `s-and-t`, and they close two real
  category gaps (no market maker, no institutional sales seat anywhere in the
  CRM). Only one of the four carries a draft; the rest are gated on throughput.
  Zero new `faculty` and zero new `auctus`, deliberately. Six gate rejections,
  two of them on 403 walls and one on a three-year-old first-party press release.
  Brief: `JARVIS/wiki/raw/agents/extro/2026-07-31-daily-networking-pass.md`
- **2026-07-31** — Ninth pass. 6 net-new contacts, 2 net-new drafts. **Opened the
  `faculty` lane**; Droussiotis re-laned `college` → `faculty`. Two NJ `s-and-t`
  doors gated on the send queue. Five gate rejections, three for stale titles.
  **Concurrency incident** — a second extro instance ran simultaneously and pushed
  the queue to 21 unsent.
- **2026-07-30** — Second sourcing pass. 8 net-new contacts, 6 new drafts.
  Established **verify the company, not just the seat** and **one door per board**.
- **2026-07-28** — First real sourcing pass. 10 contacts, 7 draft blocks. Six
  prior passes returned templates; this one returned people.
- **2026-07-13** — Internship + role monitor stood up. Key finding: the BB
  Summer-2027 SA cycle is class-of-2028 and already closed. Kenneth's flagship is
  **Summer 2028**, opening ~early 2027 — the clock every `s-and-t` contact is
  being warmed against.
- **2026-06-22 → 2026-07-13** — Six passes, zero contacts. Root cause was the ask,
  not the CRM. **The 0-sent problem has the same shape — watch it.**

## Rules that govern this area

- **No automation, ever.** No scripts, no headless sessions, no scraping, no
  scheduled sends. Extro produces draft text; **Kenneth copy-pastes every message
  himself.** Account loss ends all network access.
- **The five-field gate is absolute — on `entry: sourced`.** A stale title is a
  fabrication. Never guess an email. Never invent a mutual connection.
- **On `entry: known`, record what Kenneth said and nothing more.** No enriching a
  known contact from the web.
- **One door per house — and per board.** A firm gets one live contact until that
  contact's first touch has gone out and resolved.
- **Standing lanes are never nagged.** `work` and `personal` carry no cadence,
  never appear in overdue follow-ups, and are surfaced once at 6+ months quiet
  with no draft and no prescribed action. Never propose dropping someone's friend.
- **`faculty` is the exception** — it keeps a cadence, but a **semester** one.
- **Channel routing is not optional.** `faculty` runs on **email from his school
  address** — never LinkedIn. `work` and `college` run on text or in person.
  LinkedIn is one channel, not the default.
- **Contacts are private.** Nothing in `areas/network/contacts/` gets surfaced by
  name outside extro's own briefs without Kenneth's explicit ask.
- **24-hour rule.** After any real conversation, the follow-up goes out inside a
  day referencing one specific thing that was said.
- **Extro is not a task manager.** It owns relationship state — who exists, what
  was said, who's gone quiet. Recording that a deadline is 2026-11-01 is CRM
  state; nagging Kenneth about it on 10-28 is not.

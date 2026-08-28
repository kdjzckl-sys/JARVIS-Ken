---
agent: extro
mode: campaign
date: 2026-08-27
network: mixed
people_count: 12
top_priority: Kevin McPartland — the only contact sourced today with a retrieved channel, and the only one staged
---

# Daily networking pass — 2026-08-27

**Sends ever: 0.** Seventeenth consecutive pass. That is the line and it is not elaborated.

## ⛔ THE HEADLINE — the commissioned repair target was wrong by 6x, and the reason it was wrong is worse than the number

This pass was commissioned to find and rewrite **~24 expired drafts** among the 88 files 14+
days old, extrapolated from the 08-26 finding that 4 of 15 overdue drafts had died on dates
extro itself wrote into them.

**The disk says 4, not 24.** Swept mechanically across all **91** files 14+ days old:

| | Count |
|---|---|
| Files 14+ days old | 91 |
| Carrying an absolute meeting-window in draft text | **6** |
| **Already expired as of 2026-08-27** | **4** |
| Explicit `Hook expiry:` field dates already past | **3** |

**The 4/15 → ~24/88 extrapolation assumed the overdue bucket was representative. It is not.**
The overdue bucket is enriched for dated drafts *by construction* — a draft with a date in it
is a draft someone felt urgency about, and urgency is why it got an early send date, which is
why it is now overdue. **Extrapolating a rate measured on the overdue set onto the whole file
base overstated it by about 6x.** Recorded because this is the fourth consecutive pass in which
the board's headline number meant something other than it said.

### And the real defect is not the count — it is that the detector lies

**Three of the six dated drafts declared `Hook expiry: NONE` while carrying a hard date in the
message body.**

| File | Declared | Actual expiry hiding in the body |
|---|---|---|
| `peter-wakiyama.md` (the **2026-08-26 DEAD HOOK repair**) | `NONE` | *"the week of September 14"* → **2026-09-18** |
| `matt-schlindwein.md` (draft) | `NONE` | *"Open week of Sep 8"* → **2026-09-12** |
| `matt-schlindwein.md` (follow-up) | `NONE` | *"the week of Sep 22"* → **2026-09-26** |

> **A scan of the `Hook expiry` field — the exact check the 08-26 pass commissioned as "the
> pass's real deliverable" — would have reported all three clean.** The field is a metadata
> value that was *asserted* rather than *derived from the string it describes*. **This is the
> same class of defect as the three fabricated character counts**, and it was sitting inside
> the machinery built to prevent the defect it describes.
>
> ⇒ **The hook check must parse the draft text, not read the field.** It is still deterministic
> and still needs no model — it just has to look at the artifact instead of the label.

### The 08-26 repair re-committed the defect it was repairing

`tendai-ndoro.md` was classified DEAD HOOK on 08-26 and "repaired" by swapping *"the week of
Aug 24"* for *"the week of September 21"*, with a **new** hook expiry booked at 2026-09-25.

> **That is not a fix. It is the same failure with a later fuse, scheduled by the repair.**
> The file has now decayed twice on a date extro chose, and the second decay was put in the
> calendar by the process meant to stop it.

**The rule this pass applies and the previous one did not: a first-touch ask may not contain an
absolute date.** A relative window is exact at the moment of sending and can never name a week
that has already passed.

### One more expiry class nobody had named: the second clock in the same sentence

Three drafts closed with *"to see whether it fits your **fall** calendar."* **"Fall calendar"
stops parsing at the end of the fall term** — a slower, quieter expiry sitting inside the same
sentence as the fast one, and invisible to any date-parser. Replaced with *"programming
calendar"* on `tendai-ndoro.md` and `laurence-saul.md`.

---

## (A) REPAIR — 7 drafts repaired across 7 files

| # | File | Lane | Was | Now | Status when found |
|---|---|---|---|---|---|
| 1 | `tendai-ndoro.md` | `auctus` | *"20 min the week of September 21"* (08-26 re-date) | *"20 minutes in the next two weeks ... your programming calendar"* | **expired 08-28, practical send-by 6d gone** |
| 2 | `peter-wakiyama.md` | `auctus` | *"Worth 15 minutes the week of September 14?"* under a **false** `Hook expiry: NONE` | *"in the next couple of weeks"* | **mislabelled; would have died 09-18 unwatched** |
| 3 | `matt-schlindwein.md` (draft) | `auctus` | *"Open week of Sep 8"* under a **false** `NONE` | *"Open most weeks"* — **278 ch** | mislabelled |
| 4 | `matt-schlindwein.md` (follow-up) | `auctus` | *"15 min the week of Sep 22"* in an **accept-triggered** message | *"in the next two weeks"* | **absolute date in a reply-triggered draft** |
| 5 | `abe-kasbo.md` | `auctus` | *"15 min the week of Sept 28"* | *"15 min, most weeks work?"* — **295 ch** | live, honest label, still doomed |
| 6 | `laurence-saul.md` | `auctus` | *"15 minutes the week of Sept 21 ... the fall calendar"* | *"in the next two weeks ... your programming calendar"* | **8 days old — the defect is being written into NEW drafts** |
| 7 | `vina-reddy.md` + `aubrey-amatelli.md` | `s-and-t`, `college` | dead Variant A still the headline draft, with a routing table that had no live branch | **Variant A retired, durable version promoted to primary** | expired 08-21, 6 days dead |

**Two findings inside the repair work:**

⚠ **`laurence-saul.md` is the most important of the seven and it was nearly missed.** It was
**sourced 2026-08-24** — three days before this pass — and therefore fell *outside* the 14-day
sweep window the commission specified. It already carried a hard 2026-09-25 expiry under a
label that said only `SOFT`. **The defect is not a legacy problem being cleaned up. It is being
written into new drafts as they are created**, which means a one-time sweep cannot fix it and
only a rule can.

✅ **`abe-kasbo.md` was the one file whose expiry label was honest** — it recorded 2026-10-02,
computed a practical send-by of 2026-09-25, and was right on both. **It was still on a path to
expire.** An accurate warning is not a fix: **the four drafts that actually died in this CRM
died with their expiry dates written correctly in the file above them.**

### ✅ Verification — the class is eliminated

Re-swept after the repairs, excluding sections marked RETIRED/SUPERSEDED:

> **Absolute meeting-windows remaining in live draft text: 0.**

Every character count written this pass was derived with `len()` against the literal string
**before** the number was typed. Kasbo **295**, Schlindwein **278**, Hoffstein **293**, Kinak
**286**, Mittal **276**, Gellasch **273** — all ≤ 300, all verified against file bytes after
writing.

---

## (B) THE CORRECTED STAGED-SEND COUNT — commissioned by the 08-26 pass, delivered

Re-derived from disk, 2026-08-27:

| Line | Count |
|---|---|
| Contact files (excl. README) | **138** |
| Carrying a real `next_touch` date | 86 |
| − simultaneously `blocked_by` (scheduled **and** forbidden) | −5 |
| **SENDABLE STAGED** | **81** |
| — of which already overdue, date passed, unsent | **18** |
| — future-dated | **63** |
| **− carrying an expired draft (post-repair)** | **−0** |
| **CORRECTED STAGED-SEND COUNT** | **81** |

**The board said 83 and expected ~24 to come off it. The honest number is 81, and the
deduction was 4, not 24 — all four of which are now repaired rather than deducted.**

> **Six passes have argued the cut and the cap against a number nobody had derived. The number
> was never badly wrong. The *reason* given for re-deriving it was.** The queue is not inflated
> by two dozen dead drafts; it is 81 real, sendable, written messages, none of which has ever
> been sent.

**The five blocked-and-staged contradictions are unchanged** and still make the raw figure
ambiguous by five: `annie-seelaus`, `bill-cody`, `ionut-florescu`, `joseph-sellitto`,
`mark-schild`.

### Capacity, per ISO week — this is why only one contact was staged today

Only **two** of the seventeen weeks to year-end have room under the 2/week cap:

| W35 | W36 | W37 | W38 | W39 | W40 | W41 | W42 | W43 | W44–W46 | W47 | W48–W50 | W51 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 ✅ | 7 | 7 | 7 | 7 | 4 | 5 | 3 | 5 | 2 | 3 | 2 | 1 ✅ |

**W51 had exactly one slot. It went to the one contact sourced today that has a channel.**

---

## (C) SOURCE — 5 entered, all `s-and-t`, all gate-clean, all durable-hooked

**Every hook below is a seat, a published body of work, a podcast, or a stated view. Not one is
anchored to a dated future event** — the direct fix for the finding above, applied at sourcing
rather than at repair.

| Person | Firm | Seat, verbatim | Durable hook | Channel | Staged |
|---|---|---|---|---|---|
| **Kevin McPartland** | Coalition Greenwich | *"Head of Research for Market Structure & Technology"* | Owns a standing research franchise; testified before Senate Banking and the CFTC | ✅ **`kevin@kevinonthestreet.com`** — plaintext on his own site, 2 retrievals | **2026-12-15** |
| **Corey Hoffstein** | Newfound Research | *"CEO & Chief Investment Officer"* | **Hosts *Flirting with Models*** — 126 eps since 2018 — and writes the research it grew from | none retrieved | none |
| **Mehmet S. Kinak** | T. Rowe Price | *"Global Head, Equity Trading"* | **A sitting head of equity trading who publishes a stated view** (Q3 2026 *Metamorphosis*) | none retrieved | none |
| **Hitesh Mittal** | BestEx Research | *"Founder & CEO"* | Ran AQR's global trading desk, built ITG's algo business; firm publishes open execution research | none retrieved | none |
| **Tyler Gellasch** | Healthy Markets Association | *"President and CEO"* | Drafted Dodd-Frank provisions as Senate counsel; ex-counsel to SEC Comm. Kara M. Stein | none retrieved | none |

### ⛔ TWO STALE TITLES CAUGHT AT THE GATE — from third-party pages, in one pass

- **Kinak** — `sifma.org/people/mehmet-kinak` prints *"Global Head of Systematic Trading and
  Market Structure."* T. Rowe's **own** bio prints *"Global Head, Equity Trading."* **Different
  jobs, and search summaries repeat the stale string.**
- **Gellasch** — a conference speaker page prints *"Executive Director."* The org's own page
  prints *"President and CEO."*

> **Third and fourth confirmations, after the Cajigal press-release collision and the MBCNY
> club-office trap, that a third-party page is never a seat source.** In both cases the firm's
> own page won and **the draft names no title at all** — the fifth and sixth applications of
> reference-the-remit-not-the-title, now the most load-bearing drafting habit on this board.

### ⛔ THE SAME CONSTRAINT ON THREE OF FIVE — institutions publish research without bylines

`healthymarkets.org/publications`, `bestexresearch.com/insights` and Coalition Greenwich's
report listings **all publish research with no author attribution.** Three files in one pass
therefore carry the same quarantine: **reference the firm's research, never "your paper."**

> **A hook built on assumed authorship is a fabrication that the author is uniquely positioned
> to correct.** Same shape as `michael-gormally.md`'s page-state assertion — the one person
> guaranteed to notice is the person being written to.

### ⚠ The altitude problem, stated rather than hidden

**Four of five are CEO or global-head level.** That is not enthusiasm, it is a selection
artifact: **durable published hooks skew senior, because publishing is what senior people do
in public.** The trades are honest in consequence — none of the five first touches asks for a
meeting. **Every one asks a single question and offers a two-sentence answer as sufficient.**
`hitesh-mittal.md` and `tyler-gellasch.md` are `medium` priority with the weak trade written
into the file rather than talked around.

**Next sourcing pass should bias to buy-side trading-desk VPs and university student-fund
directors** — closer to Kenneth's altitude, thinner published-hook density, worth the trade.

### One-door and lane discipline held

No duplicates, no firm collisions — all five firms are new houses (checked by grep across the
CRM). ⚠ **Kinak sits on SIFMA's people page and `katie-kolchin.md` is a live SIFMA contact** —
flagged hard in-file: **approach Kinak on his T. Rowe seat only, never via SIFMA.** Same
handling as the `kimberly-russell.md` / STA flag. **No `pirate` overlap** — none of the five
has a Seton Hall tie, so no Hall Street Fund ask is in play.

✅ **The Healthy Markets general inbox was refused** — it is a front door for member
institutions and press, and a student writing to it is off-purpose. **Fourth application of the
`info@wallstreetbound.org` vs `info@pzena.com` discriminator: who the front door is for.**

---

## Integrity sweeps

- ✅ **Schema: 138/138 parse clean.** Zero repairs needed.
- ✅ **`blocked_by` orphan check: clean.** No door-holder is dead.
- ✅ **`sends_ever` re-derived from disk: `first_touch` empty on 138 of 138.**

⚠ **The 08-26 pass cites a brief that does not exist.** `areas/network/state.md` closes its
READ FIRST (13) block with `Brief: JARVIS/wiki/raw/agents/extro/2026-08-25-daily-networking-pass.md`.
**A repo-wide `find` returns nothing** — not in `JARVIS/wiki/`, not stranded in the root `wiki/`
tree, nowhere. **The pass that produced the CRM's most-cited current finding left no artifact
behind it.** Recorded, not repaired — extro will not reconstruct a brief it did not write.

---

## ⛔ Still unmade, and all three are Kenneth's — eighth week on the third

1. **The `michael-giordano.md` question — fifth pass carrying it.** Did that 2026-08-20
   LinkedIn note go out? One sentence settles whether this board's headline number is true.
2. **The cut.** 22 files, staged 2026-08-19, **unapplied on day 8.** ⚠ **And the re-scope
   proposed on 08-26 — "cut every draft whose written date has passed" — turns out to be a set
   of four, all now repaired instead.** The cut is back to being a judgement about which
   relationships to abandon, which is Kenneth's call and not a computation.
3. **`entry: known` — EIGHTH week, 0 of 138.** `work`: 0. `personal`: 0. **This pass verified
   five more strangers' job titles, caught two stale ones, and still holds nothing about anyone
   Kenneth saw last week.** Three fields and one sentence per person. **Six people, fifteen
   minutes, once.**

## Next pass — ranked

1. **Rewrite the hook check to parse draft text, not the `Hook expiry` field.** Three of six
   dated drafts had a false `NONE`. The field-based check the 08-26 pass called "the pass's real
   deliverable" would have caught none of them. Deterministic, no model, no retrieval.
2. **Apply the rule at drafting time, not at sweep time.** `laurence-saul.md` was 8 days old and
   already broken. A sweep cannot outrun a generator.
3. **Fetch `nasdaq.com/authors/phil-mackintosh` FIRST, longer timeout.** Third pass carrying
   this; still the best untouched NEW LIVE EVENT candidate on the board.
4. **Re-run `events.sifma.org` mid-September** for the Nov 17–18 program.
5. **Playwright: `rseelaus.com`, `chathamwealth.com`, `moneymarketeers.org`.** Interactive only.
6. **Get a first-party Trivium page for Emily Wood's COO seat** — 30-day gap, fifth pass.
7. **Bias next sourcing to desk-level VPs and student-fund directors**, not more global heads.

### Surfaces — new dead entries, 2026-08-27

⛔ `icgn.org` **403** (add to walled list) · `agriculture.house.gov/uploadedfiles/*` **403**
(House committee PDF uploads block fetches; assume `financialservices.house.gov` too) ·
`thinknewfound.com/about-us` **404** (Newfound publishes no team page on its own domain) ·
`bestexresearch.com/research` **404** (live path is `/insights`) ·
`kevinonthestreet.com/contact` **404** (email is on the homepage).

⚠ **Retrieved but unusable as authorship hooks:** `healthymarkets.org/publications` and
`bestexresearch.com/insights` — both list reports with **no author names**.

---

**Nothing was sent, queued, scheduled or automated on any channel. No LinkedIn action of any
kind was taken. Kenneth sends every message himself, by hand. `compass.md`, `memory.md` and
`decisions/` were not touched.**

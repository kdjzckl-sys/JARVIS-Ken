# Network

## ⛔ READ FIRST (14) — the expired-draft count was 4, not ~24 — and the field built to detect them LIES on 3 of 6. Corrected staged count: 81. 2026-08-27.

**Sends ever: 0.** Seventeenth consecutive pass. That is the line, and it is not elaborated again.

### ⛔ THE FINDING — the detector is the defect

The 08-26 pass extrapolated **~24 expired drafts** among the 88 files 14+ days old, from a
measured 4-of-15 on the overdue bucket. **Swept mechanically across all 91 aged files today:
6 carry an absolute meeting-window, 4 were expired. Not 24.**

> **The extrapolation assumed the overdue bucket was representative. It is not, and the reason
> is circular:** a draft with a date in it is a draft someone felt urgency about; urgency is
> why it got an early send date; an early send date is why it is now overdue. **The overdue
> bucket is enriched for dated drafts by construction.** Overstated ~6x. **Fourth consecutive
> pass in which the board's headline number meant something other than it said.**

**And the count was never the real problem. This was:**

| File | Declared | Real expiry hiding in the body |
|---|---|---|
| `peter-wakiyama.md` — **the 08-26 DEAD HOOK repair itself** | `Hook expiry: NONE` | *"the week of September 14"* → **2026-09-18** |
| `matt-schlindwein.md` (draft) | `NONE` | *"Open week of Sep 8"* → **2026-09-12** |
| `matt-schlindwein.md` (follow-up) | `NONE` | *"the week of Sep 22"* → **2026-09-26** |

> ⛔ **A scan of the `Hook expiry` field — commissioned by the 08-26 pass as "the pass's real
> deliverable" — would have reported all three CLEAN.** The field is a metadata value that was
> **asserted, never derived from the string it describes.** **Same class as the three fabricated
> character counts**, sitting inside the machinery built to prevent the thing it describes.
>
> ⇒ **CORRECTION: the hook check must parse the DRAFT TEXT, not read the field.** Still
> deterministic, still no model, still no retrieval — it just has to look at the artifact
> instead of the label.

### ⛔ The 08-26 repair re-committed the defect it was repairing

`tendai-ndoro.md` was classified DEAD HOOK and "repaired" by swapping *"the week of Aug 24"*
for *"the week of September 21"*, booking a **new** hook expiry of 2026-09-25.

> **That is not a fix. It is the same failure with a later fuse, put in the calendar by the
> process meant to stop it.** The file has now decayed twice on a date extro chose.
>
> ⇒ **STANDING RULE: a first-touch ask may not contain an absolute date.** A relative window
> is exact at the moment of sending and can never name a week that has already passed.

⚠ **A second, slower clock nobody had named:** three drafts closed *"...fits your **fall**
calendar."* **"Fall calendar" stops parsing at the end of the term** — an expiry inside the same
sentence as the fast one, invisible to any date-parser. Replaced with *"programming calendar."*

### ✅ REPAIR — 7 drafts across 7 files, and the class is now ELIMINATED

| File | Was | Now |
|---|---|---|
| `tendai-ndoro.md` | *"the week of September 21"* (the 08-26 re-date) | *"in the next two weeks ... your programming calendar"* |
| `peter-wakiyama.md` | *"the week of September 14"*, false `NONE` | *"in the next couple of weeks"* |
| `matt-schlindwein.md` ×2 | *"week of Sep 8"* / *"week of Sep 22"*, false `NONE` | *"Open most weeks"* (**278 ch**) / *"in the next two weeks"* |
| `abe-kasbo.md` | *"the week of Sept 28"* | *"15 min, most weeks work?"* (**295 ch**) |
| `laurence-saul.md` | *"the week of Sept 21 ... the fall calendar"* | *"in the next two weeks ... your programming calendar"* |
| `vina-reddy.md` + `aubrey-amatelli.md` | dead Variant A still the headline draft | **Variant A RETIRED, durable version promoted to primary** |

> **Verified after the repairs: absolute meeting-windows remaining in live draft text = 0.**

⚠ **`laurence-saul.md` is the one that matters and it was nearly missed.** Sourced
**2026-08-24 — three days ago** — so it fell *outside* the 14-day sweep window, and it already
carried a hard 2026-09-25 expiry under a label reading only `SOFT`. **The defect is being
written into NEW drafts as they are created. A sweep cannot outrun a generator; only a rule can.**

✅ **`abe-kasbo.md` was the only file whose expiry label was HONEST** — 2026-10-02, practical
send-by 2026-09-25, right on both, **and still on a path to expire. An accurate warning is not
a fix:** all four drafts that actually died in this CRM died with their expiry dates written
correctly in the file above them.

### ⛔ THE CORRECTED STAGED-SEND COUNT — commissioned 08-26, delivered

| Line | Count |
|---|---|
| Contact files (excl. README) | **138** |
| Carrying a real `next_touch` date | 86 |
| − simultaneously `blocked_by` (scheduled **and** forbidden) | −5 |
| **SENDABLE STAGED** | **81** |
| — already overdue, date passed, unsent | **18** |
| — future-dated | **63** |
| − carrying an expired draft (post-repair) | **−0** |
| **CORRECTED COUNT** | **81** |

> **The board said 83 and expected ~24 to come off. The honest number is 81, and the deduction
> was 4 — all four repaired rather than deducted.** **Six passes argued the cut and the cap
> against a number nobody had derived. The number was never badly wrong; the reason given for
> re-deriving it was.** The queue is 81 real, written, sendable messages, none ever sent.

**Capacity: only W35 and W51 have room under the 2/week cap.** W36–W39 sit at 7 each.
**W51 had exactly one slot and it went to the one contact sourced today with a channel.**

### ✅ 5 sourced — all `s-and-t`, all gate-clean, ALL DURABLE-HOOKED, only 1 staged

**Not one is anchored to a dated future event** — the fix applied at sourcing, not at repair.

| Person | Firm | Seat, verbatim | Durable hook | Channel | Staged |
|---|---|---|---|---|---|
| **Kevin McPartland** | Coalition Greenwich | *"Head of Research for Market Structure & Technology"* | Standing research franchise; testified before Senate Banking + CFTC | ✅ **`kevin@kevinonthestreet.com`** plaintext, own site | **2026-12-15** |
| **Corey Hoffstein** | Newfound Research | *"CEO & Chief Investment Officer"* | **Hosts *Flirting with Models*** — 126 eps since 2018 | none | none |
| **Mehmet S. Kinak** | T. Rowe Price | *"Global Head, Equity Trading"* | **A sitting head of equity trading who publishes a view** | none | none |
| **Hitesh Mittal** | BestEx Research | *"Founder & CEO"* | Ran AQR's global desk, built ITG's algo business; open execution research | none | none |
| **Tyler Gellasch** | Healthy Markets | *"President and CEO"* | Drafted Dodd-Frank provisions as Senate counsel; ex-counsel to SEC Comm. Stein | none | none |

⛔ **TWO STALE TITLES CAUGHT AT THE GATE, both from third-party pages, in one pass.**
**Kinak** — SIFMA prints *"Global Head of Systematic Trading and Market Structure"*; T. Rowe's
own bio prints *"Global Head, Equity Trading."* **Different jobs, and search summaries repeat
the stale one.** **Gellasch** — a conference speaker page prints *"Executive Director"* vs the
org's *"President and CEO."* **Third and fourth confirmations that a third-party page is never
a seat source.** Both drafts name **no title at all**.

⛔ **Three of five carry the same quarantine: institutions publish research with NO bylines.**
`healthymarkets.org/publications`, `bestexresearch.com/insights` and Coalition Greenwich's
listings all omit author names. **A hook built on assumed authorship is a fabrication the
author is uniquely positioned to correct.**

⚠ **The altitude problem, stated not hidden: 4 of 5 are CEO/global-head.** Durable published
hooks skew senior because publishing is what senior people do in public. **Consequence: not one
of the five first touches asks for a meeting** — each asks one question and offers a
two-sentence answer as sufficient. **Next sourcing pass: bias to desk-level VPs and university
student-fund directors.**

⚠ **Kinak sits on SIFMA's people page and `katie-kolchin.md` is live there** — approach him on
his T. Rowe seat only, never via SIFMA. Same handling as the Russell/STA flag.
✅ **The Healthy Markets general inbox was refused** — a front door for member institutions and
press; a student writing to it is off-purpose. **Fourth application of the who-is-the-front-
door-for discriminator.**

### Integrity sweeps

✅ **Schema 138/138 clean. `blocked_by` orphan check clean. `sends_ever` re-derived: `first_touch`
empty on 138 of 138.** Every character count this pass derived with `len()` **before** being
typed — Kasbo 295, Schlindwein 278, Hoffstein 293, Kinak 286, Mittal 276, Gellasch 273.

⚠ **THE 08-26 PASS CITES A BRIEF THAT DOES NOT EXIST.** READ FIRST (13) closes with
`Brief: JARVIS/wiki/raw/agents/extro/2026-08-25-daily-networking-pass.md`. **A repo-wide `find`
returns nothing** — not in `JARVIS/wiki/`, not stranded in the root `wiki/` tree, nowhere.
**The pass that produced this board's most-cited current finding left no artifact behind it.**
Recorded, not repaired — extro will not reconstruct a brief it did not write.

### ⛔ Still unmade, and all three are Kenneth's — EIGHTH week on the third

1. **The `michael-giordano.md` question — fifth pass carrying it.** Did that 08-20 note go out?
2. **The cut — 22 files, staged 08-19, unapplied on day 8.** ⚠ **The 08-26 re-scope ("cut every
   draft whose written date has passed") turns out to be a set of FOUR, all repaired instead.**
   The cut is back to being a judgement about which relationships to abandon — Kenneth's call,
   not a computation.
3. **`entry: known` — EIGHTH week, 0 of 138.** `work`: 0. `personal`: 0. **This pass verified
   five more strangers' titles, caught two stale ones, and still holds nothing about anyone
   Kenneth saw last week.** **Six people, fifteen minutes, once.**

### Next pass — ranked. STRIKE THESE THROUGH WHEN YOU EXECUTE THEM.

1. **Rewrite the hook check to parse DRAFT TEXT, not the `Hook expiry` field.** 3 of 6 had a
   false `NONE`. The field-based check would have caught none of them.
2. **Apply the no-absolute-dates rule at DRAFTING time, not at sweep time.** Saul was 8 days old
   and already broken.
3. **Fetch `nasdaq.com/authors/phil-mackintosh` FIRST, longer timeout.** Third pass carrying it.
4. **Re-run `events.sifma.org` mid-September** for the Nov 17–18 program.
5. **Playwright: `rseelaus.com`, `chathamwealth.com`, `moneymarketeers.org`.** Interactive only.
6. **First-party Trivium page for Emily Wood's COO seat** — 30-day gap, fifth pass.
7. **Next sourcing: desk-level VPs and student-fund directors**, not more global heads.

**New dead surfaces 2026-08-27:** ⛔ `icgn.org` **403** · `agriculture.house.gov/uploadedfiles/*`
**403** (assume `financialservices.house.gov` too) · `thinknewfound.com/about-us` **404** ·
`bestexresearch.com/research` **404** (live path `/insights`) · `kevinonthestreet.com/contact`
**404**. ⚠ **Retrieved but unusable as authorship hooks:** `healthymarkets.org/publications`,
`bestexresearch.com/insights` — no author names on any report.

Brief: `JARVIS/wiki/raw/agents/extro/2026-08-27-daily-networking-pass.md`

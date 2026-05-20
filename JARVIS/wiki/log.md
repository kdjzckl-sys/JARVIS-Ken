# Log

Chronological, append-only. Ingests, syntheses-filed-back-from-query, and lint passes. Loose Q&A does not appear here.

Entry format — keep the `## [YYYY-MM-DD] <action> | <subject>` prefix consistent so the log stays grep-able: `grep "^## \[" log.md | tail -10`.

Actions: `ingest`, `synthesis`, `lint`, `rename`, `schema-update`.

---

## [2026-05-18] schema-update | initial wiki bootstrap

- Created `wiki/` skeleton: `raw/{web,agents,assets,manual}`, `pages/{entities,people,concepts,sources,syntheses}`.
- Wrote `CLAUDE.md` schema (ingest, query, lint workflows; frontmatter; linking; voice).
- Wrote `Home.md`, `index.md`, `log.md`.
- Seeded stub pages: `auctus-systems-and-ops`, `alt-ego`, `kenneth`, plus concept hubs `gtm`, `sales-and-trading`, `strength-training`, `philosophy`, `psychology`.
- Connected the wiki to JARVIS via a new section in the root `CLAUDE.md`. Subagent research outputs route to `raw/agents/<agent>/`.

## [2026-05-18] schema-update | setup doc + migrate orphan clipping

- Wrote `wiki/SETUP.md` — Obsidian vault root, Web Clipper destination (`wiki/raw/web`, filename `{{date}}-{{title|slug}}`), `Ctrl+Shift+D` attachment hotkey, agent and manual flows, end-to-end verification.
- Moved orphan clipping out of inner starter vault (`JARVIS/JARVIS/Clippings/`) into `raw/web/2026-05-18-waiting-for-motivation-rethink.md`. Not yet ingested.
- Flagged inner `JARVIS/JARVIS/` folder as a leftover starter vault — Kenneth to decide whether to delete or ignore.

## [2026-05-18] schema-update | wiki relocated under JARVIS/

- Moved `wiki/` from JARVIS repo root → `JARVIS/wiki/` (now lives inside the Obsidian vault root, not as a sibling of it).
- Updated path references: root `CLAUDE.md` §4a (all `wiki/...` → `JARVIS/wiki/...`), `SETUP.md` (vault root + Web Clipper destination clarified), `kenneth.md` cross-links to compass/memory (depth bumped to four `..`), `wiki/CLAUDE.md` decisions-link example (depth bumped).
- Obsidian config followed the move: `.obsidian/` now lives at the inner JARVIS vault root with `attachmentFolderPath: wiki/raw/assets` resolving correctly.
- Outer `C:\Users\lionelke\Downloads\JARVIS` is repo root only; vault root is `C:\Users\lionelke\Downloads\JARVIS\JARVIS`.

## [2026-05-18] ingest | Waiting for motivation to strike? Try rethinking that (Topor, Harvard Health, 2022)

- Wrote source page `pages/sources/2026-05-18-waiting-for-motivation-rethink.md` — meaning + SMART; load-bearing claims tagged; scaffolding source, replace when Locke & Latham / Duckworth / Wood-Neal land.
- Created new concept hub `pages/concepts/goal-setting.md` — meaning layer + SMART + mechanics (to-do, accountability, single-task, temptation bundling); notes how JARVIS already implements it (compass → meaning, top-3/focus contracts → SMART).
- Updated `[[strength-training]]` — SMART check: passes S/M/A/R, missing T (no explicit deadline on BF target).
- Updated `[[alt-ego]]` — SMART check: only T partially set ("summer or fall 2026"). S and M empty. Flagged as **highest-leverage gap** the ingest surfaced.
- Updated `[[auctus-systems-and-ops]]` — SMART check: meaning layer solid ("cashflow funds Alt. Ego"), SMART layer empty (no MRR / client count / deal targets).
- Updated `index.md` — added source row, added `goal-setting`, marked source counts on touched pages, sorted concepts alphabetically.

Touched: 7 pages (1 new source, 1 new concept, 3 updated, index, log).

Decision: leave the alt-ego SMART gap as a wiki-only flag. No promotion to `decisions/`.

## [2026-05-18] schema-update | add raw/chats/ + LLM trust rules

- Created `raw/chats/` for exported ChatGPT (and other LLM) conversations.
- Wrote `wiki/CLAUDE.md` §10 — LLM-sourced material. Default trust = speculative; never load-bearing; LLM-only claims live under `## LLM-sourced (unverified)` headings on touched pages, not the main body. Frontmatter spec extended with `llm`, `participants`, `verified` fields.
- Added a "laundering LLM claims as facts" entry to §11 failure modes.
- Updated `raw/README.md` to document the chats bucket.
- Added §4b to `SETUP.md` — extension recommendation (pionxzh/chatgpt-exporter via Tampermonkey), filename convention, triage rule, verify-before-install caveat.

## [2026-05-19] ingest | three sources on ego development (batched) — Cook-Greuter, Loevinger, Daniels 2018

Per Kenneth's batch greenlight ("Just add 3 more articles ingest them"). All three sources were Obsidian Web Clipper drops in `JARVIS/Clippings/` — moved to `raw/web/` with date-prefixed slugs.

**Sources written:**

- `pages/sources/2026-05-19-cook-greuter-edt-summary.md` — Kowalski/Sloww blog summary, every claim quoted from Cook-Greuter. Mature source page; load-bearing for Alt. Ego and EDT hub.
- `pages/sources/2026-05-19-loevinger-ego-development-wiki.md` — Wikipedia. 9 stages + Westen critique. Tertiary but well-vetted.
- `pages/sources/2026-05-19-daniels-2018-enneagram-ego-development.md` — peer-reviewed quasi-experimental study (J. Adult Dev. 25(4)). **Load-bearing.** Read in three chunks due to 38K-token length.

**New concept pages (7):**

- `ego-development-theory` — hub, with the four-component intervention spec and dose-response data
- `loevinger-stages` — E1–E10 codes
- `cook-greuter-stages` — extended 10-stage model + crosswalk to Loevinger
- `meaning-making` — what ego does (operative/affective/cognitive)
- `enneagram` — 9 types, Narrative Tradition, type-vs-stage distinction
- `postconventional-development` — upper-band markers, failure modes, correlates
- `vertical-development` — umbrella; vertical vs horizontal distinction

**New people pages (4):** `jane-loevinger`, `susanne-cook-greuter`, `david-daniels`, `terry-saracino`. All stubs with key publications and roles.

**Updated existing pages (3):**

- `[[alt-ego]]` — **major update**. Stops being just-a-stub; now anchored on EDT with four design constraints (disequilibrating / salient / interpersonal / emotional), the ≥40h dose constraint, the type-vs-stage distinction from Enneagram, and a WUSCT measurement option. Five new open product questions surfaced.
- `[[psychology]]` — current center of gravity is now ego development; reading threads not yet sourced explicitly listed.
- `[[goal-setting]]` — **contradiction with new sources logged.** Added `## Horizontal vs vertical` section: Topor's SMART is horizontal, EDT is vertical, hitting all your SMART goals as an Achiever does not make you a Strategist. Both matter, but they're not the same thing.

**Index:** sources sorted newest-first; entities/people/concepts re-sorted alphabetically; source counts updated.

**Totals:** 17 pages touched (3 new sources + 7 new concepts + 4 new people + 3 updates). This is past the 10-page failure-mode threshold from `CLAUDE.md` §11, hence the explicit diff summary in this log entry.

**Outstanding TODO sources** (now visible across multiple pages): Hy & Loevinger (1996), Cook-Greuter (1999, 2018, 2021), Kegan, Manners et al. (2004), Chandler et al. (2005), Daniels & Price (2009), Riso & Hudson (1999), Bland (2010). Most direct upgrade path: Cook-Greuter's primary papers (replace the Kowalski summary as load-bearing).

## [2026-05-19] ingest | three sources on biomechanics in sport (batched) — Physio-pedia, Pliability, Bryant & Starkey

Per Kenneth's batch greenlight ("Ingest 3 clippings"). All three Web Clipper drops; moved from `JARVIS/Clippings/` to `raw/web/`.

**Sources written:**

- `pages/sources/2026-05-19-physio-pedia-biomechanics-in-sport.md` — multi-contributor reference. Kinematics/kinetics split, Newton's laws, momentum, COG/balance, lower-limb (foot/ankle, Q angle, gait), upper-limb (scapulohumeral rhythm), sport-specific notes. Mature source page.
- `pages/sources/2026-05-19-pliability-biomechanics-train-smarter.md` — content marketing piece for the Pliability mobility app. Status: draft. Vendor-pitched recommendations flagged separately from cited-study load-bearing claims (three numbers on strength/foot-strike/dorsiflexion → performance and injury).
- `pages/sources/2026-05-19-bryant-melbourne-biomechanics-fast.md` — U. Melbourne academic-press article. Somatotype + muscle fiber types as Olympic-success determinants. Mature.

**New concept pages (5):**

- `biomechanics` — hub. Two subdivisions (kinematics, kinetics), Newton's laws, momentum/COG/balance, sport-injury pair table, three load-bearing numbers.
- `kinetic-chain` — force transfer through body segments. Sport-specific applications (pitching, tennis serve, Olympic throws, sprint, lacrosse, basketball).
- `mobility` — reframed as foundational input capacity, not post-training recovery. Ankle dorsiflexion as the canonical example.
- `somatotype` — Sheldon three-type framework with sport-success correlations. Critique noted.
- `muscle-fiber-types` — Type I vs Type II, IIa/IIb subdivisions, genetic-ceiling claim with caveat.

**Updated existing pages (1):**

- `[[strength-training]]` — **major update**. Moves from stub → draft. Adds the biomechanics lens (three load-bearing numbers from the literature; mobility-as-input frame), the sport-fit lens (fast-twitch / mesomorph implications), and four concrete **diagnostic gaps worth filling** (ankle dorsiflexion test, hip extension ROM, foot strike video, body composition baseline). The body-composition gap hooks back into [[goal-setting]] §M — the BF target is currently unmeasurable.

**Index:** sources sorted newest-first; concepts re-sorted alphabetically; source counts updated.

**Totals:** 9 pages touched (3 new sources + 5 new concepts + 1 update). Just under the 10-page threshold, but worth a summary anyway because the most actionable item — the four diagnostic gaps on strength-training — is what Kenneth should see at a glance.

**Most actionable item from this ingest:** [[strength-training]] now lists four concrete diagnostic gaps: ankle dorsiflexion (sub-36° is 2.3x injury risk), hip extension ROM during sprint push-off, foot strike video on the track (18ms can move a 400m time by >1s), and body composition baseline (DEXA or calipers — without it the 10-15% BF goal is unmeasurable). These are the operational handles the literature hands the training program.

**Outstanding TODO sources** for this domain: Knudson (2007) *Fundamentals of Biomechanics*; Hall (2019) *Basic Biomechanics 8e*; Brukner (2012) *Clinical Sports Medicine*; Seroyer et al. (2010) on overhand-pitching kinetic chain (transfers to lacrosse). Plus the primary references behind Pliability's three cited numbers (AJSM 2017, J. Applied Biomechanics 2019, U. Colorado 2020).

## [2026-05-20] ingest | Relentless Lacrosse — Workouts for Lacrosse Players: A Complete Guide

**Source:** [[2026-05-20-relentless-lacrosse-workouts-guide]] — Coach Kyle (Relentless Lacrosse). Coaching authority document, not research. Brief flagged SKIP (no durable framework). Kenneth overrode → INGEST, specifically to capture the 3x/week vs 4–5x/week contradiction with his current plan.

**New pages (1):**

- `movement-patterns` — the 5-pattern framework (squat, hinge, lunge, push, pull) coaches use to organize integrative training. Anchored on this source; will hold more authoritative references when Cook / McGill / NSCA land.

**Updated existing pages (3):**

- `[[strength-training]]` — **new "Contradictions / open questions" section.** 3x/week vs Kenneth's 4–5x/week is now an open question on the page, with the specific framing question (is the comparison fair given upper/lower splits hit each group 2x?). Same for full-body vs upper/lower split.
- `[[mobility]]` — new sections on (a) prehab as a separate discipline from warm-up, (b) three categories of weekly mobility work (intentional / active recovery / release & realign), (c) breathing as parasympathetic shift.
- `[[kinetic-chain]]` — added one line to the existing lacrosse bullet noting that the coaching world treats kinetic-chain training as the *reason* field-sport programs converge on full-body movement-pattern splits. Added [[movement-patterns]] to related.

**Index:** source added at top of Sources; `movement-patterns` added to Concepts (alphabetical); source counts bumped on `strength-training` (4 → 5), `mobility` (2 → 3), `kinetic-chain` (3 → 4). `strength-training`'s one-liner now flags the open question.

**Totals:** 5 pages touched (1 new source + 1 new concept + 3 updates).

**Most actionable item:** the open question on [[strength-training]] now reads as a real decision: is Kenneth's 4–5x/week upper/lower split actually better or worse than 3x/week full-body for his sport mix? The source is one coach's view with no research. Don't change the program off this. Park until either (a) primary literature lands or (b) recovery markers show CNS overload.

**Pipeline note:** during this ingest, extended the clipping watcher to shuttle from `JARVIS/Clippings/` → `wiki/raw/web/` (with filename normalization) so future Web Clipper drops land in the right place automatically. The Web Clipper itself still targets `Clippings/`; the shuttle handles the routing.

**Outstanding TODO sources** for this domain: Schoenfeld et al. on training frequency; team-sport in-season vs off-season periodization reviews; Gray Cook / FMS on movement patterns; NSCA *Essentials of Strength Training and Conditioning*; Stuart McGill on lifting patterns and spine; any peer-reviewed lacrosse-specific S&C work.

## [2026-05-20] schema-update | two webs — agent → venture routing rule

Codified the hard rule that subagent briefs split into two wiki webs by which venture they serve. Auctus agents (Mercedes, BMW, Aston) → `[[auctus-systems-and-ops]]`; Alt. Ego agents (Bugatti, Ferrari) → `[[alt-ego]]`. Researcher/deep/manual route freely.

**Files touched:**

- `wiki/CLAUDE.md` — new §7a with the rule table, what "MUST link" means at source/entity/spinout level, and the rationale.
- `wiki/raw/agents/README.md` — table added; preserves Kenneth's per-agent one-liners.
- `wiki/pages/entities/auctus-systems-and-ops.md` — new `## Agent research feeds` section listing Mercedes/BMW/Aston with the 3 pending healthcare-front-office briefs flagged.
- `wiki/pages/entities/alt-ego.md` — same with Bugatti/Ferrari (no briefs yet).
- `.claude/agents/clipper.md` — added the venture-first Touches rule so headless drafts auto-tag the correct entity when extended to `raw/agents/`.

**Pending ingest backlog (3):** Mercedes / BMW / Aston each have a healthcare-front-office brief in `raw/agents/` from 2026-05-19, never ingested. Each is substantive (Mercedes alone is a ranked gap table with ~25 sources cited). Ingesting all three would likely spin out `[[healthcare-front-office]]`, `[[healthcare-rcm]]`, sub-vertical concept pages, and tighten the [[gtm]] hub.

**Why this rule:** Kenneth runs two ventures in parallel with overlapping concept space (GTM, S&T, psychology). Without venture-first linking, an Auctus prospecting list ends up cross-linked with Alt. Ego user research and the entity pages stop being useful navigation hubs.

## [2026-05-20] ingest | Auctus agents coordinated dispatch — healthcare front-office (Mercedes + BMW + Aston, batched)

First fully-coordinated dispatch pass on a single Auctus wedge. All three Auctus agents (Mercedes/BMW/Aston) produced complementary outputs on 2026-05-19; ingested as a set today because the briefs only make sense together — Mercedes named the wedge, BMW built the list against it, Aston wrote the content for it.

**New source pages (3):**

- `2026-05-19-mercedes-healthcare-front-office-wedge` — 12-gap ranked map + recommended wedge (Waitlist Filler + Intake Pre-Fill, $800–1,200/mo) + Appeal Engine expansion path. ~20 cited sources, mostly primary (MGMA, AMA, CAQH). Load-bearing for Auctus GTM.
- `2026-05-19-bmw-healthcare-front-office-leads` — 15-lead snapshot + 4 durable patterns (FQHC density, rollup pressure, EHR cohorts via portal names, title-family heuristic) + live signal (Henry J. Austin Health Center).
- `2026-05-19-aston-healthcare-front-office-linkedin` — 3 LinkedIn angles + the 4 marketing rules that emerge.

**New concept pages (2):**

- `healthcare-front-office` — the sub-vertical. Anchors the buyer/EHR/title patterns and is where future Mercedes/BMW briefs on this segment will hang.
- `auctus-marketing-rules` — Auctus content style sheet (don't say AI; disclose price as qualifier; concrete scene > stat for tired audiences; no fabricated stats). Aston now writes against this page.

**Updated existing pages (3):**

- `[[auctus-systems-and-ops]]` — **major update**, stub → draft. Added "The first wedge" section, "Live signals" subsection (Henry J. Austin time-bounded), Agent feeds table now shows linked ingested briefs instead of pending ones, source count 1 → 4.
- `[[gtm]]` — stub → draft. Auctus sales-led/founder-led pattern fleshed out with the three-layer operating model (content → outbound → pilot). 0 → 3 sources.
- `index.md` — 3 new source rows; new entries for `auctus-marketing-rules` and `healthcare-front-office`; counts bumped on `auctus-systems-and-ops`, `gtm`.

**Total:** 8 pages touched (3 new sources + 2 new concepts + 3 updates).

**Web shape after ingest:** the Auctus web is now substantive — `auctus-systems-and-ops` → `healthcare-front-office` (sub-vertical) + `auctus-marketing-rules` (style) + `gtm` (motion) + the 3 sibling source pages, all connecting through the venture entity per §7a. The Alt. Ego web is still anchored on `ego-development-theory` from the prior ingest cycle, untouched here.

**Most actionable item:** Kenneth has a same-week outreach plan. **Step 1**: post Aston Angle 2 (Monday morning open) on LinkedIn. **Step 2**: same-day DM to Nora Brown (Henry J. Austin) referencing the open Call Center Patient Service Rep posting before the signal stales. **Step 3**: work the rest of the BMW list this week starting with the fit-5/signal-5 accounts (Zufall Health, Newark Community Health Centers).

**Outstanding TODO across the Auctus web:**

- Scope Gap 1 Appeal Engine deeper (10 real denial letters by CARC code).
- Sweep TX (71 FQHCs), FL, CA state DOH FQHC PDFs for the next BMW run.
- Map Auctus's stack against athenaOne / Tebra/Kareo / eClinicalWorks / NextGen write APIs.
- Verify refill-volume single-source claim against MGMA 2025 Practice Operations Report PDF directly.
- Build the named-DM-by-title-family directory so future BMW runs pre-filter on title family.

---

## [2026-05-20] schema-update | §4a no-orphan-sources hard rule

- Added §4a to `wiki/CLAUDE.md`: every page in `pages/` must connect to at least one entity page in one hop. Universal extension of §7a's two-webs rule, applied to all source types — not just agent briefs.
- §4 step 7 added as the connection-check gate before logging an ingest complete.
- Reverse-link requirement explicit: entity pages must back-reference every source that links them.
- Stubs spun out during ingest must also link upstream to an entity (no orphan stubs either).

## [2026-05-20] lint | orphan-source audit, 20 findings, 0 remaining

**Audit:** 20 of 38 pages in `pages/` had no one-hop link to an entity page. Root cause: the wiki had 2 entity pages (both ventures) and **zero domain entities** — everything outside Auctus/Alt. Ego had nowhere to anchor.

**Created 3 new domain entities (stubs):**

- `[[athletic-development]]` — domain hub for training, biomechanics, strength, lacrosse. Anchors 11 pages.
- `[[finance-career]]` — domain hub for Kenneth's S&T / asset-management career path. Anchors 1 page.
- `[[philosophy-domain]]` — domain hub for philosophy reading and frameworks. Anchors 1 page.

**Linked 20 orphan pages to entities:**

- **Cluster A (7 pages) → [[alt-ego]]:** `loevinger-stages`, `cook-greuter-stages`, `vertical-development`, `jane-loevinger`, `susanne-cook-greuter`, `david-daniels`, `terry-saracino`. Each is part of the EDT theoretical anchor; alt-ego.md's Related section back-references the 4 people pages.
- **Cluster B (11 pages) → [[athletic-development]]:** 4 source pages (`physio-pedia-biomechanics-in-sport`, `pliability-biomechanics-train-smarter`, `bryant-melbourne-biomechanics-fast`, `relentless-lacrosse-workouts-guide`) + 7 concept pages (`biomechanics`, `somatotype`, `muscle-fiber-types`, `strength-training`, `mobility`, `kinetic-chain`, `movement-patterns`).
- **Cluster C (2 pages):** `sales-and-trading` → `[[finance-career]]`; `philosophy` → `[[philosophy-domain]]`.

**Index updated:** 3 new entity rows added under Entities section.

**Result:** zero orphan pages remain. Every page in `pages/` now reaches a `type: entity` page in one hop. The wiki is now fully graph-walkable from the entity hubs.
- Build the named-DM-by-title-family directory so future BMW runs pre-filter on title family.
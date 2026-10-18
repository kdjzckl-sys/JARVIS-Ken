# Alt. Ego C-Suite ledger: every open thread, with an owner

On 2026-10-17 everything Kenneth had in flight on Alt. Ego was handed to the C-Suite (`CHARTER.md`). One row per thread. maybach keeps this file current through PRISM. Status words: **OPEN** · **IN FLIGHT** · **BLOCKED** (the blocker is named) · **KENNETH** (only his hands can do it) · **PARKED** (standing priority: no new features until a week hits 20 reveals) · **DONE**.

Sources: `os/altego/HANDOFF-2026-10-16-landing-reels.md`, `os/altego/MEMORY.md`, `os/altego/routed/`, `areas/alt-ego/raise/brief.md`, plus git state of `Alt.-Ego-` read today.

## Live state at hand-off (read 2026-10-17)

- **Web beta:** live at www.alt-ego.org, deployed from `origin/beta/friends-2026-10-05` @ `ef44b13` (feedback emails to the team inbox). Sign-in is Google only. Keyless: the mentor runs on the scripted fallback.
- **Funnel baseline, live 10-17** (`os/altego/dashboard/2026-10-17-baseline.json`):

  | Window | Landings | CTA | Starts | Completes |
  |---|---|---|---|---|
  | Last 7 days | **16** | **2** | **0** | **1** |
  | Week to 10-07 | 42 | 22 | 15 | 6 |
  | 30 days | 68 | 25 | 15 | 6 |

  - The 30-day starts and completes equal 10-07's, so **nobody new has started since 10-07**.
  - The friends wave ended and nothing replaced it.
  - The `intake_start` emitter is intact (`goToIntake`, alt-ego-app.html:10294), so the zero is real, not an instrument break. The 1 completion is likely a pre-10-10 start finishing.
  - CTA rate this week is 2 of 16 (n is small).
  - Counts include Kenneth's and test sessions.
  - **This is the week-over-week bar to beat.**
- **Instagram:** @altdotego, **0 reels posted**.
- **Native app:** Capacitor `com.altego.app`, with `ios/` and `android/` present. Not shipping, held on the native-auth P1.
- **Entity:** none on record.
- **Box:** at stand-up, C: 9.9 GB free and RAM 0.3 GB. By 10-17 PM, **C: 0.11 GB free**, RAM 1.1 GB, pagefile allocated at **25 GB** (4.5 GB in use). Nothing that renders, builds or runs long until Kenneth restarts and frees C:.

## Reveals + close rate (CEO / CMO)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| R1 | Simple landing v2 + entry-copy fix @ `605a5a0` on `feat/landing-simple`, worktree `altego-wt/landing`. Unrendered, unpushed. It fast-forwards `origin/beta/friends-2026-10-05` (`ef44b13` is an ancestor, checked 10-17). | Kenneth | **READY TO PUSH** | PRISM render-checked it 10-17 (box recovered to 9.4 GB / 2.6 GB). Probe `runs/2026-10-18-simple-v2*`: no hscroll at 390, 0 em dashes, contrast passes, CTA "Start free" above the fold, and the full phone page renders every section. The blank fold shot is a scrolled-capture artifact. Kenneth: `git push origin feat/landing-simple:beta/friends-2026-10-05` from `Downloads/altego-wt/landing`, then a live check. |
| R2 | "About 10 minutes" on app entry vs ~25 min measured | PRISM | DONE on branch (`605a5a0`, `feat/landing-simple`) | The entry now reads "8 questions, a few either/or choices, then your card". Landing v2 has no time claim either, so 0 of 3 spots remain. It ships with R1's push, which fast-forwards from `ef44b13`. Kenneth times it later, and a number goes back in only once measured. |
| R3 | "47 active members" hardcoded in live `/app` (2 hits), plus "House standing: 3rd of 12" | PRISM prepared; stark reviews + smoke; ultron gates; Kenneth pushes | **PREPARED 10-18**: branch fix/no-fabricated-state @ e5e2b25 (also covers R6) | Blocks the demo capture (C3) and every receipts or Brotherhood post |
| R7 | **Direct invite waves: the critical path** (maybach). Wave 1 Mon 10-19, wave 2 Thu if under 6 reveals by Wed. | Kenneth sends; midas packs (Mon AM); ferrari reads `kenneth-ep110/120/130` | OPEN | If no wave has gone out by Tue 10-20, 20 reveals can't be reached |
| S1 | Scoreboard #3 instrument is broken: `snapshot.mjs` `reelsPosted()` reads stores that don't exist, so it prints 0 forever. `/posted` writes `areas/content/altego/performance.jsonl`. | PRISM | DONE 10-17 | `reelsPosted()` now reads `areas/content/altego/performance.jsonl` from the repo root, independent of cwd: 0 rows = 0, no store = null. Baseline saved (`latest.json` + `2026-10-17-baseline.json`). Re-snapshot Mon AM before ep1. |
| R4 | Close-rate drop-offs between intake start and reveal (6 birth abandons of 15 starts on 10-07) | ferrari | DONE (plan) | `week-2026-10-19/cmo-plan.md` §3. #1: make the time claim true (3 places), #2: abandoner recovery, #3: payoff preview. Phase indicator hard-codes "Mapped / Aligned" as done: check it on a phone. |
| R5 | D1/D7 by cohort can't be queried yet (MEASUREMENT G-1/G-2) | stark (ANVIL): admin `/api/events/cohorts` + test/founder exclusion | ROUTED 10-18 | Confirm signup timestamps + per-day activity are queryable. YC/speedrun ask for it. |
| R6 | Live carry attestation offers nobody (`HOUSE_MEMBERS = [You]` outside demo) | CTO (ANVIL) | OPEN | Fold into the App Store pass |

> **Goal reframed by Kenneth, 10-17:** traffic up and more completions. There's no fixed "20 reveals". Pace checks in `cmo-plan.md` / `coo-plan.md` that say "20" now read as direction, not as a target.

> **10-18 resume** (box died 10-17 ~22:57, rebooted 14:20): nothing of PRISM's was in flight. The landing is still unpushed (live = `ef44b13`). Monday's five items are consolidated into one runbook: `week-2026-10-19/MONDAY.md`.

## UGC creators (CMO), new lane, Kenneth 10-17

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| U1 | Creator map: people who promoted comparable products (personality tests, self-improvement and identity apps, student life), with evidence of traffic or revenue, vision fit, and a public business contact | ferrari | DONE 10-17 | `ugc-creators/CREATOR-MAP.md` + `OUTREACH-DRAFTS.md`. 17 ranked + 5 reference. #1 Personality Hacker (published business email). The TikTok/IG micro tier is missing: Kenneth's logged-in searches fill it. |
| U2 | Offer structure + pilot budget (no revenue, no entity) | ferrari proposed → **Kenneth decides budget** | HELD by the Advisory Board (5 of 5) | Hybrid fee + capped bounty, $250-1K for 5 creators. **No paid creator this week.** Decide after warm-channel conversion is measured (~Thu 10-29 or after Nov 2). The $0 founding-creator email to Personality Hacker (+ C.S. Joseph) can go now. `advisory/2026-10-17-memo.md` |
| U5 | TikTok silent-UGC personality creator tier (unscouted) | Kenneth, 20 min logged-in → ferrari re-ranks | OPEN | Do it before any dollars move (Distribution Native) |
| U3 | Outreach drafts (email first; a DM only where the bio invites one) | ferrari → midas polishes → Kenneth sends | OPEN | Draft-only |
| U4 | Per-creator tracking via reserved `kenneth-ep2NN` tags (no code change) | PRISM | OPEN | Kill/keep rule set before anything posts |

## Reach (CMO / Content / Production)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| G1 | 10-day @altdotego reel test: ep1 `which-one`, `?via=altdotego-ep1`, 12:00 ET | Kenneth films + posts; midas packs; ferrari reads | KENNETH | Week calendar in the CMO plan. `/posted` after each one. |
| G2 | `gym-split` "which one are you?" line is ~8px at feed scale | pagani | OPEN | Enlarge it if format A wins |
| G3 | Founder episodes on Kenneth's PERSONAL account (3.09x, n=113) | ferrari → Kenneth | OPEN | One founder episode per week minimum |
| G4 | Ferrari's competitor-decode queue (Mon/Thu loop) | ferrari | REDIRECTED 10-17 | Two CREATE lines inserted above the steer list: Mon = founder-episode script (G3), Thu = 72h ep1-ep3 read (G1). Decodes resume after. |
| G5 | midas + pagani automation lockout: midas's newest brief is 07-28, so the 48h autoresearch gate stays locked, and pagani's watcher watches the same directory | ANVIL (route) | OPEN | Until it's fixed, every midas/pagani item is hand-dispatched by PRISM |

## Capital (CSO)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| C1 | Claude Founder's Playbook: scrape it and map it to Alt. Ego (Kenneth, today) | bugatti | DONE 10-17 | `os/altego/vc-playbook/PLAYBOOK.md`, full text in `source/` (v2 + v3). Headline: it's a stage-gating guide, not a fundraising guide. Alt. Ego never cleared the Idea exit (0 discovery interviews on record). |
| C2 | Pitch deck | PRISM | **v1 BUILT 10-18**: 14 slides, brand system, real product screenshots, every number sourced, QA-rendered (https://claude.ai/artifact/DCjwVij9FcsG8cPsLFt1gQ, source `vc-playbook/deck/`). Update traction + next-14 slides after 10-21. | 12-slide outline with HAVE / MISSING per slide in PLAYBOOK §2. Deck v1 by Fri 10-24, blanks left blank. |
| C3 | 2-min demo video (YC, speedrun and Embed all ask for one) | pagani EDL, Kenneth on camera | BLOCKED (R3/R6 + R1 live) | Concept + shot list DONE (ferrari 10-12). Don't capture until the fabricated states are gone. EDL Wed, cut Fri. |
| C9 | Idea-exit gap (call script ready in MONDAY.md §3; targets in MEASUREMENT.md): Sean Ellis question to every completer + 10 past-behavior interviews (completers and quitters) + D7/D30 targets and false-positive definition written down | bugatti drafts the script; Kenneth runs the interviews | OPEN | Playbook move #1. Feeds deck slides 2 and 6 and the reel hooks. |
| C4 | Wave 0 programs: Z Fellows, Dorm Room Fund, Contrary | bugatti drafts → Kenneth submits | **None went out (Kenneth, 10-18)**. Drafts IN FLIGHT. | Saved to `vc-playbook/APPLICATIONS-WAVE0.md` |
| C5 | speedrun SR008 (priority window closes Nov 1), YC W27 (Nov 2), PearX W27, LAUNCH, Founders Inc | bugatti drafts; Kenneth submits | **GO (10-18): applying, would take the leave** | speedrun is open through Nov 1 (verified 10-17) and the residency is **Feb 1 to Apr 16, 2027, in SF**, so the gate is a **leave-of-absence GO/NO-GO**, unanswered since 10-11. YC W27 deadline: Nov 2, 8pm PT. |
| C6 | Tier-A fund emails (13), wave 2 after D7 exists | bugatti | BLOCKED (R5 + traction) | Hold until the reveal numbers exist |
| C7 | Entity: DE C-corp + 83(b), triggered by the first program yes, money, or paying user | Kenneth (`/board`) | KENNETH | CPA list at `os/altego/entity/formation-questions.md` |
| C8 | Keyless mentor | stark → ultron (ANVIL) | OPEN | **Claude for Startups is CLOSED** (cohort full, 10-17), and its $100K comes only through partner VCs. Money was never the gate: the gate is the /api/llm P1 (requireAuth plus a limiter keyed on `req.auth.sub`), then a separate capped first-party key. Route it to ANVIL with A1. |

## App Store (CTO / CISO / Eng Research, all at ANVIL)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| A1 | **App Store taste pass: "this is AI slop"** (Kenneth, today) | stark + vision + ultron | QUEUED at ANVIL. Not started: commit charge ~98%, stark mid-build. Kenneth ranks it against the Auctus TCPA/ingest gate + the Zag audit. | `os/altego/routed/2026-10-17-app-store-taste-pass.md` |
| A2 | Account deletion missing. Blocks Apple 5.1.1(v) + Play review. Not built: stark died on the watchdog 10-12. Worktree `altego-wt/acctdel` @ `3225d8d` is clean (ANVIL, 10-17). | stark → ultron | OPEN | In A1, from the 10-12 brief |
| A0 | vision's store checklist: **DONE 10-17**. 24 Apple / 9 Play / 7 HIG rows, fetched live. Apple guidelines revised 2026-10-16. | vision | DONE | `os/forge/audits/2026-10-17-altego-app-store-checklist.md` (section D = not fetched) |
| A2+ | Deletion now widens: the cascade must also delete attestations a user wrote about **other** members ("shared with others"), Play needs a **public web deletion page**, and the cascade must call Apple **/auth/revoke** | stark → ultron | OPEN | Fold into A2 |
| A11 | Brotherhood UGC: **report + block + a published contact** (Apple 1.2 / Play UGC), plus a **seeded demo account for the reviewer** | stark → ultron | OPEN | New build scope |
| A12 | **5.1.2(i): consent before intake data goes to a third-party AI.** That covers Anthropic the moment the mentor key turns on (C8). | stark (consent screen) + ultron | OPEN | Must ship before or with C8 |
| A13 | EULA age 16 forces a 16+ rating override in App Store Connect | Kenneth (ties to A5) | KENNETH | Decide 16 vs 18+ first |
| A10 | **Sign in with Apple** is required alongside Google on iOS (Guideline 4.8, per ANVIL 10-17; vision confirms the current text) | stark → ultron | OPEN | Add to the native auth design next to A3 |
| A3 | Native Google PKCE (deep link stores a raw `#access_token`) | stark → ultron | OPEN | Design at `os/altego/auth/2026-10-08-native-google-pkce-design.md` |
| A4 | Privacy policy vs code, nutrition label, Data safety form | ultron | OPEN | From the 10-12 brief, Part B |
| A5 | **Age floor = 16 (Kenneth, 10-18).** privacy.html already matches. Brotherhood UGC rules (Apple 1.2). | ultron | ROUTED 10-18 | ultron: intake age attestation or not, the 16+ App Store override (A13), the Play rating, EU consent age |
| A14 | **Four-screen token pass AHEAD of deletion (Kenneth, 10-18; the Taste Director dissent upheld).** Order: Origin Card, entry, intake question, reveal. 3 radii, 6-7 type sizes, one blur, 0 glows, no ✦. | stark → ultron | ROUTED 10-18 | stark order: R3/R6 → A14 → A2 → A3 |
| A6 | Zag vendor audit gate | ultron | QUEUED | `routed/2026-10-16-zag-vendor-audit-gate.md` |
| A7 | Motion vendor pre-clear + UI-library section | ultron / ANVIL | QUEUED | `routed/2026-10-16-ui-library-altego-section.md` |
| A8 | Campus-NAT per-IP limiters | ultron | OPEN (low until email sign-in or the LLM key turns on) | `routed/2026-10-12-appstore-readiness-campus-nat.md` Part A |
| A9 | Secrets pasted in chat on 10-04 (session, admin, Neon password) | Kenneth + ultron | KENNETH | Rotate before any public or store launch |

## Parked by the standing priority (no new features until 20 reveals/week)

Archetype × age job feed (`os/altego/job-feed/`), catalog expansion beyond the live Gym and Courses sheets, brand-books and showcase labs, older-user acquisition (25-40 career changers), LinkedIn page. None are killed. Each comes back after a week hits 20 reveals.

## Added 10-18 (PRISM, the six-hour build)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| S2 | Daily scoreboard as code (`scoreboard.mjs`, $0) replaces the agent read | PRISM | DONE | Kenneth or maybach runs it daily; the 23:00 read uses its output |
| S3 | Measurement framework (`MEASUREMENT.md`): definitions, sourced benchmarks, targets set before cohort 2, false positives | PRISM | DONE, awaiting Kenneth's ratification | Read on 10-21, 10-29, Nov 1 |
| C10 | YC W27 + speedrun SR008 application drafts (`vc-playbook/APPLICATIONS-DRAFT.md`) | bugatti → Kenneth | DRAFTED | Leave decision first; update the [UPDATE AFTER 10-21] answers; Kenneth fills [FILL] and submits |
| A15 | Token sheet + computed-style audit for the four-screen pass (`brand-system/TOKENS-v1.md`, `token-audit.mjs`); baseline FAILS 8 checks | stark → ultron | ROUTED 10-18 | Audit must PASS + real-phone look. D1 (display face) is Kenneth's. |
| K1 | Kenneth took the test on the live site (confirmed 10-18) | PRISM | DONE | His run is subtracted everywhere: 14 starts / 5 finishes / 68 landings (deck v10, drafts, MEASUREMENT) |

## Application calendar (set 10-18; Kenneth submits every one himself)

| Date | Program | Draft | Gate before submitting |
|---|---|---|---|
| Thu 10-22 | Z Fellows | `vc-playbook/APPLICATIONS-WAVE0.md` §1 | 10-21 stranger-wave number in Q19; Kenneth's [FILL]s |
| Fri 10-23 | Dorm Room Fund | `APPLICATIONS-WAVE0.md` §2 | 10-21 counts; deck clean of fabricated UI numbers (R3/R6) |
| Fri 10-30 | a16z speedrun SR008 | `APPLICATIONS-DRAFT.md` A2 | [UPDATE AFTER 10-21] answers; demo video |
| Sat 10-31 | YC W27 | `APPLICATIONS-DRAFT.md` A1 | Founder video (`YC-FOUNDER-VIDEO.md`); post-batch base |
| held | Contrary | `APPLICATIONS-WAVE0.md` §3 B | Kenneth chose B (10-18): the founder note goes out only through a warm intro |
| **before any check lands** | Delaware C-corp + 83(b) | `os/altego/entity/formation-questions.md` | **Now live:** Kenneth will take Z Fellows' $10K if accepted (10-18), so a yes fires the trigger. Pick the CPA/attorney this week so formation takes days, not weeks. 83(b) within 30 days of the founder stock grant. |

## Added 10-18 (evening)

| # | Thread | Owner | Status | Next action |
|---|---|---|---|---|
| R8 | **Measured leak = prompt 1, not intake length.** 30d: 5 of the 11 who reached p1 left there; everyone past p2 finished all 37 screens. | Kenneth decides; ultron gates | **PREPARED + e2e-verified**: exp/easy-first-prompt @ cff68d6 | Experiment: open with p8 ("I feel most like myself when I'm ___"), move p1 last, first placeholder "One honest sentence is enough." Keep if the next 10 at p1 submit ≥ 8. `findings/2026-10-18-intake-leak-is-prompt-one.md` |
| R9 | Landing v2 pushed (605a5a0) but NOT LIVE: Render only redeploys on server/ changes | Kenneth (one click) | BLOCKED on Manual Deploy | Render → altego-backend → Manual Deploy → Deploy latest commit. Permanent fix: branch `chore/render-build-filter` @ ce487f2 |
| R10 | Share rate unmeasured: 0 `share_card_shared` events in 30d; all finishers predate the share ship | PRISM (scoreboard reads it) | OPEN | First post-10-19 finisher is the first reading |

## Deploy status, 10-18 evening (verified live with curl)

| # | What | State |
|---|---|---|
| R1/R2 | Landing v2 + entry copy (605a5a0) | **LIVE** after Kenneth's Manual Deploy. No time claim anywhere; "8 questions, a few either/or choices, then your card". Post-deploy baseline: `dashboard/2026-10-18-postdeploy-baseline.json`. |
| R9 | Render root-file deploy gap | Worked around by the Manual Deploy. Permanent fix ready on `chore/render-build-filter` @ ce487f2. |
| R3/R6 | Fabricated House numbers | **PUSHED 10-18 (Kenneth: "yes"), e5e2b25 on beta/friends; needs Manual Deploy to go live.** Was: "47 active members" x2 on /app. Fix verified on `fix/no-fabricated-state` @ e5e2b25 (e2e pass, fakeNames [], 0 errors). Ship it **before Monday's texts** (strangers' first look). Kenneth's call whether to wait for ultron or ship the copy-only fix now. |

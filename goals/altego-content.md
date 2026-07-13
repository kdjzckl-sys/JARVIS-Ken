# Goal: 5 high-quality Alt. Ego reels produced every day
owner: ferrari
verify: midas
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/content-drop.ps1 -Brand altego -Min 5 -WindowDays 1` exits 0
status: active
review: weekly

North-star this serves: **grow the Alt. Ego IG to 100k+.** Follower growth is
market-driven and Kenneth posts manually (faceless, never automated) — the loop
owns only the supply side: 5 posting-ready reels every day, so Kenneth always
curates from an oversupply instead of scrambling for the next post.

**Source of truth: the Obsidian vault.** Alt. Ego reels are mined from
`JARVIS/wiki/` — the three worlds (Astra / Higher-Self / Brotherhood), the
identity-intelligence thesis, and the syntheses/concepts already written there.
ferrari pulls the idea, midas ships it. Do NOT invent Alt. Ego positioning from
the algorithm; the vault is the brand's own voice. Decode what's working on a
target account for FORMAT/hook structure, but the substance comes from the vault.

A "reel" = a valid render-queue entry: a `spec.json` (brand `"altego"`, hook +
cards + outro + caption + hashtags) drafted and run through
`jarvis-reels/enqueue.mjs`, landing in `areas/reels/queue/<id>/` for the cockpit
review pane. On-brand = premium / cinematic / minimal, dark, finance-native, no
talking-head, no synthetic founder. The gate counts altego queue entries created
in the last day — 5 = done for today, the window rolls tomorrow.

Marketing/generation stack: `areas/alt-ego/marketing-stack.md` (free-first,
video-primary, Pollinations/Cloudflare stills + Colab-LTX animate, no Higgsfield).

- [x] >= 5 altego reels in today's render queue (gate; this is the daily bar)
      <!-- verified 2026-06-29: gate passed 5/5 rendered (altego, 1d window). IDs:
           altego-you-don-t-know-yourself-your-31207b (Astra)
           altego-books-don-t-build-you-a-ebe7d8 (Higher-Self)
           altego-accountability-from-people-who-won-t-37c8b3 (Brotherhood)
           altego-your-identity-is-computed-not-guessed-2cd2a6 (Identity Reveal)
           altego-most-self-help-is-horizontal-growth-220fe6 (Vertical Dev / EDT) -->
- [x] Each grounded in a real vault page (Astra / Higher-Self / Brotherhood / synthesis)
      <!-- verified 2026-07-01: all 5 spec.json files read and cross-referenced against vault.
           R1 (calendar) → alt-ego-astra.md (calendar/meetings/screen-time function, exact match).
           R2 (books→curriculum) → alt-ego-higher-self.md (LLM builds tailored courses from archetype/profile, direct restatement).
           R3 (accountability/Council) → alt-ego-brotherhood.md (Council + AI archetype matchmaking, vault-native language).
           R4 (computed identity) → alt-ego.md §Confirmed architecture ("Phase 1 origin-signal extraction → Phase 2 archetype+pathway", "System computes. LLM explains." — nearly verbatim).
           R5 (horizontal vs vertical, 40h) → ego-development-theory.md + alt-ego.md (Daniels 2018 40-50h threshold, exact number used in reel). -->
- [x] Each on-brand (dark / cinematic / faceless / finance-native, no synthetic founder)
      <!-- verified 2026-07-01: all 5 spec.json files audited against brand criteria.
           R1-R5: every imagePrompt contains "dark"+"cinematic"; zero face/founder prompts.
           Copy is dense/analytical/systems-first throughout (finance-native tone confirmed).
           R3 "silhouettes in fog" flagged and adjudicated — pass: atmospheric/non-identifiable,
           satisfies "no talking-head / no synthetic founder." -->
- [x] Mix of formats + hooks, not 5 of the same template
      <!-- verified 2026-07-01: 5 new reels rendered (gate OK 5/5). Hook types: status-threat, list,
           question, secret, future-pacing (5 distinct). Card counts: 4, 5, 2, 3, 4 (4 distinct values).
           secondsPerCard: 2.6, 2.5, 3.2, 3.5, 2.4 (5 distinct). Vault sources: mimetic-theory/alt-ego
           (R1), alt-ego §four-design-constraints (R2), alt-ego-higher-self power-hexagon (R3),
           alt-ego-brotherhood archetype-matching (R4), alt-ego §confirmed-architecture initiation-flow (R5).
           IDs: altego-the-life-you-re-building-is-f80b67, altego-4-requirements-for-real-personal-growth-d3533e,
           altego-what-would-your-full-potential-look-d5e1c6, altego-there-are-people-built-exactly-like-187ef0,
           altego-the-first-thing-alt-ego-does-9558eb -->
- [ ] Yesterday's review-pane feedback fed back into today's hooks
      <!-- PIPELINE BUILT 2026-07-04: Get-RecentFeedback function added to bin/agents/reel-nightly.ps1.
           Scans areas/reels/queue/<brand>-*/status.json for changes_requested entries (last 7 days),
           collects feedback strings, injects them into the draft prompt before each reel is drafted.
           Syntax verified clean. Backward-compatible: empty when no feedback exists (no behaviour change today).
           BLOCKED ON KENNETH (cockpit path): all current statuses = "rendered" as of 2026-07-08 —
           no cockpit reviews yet. Once Kenneth reviews a reel in /reels cockpit with changes_requested,
           the next reel-nightly run automatically picks up the feedback.
           INCREMENT 2026-07-08 (ferrari): Kenneth's Jul 3 format feedback was already analyzed
           (Jul 4 brief blocked on dontAsk permissions). Written today to areas/alt-ego/ig-format-spec.md
           (hook timing, caption structure, CTA, explicit rejects, Brotherhood spec). Wired into
           reel-nightly.ps1 BrandCtx (altego) — every future reel draft now reads this format spec.
           This routes Kenneth's flag-channel feedback into hooks without requiring cockpit reviews.
           VERIFIED 2026-07-08 (ferrari): queue audit confirms ALL 17 altego reels are status="rendered";
           zero "changes_requested" entries exist. Get-RecentFeedback works correctly but has nothing to
           inject. ig-format-spec.md wiring in BrandCtx confirmed present at reel-nightly.ps1 line 58.
           STILL NEEDED for the checkbox: Kenneth uses the /reels cockpit to approve or request changes
           on ≥1 reel, so the review-pane pipeline gets at least one real exercise.
           ALSO BLOCKED: IG format audit gate (ferrari queue, chairman 2026-07-08) — Kenneth must
           confirm the live IG handle before the live account format audit can run. handle still an open
           thread in areas/alt-ego/state.md as of 2026-07-08.
           ACTIONS FOR KENNETH: (1) Open /reels cockpit and set ≥1 reel to "request changes" with any
           feedback note → the next reel-nightly -Activate run will pick it up automatically. (2) Confirm
           the Alt. Ego IG handle (check areas/alt-ego/state.md open threads) → unblocks the IG format
           audit (top of ferrari queue). Both are hands-only; no code work remains on Ferrari's side.
           AUDIT 2026-07-08 run 3 (ferrari): all 18 altego spec.json files read and checked against
           ig-format-spec.md. Findings ranked by severity:
           1. SYSTEMATIC OUTRO VIOLATION (18/18 reels): every reel uses a brand-statement outro
              ("Alt. Ego is built against this checklist. Not vibes." etc.) instead of the spec's
              required "Save this · [one-word action]. Waitlist in bio." format. All 18 need re-render.
           2. CAPTION WRONG-PATTERN (4 reels open with research attribution — spec's explicit reject):
              - altego-80-of-adults: "Loevinger's research ran for 50 years" (verbatim spec example)
              - altego-4-requirements: "Researchers identified what actually moves people."
              - altego-a-quiz: "The science of vertical development has 4 requirements (Manners et al.)"
              - altego-chatgpt: "Empirically: vertical development requires 4 conditions."
           3. MASS-GENERIC HASHTAGS (5 reels — spec explicitly rejects these):
              - altego-4-requirements: #personaldevelopment, #growthmindset, #selfimprovement
              - altego-books: #selfimprovement
              - altego-every-self-help: #personalgrowth
              - altego-most-self-development: #growth, #selfmastery
              - altego-most-self-help: #personaldevelopment, #growthmindset
           4. HOOK OVER 9 WORDS (4 reels): altego-there-are-people (13w),
              altego-what-would-your-full-potential (13w), altego-what-you-think-you-are (12w),
              altego-you-can-fake (12w).
           5. CAPTION TOO SHORT (4 reels under 65 chars): altego-your-identity (54),
              altego-the-first-thing (59), altego-what-would (64), altego-what-you-think (71).
           START HERE (Kenneth): review altego-80-of-adults-stop-developing-the-46474a first —
           its caption ("Loevinger's research ran for 50 years") is verbatim the spec's canonical
           wrong-pattern example, AND its outro is a brand statement not save-bait. Two concrete
           feedback points in one cockpit review → the pipeline gets its first real exercise. -->
      <!-- NOTE: guard.ps1 blocks wiki/raw/ writes in all sessions; ferrari brief cannot land at
           JARVIS/wiki/raw/agents/ferrari/ until guard exempts interactive sessions or the path
           moves. Gate is the authoritative verification; brief is documentation. -->

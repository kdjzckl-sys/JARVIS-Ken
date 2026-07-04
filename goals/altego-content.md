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
           BLOCKED ON KENNETH: all current statuses = "rendered" — no cockpit reviews yet.
           ACTION NEEDED: Kenneth opens /reels cockpit, approves or requests changes on ≥1 reel.
           Once he does, the next reel-nightly run automatically picks up the feedback. -->
      <!-- NOTE: guard.ps1 blocks wiki/raw/ writes in all sessions; ferrari brief cannot land at
           JARVIS/wiki/raw/agents/ferrari/ until guard exempts interactive sessions or the path
           moves. Gate is the authoritative verification; brief is documentation. -->

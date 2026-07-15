---
agent: ferrari
query: Kenneth Jul-3 relay — reel format must change to match the live IG account before the next batch posts. Consolidate the format gate, name what the queued batch violates, isolate what's blocked on the unconfirmed handle, give a go/no-go.
date: 2026-07-15
mode: create
platforms: [instagram]
subject: Alt. Ego IG "format-before-posting" enforcement gate + queued-batch audit + handle-blocked live-match spec
top_finding: The next-to-post batch (2026-07-14, 5 reels, status=rendered) self-certified "all 5 pass" — but only against the OLD single-verb spec. Against the current best spec (07-10 mechanism layer) it FAILS: all 5 outros are save-first (wrong signal at 0 followers), and 0 of 5 hooks are send-native — the exact off-signal error the 07-10 brief flagged. NO-GO as rendered. GO after a mechanical adjustment pass. Live-handle match is a later refinement, NOT a posting blocker.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: []
  fully_blocked: [instagram]
  notes: "No live ingest possible — Alt. Ego IG handle unconfirmed (open since 2026-06-24). This is a consolidation + audit run against existing internal spec artifacts, not a competitor decode. Live-account style-match is isolated as a separate, handle-gated step."
---

# Alt. Ego IG — Format-Before-Posting Gate + Queued-Batch Audit

## TL;DR
Kenneth's Jul-3 directive ("adjust the reels to the IG account before posting") splits into two halves: the format enforcement (doable now) and the live-account style-match (blocked on one input — the confirmed handle). This brief closes the first half — one enforced checklist that fuses the 07-08 format spec with the 07-10 reach-mechanism layer — and cleanly isolates the second. The queued 2026-07-14 batch must NOT post as rendered (it fails the send-signal rule); after a mechanical adjustment pass it is clear to post against the competitor-derived spec. Do not wait on the handle to start accumulating reach.

## Reference list (refreshed this run)
- **Still on:** Rosebud, Cal AI, Momo, Status AI (persona-layer comp), the faceless-discipline reel genre ("You're not lazy" cluster), Nano Banana / Gemini figurine trend (send-native share loop), Habitica (Brotherhood loop proof).
- **Added:** none — consolidation run, no live competitor scan this pass.
- **Dropped:** none this run (the dev-tool cull — Cluely/Granola/Linear/Vercel/Cursor/Lovable/Replit/Perplexity/Notion/Arc/Raycast — was already executed in the 07-10 brief; they are not in-lane for a faceless identity brand and stay dropped).

## Two halves of Kenneth's directive
| Half | Needs live handle? | Status |
|---|---|---|
| **1. Format enforcement** — the reels obey a hard, mechanism-grounded format before any post | NO | CLOSED this brief (checklist below) |
| **2. Live-account style-match** — ingest @handle + 2–3 reference accounts Kenneth names, refine the spec against the real feed's visual grammar, palette, motion, caption voice | YES | BLOCKED on 1 input (see §"Blocked on the handle") |

Kenneth's exact words were "look at the IG account and adjust to it." Half 2 is the literal reading. But it is impossible to execute against an account that is not confirmed to exist — so I am NOT fabricating a live audit. Half 1 is everything that can be enforced from the competitor-derived spec we already own, and it is enough to unblock posting.

---

## THE GATE — Format-Before-Posting Checklist (enforced, pass/fail)

Every reel in a batch must pass ALL of the following before Midas marks it post-ready. A single fail = the batch does not post. This fuses `areas/alt-ego/ig-format-spec.md` (07-08) with the reach-mechanism layer in `2026-07-10-altego-spec-compliance-fix.md` — where they differ, the 07-10 mechanism layer wins (it is the more recent, mechanism-grounded revision).

**A. Hook card (the scroll decision)**
- [ ] Hook text visible at frame 0 — instant, simultaneous with card[0].text. No word-by-word fade, no staggered lines, no text resolving over 1–2.5s.
- [ ] Hook ≤ 9 words. One tension, one line, no setup.
- [ ] Hard-cut to card 1 immediately after the hook.

**B. Hook archetype mix (the reach signal — 07-10 layer)**
- [ ] **≥ 1 send-native hook per batch.** Send-native = Archetype A (second-person accusation → reframe → relief) OR the Brotherhood "send this to the one you'd build with" construction. This is the ONLY hook family that drives sends-per-reach — IG's top-3 cold-reach signal at 0 followers.
- [ ] **≤ 40% enemy-naming (Archetype E) hooks per batch.** "X is lying / X can't / every X made the same mistake." These are on-brand and sharp but structurally incapable of driving a send — they farm comments/saves only. The current corpus is ~50% E; cap it.
- [ ] Batch carries ≥ 3 distinct archetypes (A accusation→reframe / B self-revelation / C stat / D POV / E enemy-naming / F future-pace).

**C. Outro / CTA (the signal the reel engineers — 07-10 layer, SUPERSEDES the 07-08 save-first rule)**
- [ ] **Send-first, save-second, two-verb outro.** Pattern: `"Send this to the [specific person] who [tension]. Save it for [your own reason]. Waitlist in bio."`
- [ ] The send clause names a RELATIONSHIP (a specific person the viewer knows) — never a number ("share with 5 friends" is engagement-bait, suppressed).
- [ ] The old single-verb `"Save this · [action]. Waitlist in bio."` is now INSUFFICIENT on its own. Save may remain as the second clause only.
- [ ] Never "Follow for more" (valueless at 0 followers).

**D. Caption**
- [ ] Hook line first, above the fold (~110–118 chars visible before "more"). A non-tapper still feels the tension.
- [ ] NO research-attribution or setup as the opening line ("Loevinger's research ran 50 years…" is line 2+, never line 1).
- [ ] Soft CTA at the end, mirroring the reel's send-first outro.

**E. Hashtag ladder (07-10 layer — SUPERSEDES the flat "3–5 niche" rule)**
- [ ] Per post: **1 tiny/ownable + 2 mid + 1 branded** (not 3–5 flat).
  - Tiny/ownable (winnable pool): `#egodevelopment`, `#verticaldev`
  - Mid (promotion target): `#selfdevelopment`, `#knowyourself`
  - Branded: `#altego`, `#identityintelligence`
- [ ] NEVER mass tags: `#motivation`, `#mindset`, `#success`, `#inspiration` — buries a 0-follower account against millions.

**F. Brand-tone rejects (07-08 spec — hard stops)**
- [ ] No gaming / D&D register: "character sheet", "build sheet", "cheat code". (Killed the Jun-30 batch.)
- [ ] No talking-head, no synthetic founder, no selfie. Faceless is the rule.
- [ ] Brotherhood reels use social-accountability-cell language ONLY (invite friends / feed space / build your score / network) — never "quest tier" gamified-RPG framing.

**G. Production (marketing-stack.md — commercial-safe, free)**
- [ ] Start frames on Pollinations / Cloudflare Workers AI (FLUX.1-schnell, Apache/commercial-safe). No FLUX.1-dev, no watermarked free-tier UIs on a published post.
- [ ] Animate on a free surface (Colab-LTX default). Silent-motion accepted.
- [ ] No auto-publish — Kenneth posts every export himself.

---

## What the QUEUED batch violates (2026-07-14, 5 reels, status=rendered)

This is the next-to-post batch. It self-audited as "all 5 pass" — but that audit was run **only against the 07-08 single-verb spec**, before the 07-10 mechanism layer existed. Re-audited against THE GATE above:

| Reel | Hook archetype | Outro as rendered | Gate result |
|---|---|---|---|
| A "identity isn't guessed, it's computed" | E/B (contrarian) | "Save this · think." | **FAIL C** (save-first, no send) |
| B "not onboarding, an initiation" | reframe | "Save this · remember." | **FAIL C** |
| C "AI made effort cheap" | threat | "Save this · and build." | **FAIL C** |
| D "type is stable, your stage isn't" | taxonomy/C | "Save this · and differentiate." | **FAIL C** |
| E "three worlds, one brain" | product-reveal | "Save this · and connect." | **FAIL C** |

**Violations, ranked:**
1. **C (outro) — all 5 fail.** Every outro is save-first single-verb. Zero engineer a send. At 0 followers this optimizes the mid-funnel return signal and leaves the top cold-reach signal (sends-per-reach) entirely on the table.
2. **B (archetype) — batch fails.** 0 of 5 hooks are send-native (no Archetype A, no Brotherhood-invite construction). The batch is contrarian/reframe/threat/taxonomy/product-reveal — all save- and comment-drivers. This repeats the exact ~50%-off-signal error the 07-10 brief diagnosed.
3. **E (hashtags) — all 5 fail.** Every reel uses a flat 4-niche set (`#altego #egodevelopment #identityintelligence #verticaldev`), not the 1-tiny/2-mid/1-branded ladder.
4. **Clean:** A (hook-instant, ≤9 words), D (caption hook-first, no research-attribution opener), F (no gaming register, faceless), G (Pollinations, commercial-safe) — all pass. The copy is strong; the defect is purely mechanical/signal-level, not tone.

Note: the batch is honest that 3 of 5 reels partially fell back to gradient stills (Pollinations flaky). That is a visual-quality caveat, not a gate fail — but it argues for a Cloudflare Workers AI fallback on the re-render.

---

## The format-adjustment pass Midas must run (before this batch posts)

Mechanical, ~30 min, no re-conception — the concepts and copy hold, only the signal-layer changes:

1. **Rewrite all 5 outros to send-first two-verb.** Keep the save as clause 2. Examples in Alt. Ego voice (austere, not Hormozi):
   - A → "Send this to the one still guessing at who they are. Save it for your own reset. Waitlist in bio."
   - C → "Send this to the friend who thinks output still proves them. Save it. Waitlist in bio."
   - E → "Send this to the person you'd build a Brotherhood with. Save it for later. Waitlist in bio." (this one doubles as the product invite-loop primer — highest-value send)
2. **Swap ONE reel's hook to send-native (Archetype A accusation→reframe→relief).** Cheapest lever: reframe C's hook from a threat ("AI made effort cheap") to an accusation→relief a viewer forwards to a specific person. Or add a 6th reel that is purpose-built send-native. Minimum bar: ≥1 send-native hook in the batch.
3. **Apply the hashtag ladder** to all 5: `#egodevelopment` (tiny) + `#selfdevelopment` + `#knowyourself` (mid) + `#altego` (branded). Drop `#verticaldev`/`#identityintelligence` to keep it at 4 and on-ladder.
4. **Optional visual fix:** re-run the 3 gradient-fallback stills through Cloudflare Workers AI (FLUX.1-schnell) so the visual baseline is even. Not a gate blocker.
5. **Caption tails** updated to mirror the new send-first CTA.

After this pass, re-audit against THE GATE. All 7 sections should clear.

---

## Blocked on the handle (Half 2 — ready to execute on ONE input)

This is the part of Kenneth's directive that literally requires "looking at the IG account." It cannot be faked. It is written here as a clean, ready-to-fire step gated on a single input.

**INPUT REQUIRED FROM KENNETH (the only gate):** the confirmed Alt. Ego IG handle, plus 2–3 reference accounts whose feed style he wants matched. (Open since 2026-06-24; P1-escalated Jul-11; the account may not exist yet — if so, the unblock is "create the account + handle," not "find it.")

**On receipt, Ferrari runs (web tools confirmed working, bugatti smoke-test 07-08):**
1. Live-ingest @handle — bio, follower count, existing post/reel grid, caption voice, visual palette, motion grammar, cadence. (If the account is empty/new, this step instead sets the visual system from scratch against the reference accounts.)
2. Live-ingest the 2–3 Kenneth-named reference accounts — decode their hook cadence, color/type system, caption register, save/send construction.
3. Refine THE GATE above against the real feed: lock the actual palette, type treatment, motion length, and caption voice as concrete constraints (right now those are "premium/cinematic/minimal/dark" in the abstract — the live match makes them specific).
4. Hand the refined spec to Midas for an IG-native re-render of the ongoing queue.

Nothing above is doable today. It is entirely gated on the handle. I am not writing a speculative live audit.

---

## GO / NO-GO

**On the queued 2026-07-14 batch as rendered: NO-GO.** It fails the send-signal rule on all 5 reels. Posting it as-is spends the launch window optimizing saves while leaving the one signal that actually opens cold reach at 0 followers untouched.

**After the adjustment pass (§ above): GO — do not wait on the handle.** Recommendation: post the adjusted batch against the competitor-derived spec now. Rationale:
- The Foundation milestone (account + cadence live, "early July") is already slipping; every day of no-post is zero reach accumulation while the beta window (summer/fall 2026) closes.
- The competitor-derived spec is a validated "best current estimate," not a guess — it is grounded in Mosseri's confirmed ranking signals + four decoded competitors + a real faceless-account case study.
- The live-handle match (Half 2) is a **refinement that improves visual fit**, not a **correctness gate** on whether the format is sound. Treating it as a hard blocker means indefinite zero-post on an account that may not exist.
- The one true prerequisite for posting is a live account to post from — which is the same handle input. So: confirming/creating the handle unblocks BOTH posting and the live match simultaneously. That single action is the actual critical path, not the audit.

**Sequence:** (1) Midas runs the adjustment pass → (2) Kenneth confirms/creates the handle → (3) post the adjusted batch → (4) Ferrari runs the live match and refines the spec for the next batch. Steps 1 and 2 are parallel and independent.

## Connect to Alt. Ego
- **Funnel stage served:** TOP (acquisition / cold reach) — the send-first reframe is specifically the layer the save-optimized batch was leaving unserved.
- **Loop fed:** acquisition, and via the Brotherhood send construction, the product growth loop (invite → cell → invite).
- **Metric it should move:** sends-per-reach (hand-counted DM shares ÷ reach) as the headline reel KPI; save rate demoted to secondary. Target once the handle is live: ≥1 send-native hook in every batch, sends-per-reach tracked as the cockpit headline number.

## Where I'm uncertain
- **The 07-10 mechanism layer overrides the 07-08 spec on 2 rules (outro, hashtags) — but ig-format-spec.md was never edited to reflect it.** The queued batch complied with the stale file and still failed. RECOMMENDATION: fold THE GATE above back into `areas/alt-ego/ig-format-spec.md` as the single source of truth so the next loop run doesn't re-certify against the old rule. (Flagging, not doing it unprompted — the spec file is a shared artifact.)
- **Send-weighting multipliers (3–5x) are secondary-source estimates**, not Mosseri numbers. The ordering (sends > saves > likes for non-follower reach) is Mosseri-confirmed; the multipliers are inference — don't quote as fact.
- **Whether the send-hook survives the austere brand voice.** "Send this to the friend who…" reads warmer than Alt. Ego's finance-native register. Needs a Midas voice pass so it lands as a challenge, not a creator CTA.
- **Handle existence is the deepest unknown.** If the account doesn't exist, "confirm the handle" is really "create it," which changes the timeline. Kenneth is the only one who can resolve this.

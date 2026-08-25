# Video craft — sources

---

## External — short-form editing craft, retrieved 2026-08-25

| Claim | Source |
|---|---|
| One pattern interrupt every 10–15s resets the boredom clock and flattens drop-off; worth a reported +20–35% average watch time | [Joyspace — pattern interrupts 2026](https://joyspace.ai/pattern-interrupt-reset-attention-span) · [CapCut — pattern interrupt technique](https://www.capcut.com/create/pattern-interrupt-technique-short-form-video) |
| After ~12–15s of a static frame (same angle, distance, background) a meaningful share of viewers scroll; the fix is shot-size change, b-roll, screen recording, or a reframing caption | [Aibrify — captions, b-roll and the 2026 pacing model](https://aibrify.com/blog/short-form-video-editing-captions-b-roll-guide) · [Shortzly — pacing guide](https://shortzly.com/blog/short-form-video-pacing-editing-guide) |
| Word-synchronised captions, 1–3 words on screen, lift watch-through by giving the eye something to track | [Aibrify](https://aibrify.com/blog/short-form-video-editing-captions-b-roll-guide) · [FrankX — CapCut workflow 2026](https://www.frankx.ai/blog/ultimate-capcut-workflow-2026) |
| B-roll is a retention tool with measurable watch-through effect, not decoration | [Shortzly — retention strategies](https://shortzly.com/blog/short-form-video-retention-strategies) |
| 2026 IG rewards original audio; test trending / niche / original tracks, revealing in non-music niches | [Metricool — Reels guide 2026](https://metricool.com/instagram-reels-guide/) · [Creatorflow — 2026 trends](https://creatorflow.so/blog/instagram-trends-2026-creators-marketers/) |

**Caveat.** These are editing-tool vendors and creator-education sites, not platform
documentation. They agree with each other on direction, so the *ordering* — cuts
beat no cuts, motion beats static, short captions beat long ones — is safe. Treat
the specific percentages (+20–35%) as directional. The claims this lane actually
leans on are structural, and the measured side (zero detected cuts) is independent
of any of them.

---

## Internal — repo, 2026-08-25

| Claim | Location |
|---|---|
| 0 visual cuts detected at thresholds 0.30 / 0.15 / 0.08 / 0.04 / 0.02 | `ffmpeg -filter:v select='gt(scene,N)'` over `areas/reels/queue/*/reel.mp4` |
| Motion vocabulary: 9% Ken Burns, 8% background drift, 8-frame blends | `jarvis-reels/src/shared.tsx` (`ImageLayer`, `Background`, `SceneWrap`, `TRANSITION`) |
| No video field on the card object | `jarvis-reels/src/schema.ts` — `image` / `imagePrompt` only |
| 5 orphaned LTX clips, h264 30fps 2.97s, **512×896** | `.tmp/altego-reel/shot{1,2,3,4,6}-*.mp4`, dated 2026-07-28 |
| 119 of 296 Auctus body scenes have no `imagePrompt` | `bin/reels/motion-audit.py` |
| `music` defaults to `"brand"`; 209/209 carry audio; whoosh at every boundary after the first | `schema.ts` music enum + `Reel.tsx` `withAudio` |
| `stat.source` attribution field exists, populated in **1 of 209** | `schema.ts` stat object; corpus scan |
| Free-first, no-Higgsfield policy; no GPU on this box; fal.ai as opt-in paid escape | `.claude/agents/pagani.md` |
| `pagani.md` self-contradiction: "NO HIGGSFIELD" vs `higgsfield_jobs:` in the brief template | `.claude/agents/pagani.md` line 161 |
| Stills baked at 1080×1920 from Pollinations FLUX, free, no key | `jarvis-reels/stills.mjs` |
| bits-per-pixel-per-second does not discriminate motion (0.894 reel vs 0.671 / 1.393 real LTX) | ffprobe, recorded in `bin/reels/motion-audit.py` header |

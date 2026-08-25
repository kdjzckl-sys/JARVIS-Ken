# Reels learning layer — sources

Every external claim in `playbook.md` traces to a row here. Internal claims trace
to `corpus.jsonl` or to repo files named inline.

---

## External — Instagram mechanics, retrieved 2026-08-25

| Claim | Source |
|---|---|
| Sends-per-reach is the strongest signal for unconnected reach; DM shares weighted above likes/comments/watch time for reels in 2026; likes edge ahead for follower reach | [Later — Instagram algorithm in 2026](https://later.com/blog/how-instagram-algorithm-works/) · [Sprout Social](https://sproutsocial.com/insights/instagram-algorithm/) · [Dataslayer — 5 ranking signals Mosseri confirmed](https://www.dataslayer.ai/blog/instagram-algorithm-2025-complete-guide-for-marketers) |
| ~50% of viewers drop in the first 3 seconds; 3-second hold rate >60% outperforms <40% by 5–10x in reach | [TrueFuture Media — Reels Reach 2026](https://www.truefuturemedia.com/articles/instagram-reels-reach-2026-business-growth-guide) · [Quso — Reels best practices](https://quso.ai/blog/instagram-reels-best-practices) |
| Retention beats duration; 45–60s bracket highest engagement + ~10,374 median views across ~140,000 business-account reels | [Moonb — best reel length 2026](https://www.moonb.io/blog/instagram-reel-length) · [OpusClip — ideal length for retention](https://www.opus.pro/blog/ideal-instagram-reels-length) |
| Hashtag following removed; caption keywords now drive search discovery; 3–5 tags max | [Metricool — Complete Reels Guide 2026](https://metricool.com/instagram-reels-guide/) · [Creatorflow — Instagram trends 2026](https://creatorflow.so/blog/instagram-trends-2026-creators-marketers/) |
| Trial Reels: non-followers only, off-grid, saved to drafts, metrics at 24h, optional auto-promote — **public account + 1,000 follower minimum**, staged rollout | [Metricool — Instagram Trial Reels](https://metricool.com/instagram-trial-reels/) · [Social Champ — Trial Reels 2026 guide](https://www.socialchamp.com/blog/instagram-trial-reels/) |
| Reels engagement 0.48% Q2 2026 (from 0.50% Q1); B2B/tech 1.2–2.8%; 1K–10K accounts 2.19–6.23% | [Socialinsider — 2026 Instagram benchmarks](https://www.socialinsider.io/social-media-benchmarks/instagram) · [Apaya — IG benchmarks by industry and format](https://apaya.com/blog/social-media-benchmarks-instagram) |

**Caveat on the external set.** These are marketing-vendor summaries of Instagram's
public statements, not Instagram primary documentation. Direction is consistent
across independent sources, so the *ordering* of signals is safe. Treat any single
percentage as directional. The one hard gate worth re-verifying against Instagram
itself before acting is the **1,000-follower Trial Reels floor**, because it decides
whether an entire tactic is available.

---

## Internal — repo, as of 2026-08-25

| Claim | Location |
|---|---|
| 209 specs; 188 rendered / 11 failed / 5 changes_requested / 0 approved / 0 posted | `areas/reels/queue/*/status.json` via `bin/reels/audit.py` |
| Production timeline 2026-06-28 → 08-25, 28 days, 5 written on audit day | `status.json` `createdAt` fields |
| Hook truncation: 94/168 Auctus, median 4 words cut, worst 26 | `corpus.jsonl` `hook_truncated` / `hook_words_cut` |
| `INTRO_SECONDS = 2.2`, `FPS = 30`, 3-frame word stagger | `jarvis-reels/src/schema.ts`, `src/shared.tsx` |
| Format spec: instant hook, 6 archetypes, 4-tag ladder, send-first outro, grid architecture | `areas/alt-ego/ig-format-spec.md` |
| Competitor patterns — proof-led formats, "the format Auctus should own natively" | `areas/auctus/pattern-library.jsonl` (11), `areas/alt-ego/pattern-library.jsonl` (23) |
| 16 posted posts, IG mean 1.9 likes / LI mean 1.0, zero replies | `areas/content/auctus/performance.jsonl` |
| `@altdotego` 7 followers, 0 posts, verified twice | `areas/alt-ego/ig-format-spec.md` §Owned account |
| Content-agent spend $69.41 / 24 calls, window 07-28 → 08-24, known-incomplete | `runtime/agent-usage.log`; caveat per `project_jarvis_usage_control` |
| Keyword attribution contract ("no coined keyword cannot be traced to a booked call") | `.claude/commands/posted.md` |
| GT lane status — altego NEVER FIRED, auctus 17 rows / 0 measured | `bin/loops/gt-status.ps1` |

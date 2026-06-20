# Alt. Ego — Marketing Generation Stack

**Owner:** Ferrari → Midas → Pagani (the Alt. Ego marketing chain).
**Standing directive (Kenneth, 2026-06-19):** *Video generation is PRIMARY. Everything else is secondary.* Every concept aims to ship as motion video; stills, audio, design, and 3D exist to feed or finish the video.

This file is the canonical toolchain. Each marketing agent carries a compact `## Generation stack (video-primary)` section that points here. When the stack changes, edit this file and the agents inherit it.

---

## Tier 0 — PRIMARY: Video generation (Higgsfield connector)

The default output mode. If a concept *can* be a video, it is a video.

### Models (verified in the live catalog 2026-06-19)

| Model | Use it for | Notes |
|---|---|---|
| `kling3_0` | Hero / launch pieces | Flagship. Multi-shot, audio sync, motion transfer. Modes `std`/`pro`/`4k`; `sound` on/off (off = cheaper). Start + end frame. |
| `kling3_0_turbo` | Volume / fast iteration | Budget text-to-video + single start-frame animation. Cheapest fast lane. |
| `seedance_2_0` | Identity-consistent shots | Reference-driven, keeps a character consistent across shots; start/end frame; native audio. `std` = quality, `fast` = cheaper/lower-tier. |
| `grok_video_v15` | Cheap image-to-video | xAI preview. Animates exactly one start image; prompt drives motion + sound direction. |
| `kling2_6` | Cinematic motion / physics | 5s or 10s, advanced physics. |
| `marketing_studio_video` | Ad / product pieces | The default when the piece is a straight product/ad spot. |

### The core recipe — image-to-video pipeline

Pure text-to-video is the fallback. The reliable path is:

1. **Start frame** (Tier 1, image) — generate or supply the first frame.
2. **Animate** — feed that frame as `start_image` to a video model. Prompt carries motion, camera, atmosphere.
3. **Retarget** — 9:16 is primary (TikTok/Reels/Shorts); 1:1 and 16:9 secondary (X/Reddit).
4. **Finish** — composite captions / on-screen text / end card in Canva (Tier 3), then export.

### Cost & limits (verified 2026-06-19)

- **~7.5 credits / 5s clip** (kling turbo, seedance fast). `get_cost: true` preflights any job — always preflight video before submitting.
- Always check `balance` before a batch. Respect the concurrency cap (free = 1 concurrent job).

### ⚠️ PLAN GATE (verified 2026-06-19 — load-bearing)

**Video generation requires a Higgsfield *basic* plan or higher. The *free* plan blocks ALL video models** — `kling3_0`, `kling3_0_turbo`, `seedance_2_0` (fast), and `grok_video_v15` each return *"Requires basic plan or higher."* Images run fine on free; video does not.

Current account: **free, 10 credits.** Until it's upgraded:
- Pagani produces the **shot list + generated start frames + the exact model/prompt each shot would run**, and flags the gate. It does **not** claim a video shipped.
- The moment the plan is on basic+, the same briefs run end-to-end with no rewrite.

---

## Tier 1 — SECONDARY: Image generation (Higgsfield)

Serves the video (start frames) and standalone stills / key art / carousels.

| Model | Use it for | Notes |
|---|---|---|
| `soul_2` | Cinematic stills, start frames, portraits/UGC/editorial | Workhorse. ~0.12 cr each at 2k. Runs on the free plan. |
| `soul_2` + `soul_id` | A consistent recurring Alt. Ego character | Train a reusable "Soul" from 5–20 photos (~10 min). Use when a persona must look the same across many pieces. |
| `nano_banana_pro` | 4K, on-image text, diagrams | Cards with real text (e.g. character-sheet teases). |
| `soul_cast` | Text-only character / avatar | Quick one-off avatar with no reference. |
| `marketing_studio_image` | Commercial / product / ad stills | Product-led posts. |

---

## Tier 2 — SECONDARY: Audio

- **Higgsfield `generate_audio`** / model-native audio — music bed + sound direction inside a Higgsfield video.
- **ElevenLabs** — Kenneth's voice for VO beds (built, flip on when needed — see JARVIS memory `project_elevenlabs_voice_option1`).

---

## Tier 3 — SECONDARY: Design / text-heavy assets (Canva MCP)

Canva is the **finishing/compositing layer**, not the generator. It takes generated video + stills and adds captions, on-screen text, end cards, aspect retargets, brand-template framing, and per-platform exports. Video generation feeds *into* Canva — not the reverse. (This is the inversion of Pagani's old default, where Canva was primary.)

---

## Tier 4 — SECONDARY: 3D (Higgsfield `generate_3d`)

Image → GLB mesh. Niche — product or 3D-asset use only.

---

## Founder authentication vs. video-primary (reconciliation)

Alt. Ego is founder-led; a fully AI-generated face is a brand risk. The stack resolves the tension with a split:

- **Founder-character / brand-core pieces** (the "Kenneth talks to camera" concepts) → founder-captured footage is the spine. AI video is **B-roll and atmosphere around it**, never a synthetic Kenneth.
- **Atmosphere / archetype / B-roll / concept pieces** (e.g. the runner / tunnel / spotlight montage) → **fully generatable**. Faceless is fine here by design.

Rule of thumb: AI video **supplements** the founder, it does not **impersonate** him. Never generate a synthetic Kenneth face/voice without explicit say-so.

---

## Hard rules (inherited by all three agents)

1. **Video-primary.** Default output is motion. Ship a still or text-only piece only when video genuinely can't carry it, or as a start-frame step toward a video.
2. **Honor the plan gate.** On the free plan, video = shot list + start frames + model/prompt spec, never a claimed export.
3. **Preflight cost.** `get_cost: true` and check `balance` before generating video. Respect the 1-concurrent-job cap on free.
4. **No synthetic founder.** AI video supplements Kenneth; it never impersonates his face or voice.
5. **Never automate publishing.** Kenneth posts every export himself — unchanged from the existing agent rules.

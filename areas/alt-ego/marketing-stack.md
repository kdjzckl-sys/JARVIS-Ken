# Alt. Ego — Marketing Generation Stack (FREE-first)

**Owner:** Ferrari → Midas → Pagani (the Alt. Ego marketing chain).
**Standing directive (Kenneth):** video generation is the PRIMARY output; everything else is secondary. **And the stack must be free.** (2026-06-19)

This file is the canonical toolchain. Each marketing agent carries a compact `## Generation stack (video-primary)` section pointing here. Edit this file; the agents inherit it.

---

## The one hard truth (read this first)

**There is no fully-free, headless, on-this-box video generation.** Verified 2026-06-19:
- **Higgsfield free plan** = images only; every video model is plan-gated to basic+ (paid).
- **This machine has no discrete GPU** (Intel integrated graphics only). Local open-source video models — LTX-Video, Wan 2.2, HunyuanVideo, Mochi — all need a 16–24 GB NVIDIA card. They will not run here.

So **free video = a manual step Kenneth runs on a free surface.** The agents do everything *around* that step for free: generate the start frame, write the exact prompt + model, and tell Kenneth which free surface to run it on. The agents never claim a video auto-shipped on this box.

---

## Tier 0 — PRIMARY: Video (free surfaces, manual step)

The recipe is **start frame → animate → retarget → finish** — the animate step runs on a free surface. Ranked best → easiest:

| Path | What it is | Free? | Tradeoff |
|---|---|---|---|
| **Google Colab / Kaggle + LTX-Video** | Free cloud GPU (T4) running ComfyUI + LTX-Video (image-to-video, fits free T4, Apache-2.0, native audio) | ✅ truly $0 | Manual notebook run; session limits (~3–4 h Colab, 30 h/wk Kaggle); not agent-drivable headlessly |
| **Kaggle / Colab + Wan 2.2** | Same, heavier model, better quality | ✅ $0 | May exceed free T4 VRAM — LTX is the safer free fit |
| **Free-tier hosted web UIs** | Kling (kling.ai daily free credits), Hailuo/MiniMax, Vidu, Pika, Krea | ⚠️ "free" | Daily caps, watermarks, ToS limits; upload start frame → generate → download |
| **Higgsfield basic+** | The paid connector (agent-drivable headless) | ❌ paid | The only path where the agents auto-generate video end-to-end. ~$9–17/mo. Opt-in only. |

**Default free path: Colab + LTX-Video.** Pagani produces the start frame + the exact LTX prompt + the notebook to run; Kenneth runs the cell and drops the clip back for finishing.

Free video models worth knowing (for the manual surface): **LTX-Video** (Lightricks, Apache-2.0, 16 GB-friendly, fastest), **Wan 2.2** (Alibaba, quality leader, heavier), **HunyuanVideo** (Tencent, 13B, cinematic), **Mochi 1** (Genmo).

---

## Tier 1 — SECONDARY: Image (free, agent-drivable today)

Start frames + stills + carousels.

| Tool | Free? | Agent-drivable | Notes |
|---|---|---|---|
| **Higgsfield `soul_2`** | ⚠️ free-plan credits | ✅ via MCP connector NOW | 0.12 cr each, ~80 from current balance, then depletes (refill cadence unknown). Best for agent-driven start frames *today*. |
| **Free-tier hosted** (Flux/SDXL on HF Spaces, Krea free, Leonardo free) | ⚠️ daily caps | ❌ manual | Watermarks / caps vary. Use when Higgsfield credits run out. |

> Note: there is **no truly-unlimited free local image engine on this box** without a discrete GPU. Free images come from Higgsfield credits (deplete) or hosted free tiers (capped). If a GPU box or cloud GPU is ever added, local SDXL/Flux via ComfyUI becomes the unlimited-free option.

---

## Tier 2 — SECONDARY: Audio (free)

- **Piper TTS** — local, CPU, free, no GPU. VO beds on this box. (Or **ElevenLabs free tier**, 10k chars/mo, for higher-quality VO.)
- **Music:** YouTube Audio Library, Pixabay, free-to-use libraries. Never lift trending audio for founder-character pieces (voice gate).

---

## Tier 3 — SECONDARY: Design / finishing (free)

- **Canva free** — captions, on-screen text, end cards, aspect retargets, exports. Finishing layer, not the generator.
- **CapCut free** — does the beat-sync / J-cuts / speed ramps Canva can't (the manual-finishing items Pagani already offloads). Free tier is enough for vertical short-form.

---

## Hard rules (inherited by all three agents)

1. **Video-primary, free-surface.** Default output is motion video; the animate step runs on a free surface (Colab-LTX default, free-tier hosted backup). Agents produce start frame + exact prompt + which surface — never a claimed auto-export on this box.
2. **Free-first.** Reach for paid (Higgsfield basic+) only when Kenneth explicitly opts to pay for headless end-to-end. Default everything to the free path.
3. **Honest about the manual step.** Say plainly: "this clip needs you to run the Colab cell / the free web UI." Don't imply the agents generated it.
4. **No synthetic founder.** AI video supplements Kenneth (B-roll/atmosphere); it never impersonates his face or voice.
5. **Audit new tools.** Any repo/MCP goes through Ultron before it runs. Never a DM'd link or unverified fork.
6. **Never automate publishing.** Kenneth posts every export himself.

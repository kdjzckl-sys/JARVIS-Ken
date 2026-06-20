# Alt. Ego — Marketing Generation Stack (FREE-first)

**Owner:** Ferrari → Midas → Pagani (the Alt. Ego marketing chain).
**Standing directive (Kenneth):** video generation is the PRIMARY output; everything else is secondary. **And: the stack must be free.** (2026-06-19)

This file is the canonical toolchain. Each marketing agent carries a compact `## Generation stack (video-primary)` section pointing here. Edit this file; the agents inherit it.

---

## The one hard truth (read this first)

**There is no fully-free, headless, on-this-box video generation.** Verified 2026-06-19:
- **Higgsfield free plan** = images only; every video model is plan-gated to basic+ (paid).
- **This machine has no discrete GPU** (Intel integrated graphics only). Local open-source video models — LTX-Video, Wan 2.2, HunyuanVideo, Mochi — all need a 16–24 GB NVIDIA card. They will not run here.
- **`Open-Generative-AI`** (the GitHub repo from the IG caption) is real (20k★, MIT) but its free local video engine (`Wan2GP`) is *bring-your-own-GPU*; its cloud video runs on a **paid Muapi.ai** key.

So **free video = a manual step Kenneth runs on a free surface.** The agents do everything *around* that step for free: generate the start frame, write the exact prompt + model, and tell Kenneth which free surface to run it on. The agents never claim a video auto-shipped on this box.

---

## Tier 0 — PRIMARY: Video (free surfaces, manual step)

The recipe is unchanged from the paid stack — **start frame → animate → retarget → finish** — only the animate step moves to a free surface. Ranked best → easiest:

| Path | What it is | Free? | Tradeoff |
|---|---|---|---|
| **Google Colab / Kaggle + LTX-Video** | Free cloud GPU (T4) running ComfyUI + LTX-Video (image-to-video, fits free T4, Apache-2.0, native audio) | ✅ truly $0 | Manual notebook run; session time limits (~3–4 h Colab, 30 h/wk Kaggle); not agent-drivable headlessly |
| **Kaggle / Colab + Wan 2.2** | Same, heavier model, better quality | ✅ $0 | May exceed free T4 VRAM — LTX is the safer free fit |
| **Free-tier hosted web UIs** | Kling (kling.ai daily free credits), Hailuo/MiniMax, Vidu, Pika, Krea | ⚠️ "free" | Daily caps, watermarks, ToS limits; upload start frame → generate → download |
| **Open-Generative-AI + Muapi** | The repo's cloud path | ❌ paid | BYO paid key, per-use billing. Optional upgrade, not free. See security note. |
| **Higgsfield basic+** | The paid connector (agent-drivable headless) | ❌ paid | The only path where the agents auto-generate video end-to-end. ~$9–17/mo. |

**Default free path: Colab + LTX-Video.** Pagani produces the start frame + the exact LTX prompt + the notebook to run; Kenneth runs the cell and drops the clip back for finishing.

Free video models worth knowing (for the manual surface): **LTX-Video** (Lightricks, Apache-2.0, 16 GB-friendly, fastest), **Wan 2.2** (Alibaba, quality leader, heavier), **HunyuanVideo** (Tencent, 13B, cinematic), **Mochi 1** (Genmo).

---

## Tier 1 — SECONDARY: Image (free, agent-drivable today)

Start frames + stills + carousels. Priority:

| Tool | Free? | Agent-drivable | Notes |
|---|---|---|---|
| **Higgsfield `soul_2`** | ⚠️ free-plan credits | ✅ via connector NOW | 0.12 cr each, ~80 from current balance, then depletes (refill cadence unknown). Best for agent-driven start frames *today*. |
| **`sd.cpp`** (from Open-Generative-AI, local) | ✅ truly $0, no key, **CPU-ok** | ❌ manual (desktop app) | Z-Image Turbo / Dreamshaper / Realistic Vision run on CPU — slow but free and unlimited. The fallback when Higgsfield credits run out. Runs on *this* Intel box. |
| **Free-tier hosted** (Flux/SDXL on HF Spaces, Krea free, Leonardo free) | ⚠️ daily caps | ❌ manual | Watermarks / caps vary. |

---

## Tier 2 — SECONDARY: Audio (free)

- **Piper TTS** — local, CPU, free, no GPU. VO beds on this box. (Or **ElevenLabs free tier**, 10k chars/mo, for higher-quality VO.)
- **Music:** YouTube Audio Library, Pixabay, free-to-use libraries. Never lift trending audio for founder-character pieces (voice gate).

---

## Tier 3 — SECONDARY: Design / finishing (free)

- **Canva free** — captions, on-screen text, end cards, aspect retargets, exports. Finishing layer, not the generator.
- **CapCut free** — does the beat-sync / J-cuts / speed ramps Canva can't (the manual-finishing items Pagani already offloads). Free tier is enough for vertical short-form.

---

## The IG-caption repo — verdict & security

`github.com/Anil-matcha/Open-Generative-AI` — **real, MIT, 20k★.** Not a scam itself. But:
- **"Free" is misleading.** Cloud/video = paid Muapi key. The only free part is local: `sd.cpp` (CPU images — useful here) and `Wan2GP` (video, needs a GPU we don't have).
- **The IG caption is the sketchy part:** bait account, link withheld behind "comment Higgsfield," "free" overclaim, garbled model names.
- **Supply-chain risk = the forks.** 3.4k forks exist (e.g. `avabbbb`, `sunnychase`); a DM'd link is exactly how a poisoned fork gets handed to you. **Only ever use the verified original; never a DM link.**
- **Before it runs anything here:** Ultron-audit (per CLAUDE.md §6 — new tools are a supply-chain gate), and treat any API key as BYO-paid with full key hygiene.

**Use it for:** the free CPU `sd.cpp` image engine as an image fallback. **Don't use it for:** a "free" video claim — that's paid Muapi or a GPU you don't have.

---

## Hard rules (inherited by all three agents)

1. **Video-primary, free-surface.** Default output is motion video; the animate step runs on a free surface (Colab-LTX default, free-tier hosted backup). Agents produce start frame + exact prompt + which surface — never a claimed auto-export on this box.
2. **Free-first.** Reach for paid (Higgsfield basic+ / Muapi) only when Kenneth explicitly opts to pay for headless end-to-end. Default everything to the free path.
3. **Honest about the manual step.** Say plainly: "this clip needs you to run the Colab cell / the free web UI." Don't imply the agents generated it.
4. **No synthetic founder.** AI video supplements Kenneth (B-roll/atmosphere); it never impersonates his face or voice.
5. **Audit new tools.** Any repo/MCP (incl. Open-Generative-AI) goes through Ultron before it runs. Never a DM'd link or unverified fork.
6. **Never automate publishing.** Kenneth posts every export himself.

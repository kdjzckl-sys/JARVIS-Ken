# Alt. Ego — Marketing Generation Stack (FREE-first, NO Higgsfield)

**Owner:** Ferrari → Midas → Pagani (the Alt. Ego marketing chain).
**Standing directive (Kenneth):** video generation is PRIMARY, everything else secondary; the stack must be **free**; and **no Higgsfield** (removed 2026-06-20). Each marketing agent carries a compact `## Generation stack` section pointing here.

---

## The two hard truths (read first)

1. **No free video on *this box*, but there IS a free *headless* path off-box (proven 2026-06-20).** This machine has no discrete GPU (Intel integrated only), so local video models won't run here. BUT the **HF Space `Lightricks/ltx-video-distilled`**, driven from WSL Node via `@gradio/client` + an HF read token, animates frames on HF's remote GPU — free and headless (the agents can run it). The catch: **free ZeroGPU quota ≈ 3 short clips/day per account**; past that, fall back to a Colab notebook (no quota) or HF PRO. So: ~3 clips/day are fully automated-free; bigger batches use the manual Colab surface.
2. **Commercial-use gate.** This is *marketing* — the output is commercial. So the model license matters:
   - **Commercial-safe & watermark-free:** open models on the right license — **FLUX.1-schnell (Apache-2.0)**, **LTX-Video**, **Wan 2.2**. Use these for anything you actually post.
   - **NOT commercial-safe on free tier:** Kling / Hailuo / Pika free tiers (watermark + non-commercial), and **FLUX.1-dev** (non-commercial license). Fine for drafts/tests, *not* for published Alt. Ego content.

---

## Tier 0 — PRIMARY: Video (free, manual)

Recipe: **start frame → animate → retarget → finish.** Ranked for *marketing* (commercial) use:

| Path | Free? | Commercial-safe? | Note |
|---|---|---|---|
| **HF Space `ltx-video-distilled`** ← default, *agent-drivable headless* | ✅ $0 | ✅ yes (LTX, license-clean) | proven working — WSL Node + `@gradio/client` + HF read token (`~/.hf_token`), driver `~/ltx-driver/drive.mjs`. **Quota ≈ 3 clips/day/account**, then use Colab. |
| **Colab/Kaggle + LTX-Video** ← no-quota fallback / batches | ✅ $0 | ✅ yes (license-clean, no watermark) | free cloud GPU, image-to-video; manual notebook run (`.tmp/altego-reel/altego_reel_ltx_colab.ipynb`); no quota cap |
| **Colab/Kaggle + Wan 2.2** | ✅ $0 | ✅ yes (Apache) | heavier/better quality; may exceed free T4 VRAM |
| **Hailuo / Kling / Pika free tiers** | ⚠️ capped | ❌ watermark + non-commercial | Hailuo 200 first-run credits & fastest (<2 min); Kling 66/day; Pika 80/mo. **Drafts/tests only — never a published post.** |
| **fal.ai (one API key → Veo/Kling/Wan/Seedance/LTX)** | ❌ pay-per-use | ✅ (commercial plans) | the opt-in headless upgrade if you ever pay; single key, agent-drivable |

**Default free path: Colab + LTX-Video.** Pagani produces the start frame + exact LTX prompt + the notebook; you run the cell and drop the clip back.

---

## Tier 1 — PRIMARY: Image (free, agent-drivable) — *Higgsfield replacement*

| Tool | Free? | Key? | Agent-drivable | Note |
|---|---|---|---|---|
| **Pollinations.ai** ← new primary | ✅ free, unlimited | ❌ no key | ✅ plain HTTP GET (`image.pollinations.ai/prompt/...`) | FLUX-backed; agents curl it directly, no auth. The simplest agent-driven image path. |
| **Cloudflare Workers AI** | ✅ ~230 FLUX-schnell/day | ✅ free token | ✅ REST API | Higher quality/volume; FLUX.1-schnell (Apache, commercial-safe). Best when Pollinations quality isn't enough. |
| **Hugging Face Inference** | ✅ free tier | ✅ free token | ✅ REST/SDK | FLUX.1-schnell / SD3.5 / SDXL; rate-limited, niche-model access. |
| **Google Gemini API (AI Studio)** | ✅ free tier | ✅ free key | ✅ REST/SDK | Imagen / Gemini image; generous free tier. Check commercial terms per model. |

**Default: Pollinations** for agent-driven start frames + quick stills (no key, no limit), **Cloudflare Workers AI** when you need FLUX-schnell quality/commercial-clean output. Stick to **FLUX.1-schnell** (Apache-2.0) for anything published; avoid FLUX.1-dev for commercial.

> Still no *unlimited local* image engine without a GPU — but Pollinations (unlimited, no key) effectively fills that gap over the network for free.

---

## Tier 2 — SECONDARY: Audio (free)

- **Piper TTS** — local, CPU, free, no GPU. VO beds on this box.
- **ElevenLabs free tier** (10k chars/mo) for higher-quality VO when needed.
- **Music:** YouTube Audio Library, Pixabay, free-to-use libraries (commercial-cleared). Never lift trending audio for founder-character pieces (voice gate).

---

## Tier 3 — SECONDARY: Design / finishing (free)

- **Canva free** — captions, on-screen text, end cards, aspect retargets, exports. Finishing layer, not the generator.
- **CapCut free** — beat-sync / J-cuts / speed ramps Canva can't (Pagani's manual-finishing items).

---

## Agent-drivability

- **Images:** agents call **Pollinations** directly (Bash `curl` / WebFetch — no key, no MCP needed). Cloudflare/HF/Google need a free key stored once; the agent then hits the REST endpoint.
- **Video:** still a **manual free-surface step** (Colab-LTX or a free UI). Agents produce the start frame + exact prompt + which surface; they never claim an auto-export.

---

## Hard rules (inherited by all three agents)

1. **No Higgsfield.** It is removed from the stack. Default image = Pollinations / Cloudflare; default video animate = Colab-LTX.
2. **Commercial-safe for anything published.** FLUX.1-schnell / LTX / Wan only on posts. Kling/Hailuo/Pika free + FLUX-dev = drafts/tests only (watermark / non-commercial).
3. **Video-primary, free-surface.** Default output is motion video; the animate step runs on a free surface. Agents ship start frame + prompt + surface, never a claimed auto-export.
4. **No synthetic founder.** AI supplements Kenneth (B-roll/atmosphere); never impersonates his face or voice.
5. **Audit new tools.** Any repo/MCP goes through Ultron before it runs.
6. **Never automate publishing.** Kenneth posts every export himself.

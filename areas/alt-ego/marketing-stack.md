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
| **Open-Generative-AI (Wan2GP) on free GPU** | The repo's free local video engine, run on a free Colab/Kaggle GPU | ✅ $0 | **The adopted console** — one self-hosted UI that also does the free `sd.cpp` images + lipsync. BYO-GPU → point it at free cloud GPU. **Ultron-gated before first run.** |
| **Free-tier hosted web UIs** | Kling (kling.ai daily free credits), Hailuo/MiniMax, Vidu, Pika, Krea | ⚠️ "free" | Daily caps, watermarks, ToS limits; upload start frame → generate → download |
| **Open-Generative-AI + Muapi** | The repo's cloud path (Kling/Veo/Sora/Seedream etc.) | ❌ paid | BYO Muapi key, per-use billing. Opt-in headless upgrade, not free. |
| **Higgsfield basic+** | The paid connector (agent-drivable headless) | ❌ paid | The only path where the agents auto-generate video end-to-end. ~$9–17/mo. |

**Default free path: Open-Generative-AI as the console.** Adopted (Kenneth's call, 2026-06-19). Run the repo's free local `sd.cpp` for start frames + stills on this box, and its `Wan2GP` engine on a free Colab/Kaggle GPU for the animate step (LTX-Video remains the lighter alternative on the same free GPU). Pagani produces the start frame + exact prompt + the surface to run; Kenneth runs it in the console and drops the clip back for finishing. **First run is gated on the Ultron audit** (see the repo section below).

Free video models worth knowing (for the manual surface): **LTX-Video** (Lightricks, Apache-2.0, 16 GB-friendly, fastest), **Wan 2.2** (Alibaba, quality leader, heavier), **HunyuanVideo** (Tencent, 13B, cinematic), **Mochi 1** (Genmo).

---

## Tier 1 — SECONDARY: Image (free, agent-drivable today)

Start frames + stills + carousels. Priority:

| Tool | Free? | Agent-drivable | Notes |
|---|---|---|---|
| **`sd.cpp`** via **Open-Generative-AI** (local, adopted) | ✅ truly $0, no key, **CPU-ok, unlimited** | ⚠️ console/CLI (not the MCP connector) | **The primary free image engine.** Z-Image Turbo / Dreamshaper / Realistic Vision run on CPU — slower than cloud but free and *unlimited*, no credit depletion. Runs on *this* Intel box. Ultron-gated before first run. |
| **Higgsfield `soul_2`** | ⚠️ free-plan credits | ✅ via MCP connector NOW | 0.12 cr each, ~80 from current balance, then depletes (refill cadence unknown). Use for *quick agent-driven* start frames while credits last; fall back to `sd.cpp` for unlimited free. |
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

## Open-Generative-AI — the adopted free console

`github.com/Anil-matcha/Open-Generative-AI` — real, MIT, 20k★. **Adopted into the stack (Kenneth's call, 2026-06-19)** as the unified free generation console.

**What we use it for (free only):**
- **`sd.cpp`** — local CPU image gen, no key, unlimited. The **primary free image engine** (Tier 1). Runs on this Intel box.
- **`Wan2GP`** — local video engine. BYO-GPU, so run it on a **free Colab/Kaggle GPU** for the animate step (Tier 0).
- One self-hosted UI instead of juggling separate notebooks. Also does lipsync.

**What we do NOT use (stays off unless Kenneth opts to pay):**
- The **Muapi.ai cloud key** — that's the paid path (Kling/Veo/Sora). Run fully local, skip the key, to stay free.

**Security gate — Ultron audit: GO (conditional), 2026-06-19.** Brief: `JARVIS/wiki/raw/agents/ultron/2026-06-19-open-generative-ai-adoption.md` (0 P0, 2 P1 clone-time gates). Clean by open-source standards — no install hooks, MIT, real maintainer, keyless path genuinely keyless. The risk is running it on the box that holds your secrets, not the code. **Hardened first-run procedure (do all of it):**

1. **Clone canonical + pinned only:** `git clone --recurse-submodules --branch v2.0.0 https://github.com/Anil-matcha/Open-Generative-AI.git` — then confirm `git rev-parse HEAD` / `git tag --points-at HEAD` = `v2.0.0`, owner `Anil-matcha`, ~20k★. **Never a DM'd/Discord/shortened link or a fork** (`avabbbb`, `sunnychase`, `ClabstreamTeam` — typosquats).
2. **Isolate (pick one, strongest first):** **WSL2** (no access to Windows `.env`s) ▸ dedicated **non-admin Windows user** owning only the app dir ▸ at minimum a dir **outside any repo holding secrets** (not under JARVIS).
3. **Inspect submodules before building:** `git submodule status` (expect 3 — one pulls from `SamurAIGPT`, a different org); skim each submodule + workspace `package.json` for install hooks.
4. **Install pinned, then audit:** `npm ci` (not `npm install`), then `npm audit` — stop on any critical.
5. **Run web mode:** `npm run dev`. **Do NOT** install the NSIS `.exe` or run `electron:dev`.
6. **Watch egress ~5 min first launch** (`Get-NetTCPConnection` snippet in the brief) — expect HuggingFace only in keyless mode, nothing else.
7. **Weights: `.safetensors` only**, never `.ckpt`/`.pt` (pickle = code-on-load). Set `OPEN_GENERATIVE_AI_LOCAL_AI_DIR` to a scratch path.

**Key hygiene:** staying keyless (no Muapi) keeps it free and dormant on the one localStorage finding. If Muapi is ever added, scope a low-limit key, treat localStorage as plaintext-at-rest, rotate on suspicion.

**Install state — INSTALLED & RUNNING (2026-06-19).** Per the hardened procedure, in **WSL2 Ubuntu** (isolated from Windows/JARVIS secrets):
- Location: `~/apps/Open-Generative-AI` (WSL filesystem), pinned to tag `v2.0.0`, native Node 24 LTS via nvm.
- Installed with `npm ci --ignore-scripts` (no lifecycle scripts ran) → `npm run build:packages`. Audit: 0 critical (16 high are dormant `node-gyp`/build-toolchain deps; left as-is, not force-fixed). Next.js telemetry disabled.
- **Run it:** `wsl` → `cd ~/apps/Open-Generative-AI && export NVM_DIR=$HOME/.nvm && . $NVM_DIR/nvm.sh && npm run dev` → open **http://localhost:3000** in the Windows browser (WSL localhost forwarding). Web mode only — never the Electron `.exe`.
- Keyless (no Muapi). First image generation downloads the chosen `sd.cpp` weights — use **safetensors only** (Z-Image Turbo / Dreamshaper / Realistic Vision); watch egress goes to HuggingFace only.

---

## Hard rules (inherited by all three agents)

1. **Video-primary, free-surface.** Default output is motion video; the animate step runs on a free surface (Colab-LTX default, free-tier hosted backup). Agents produce start frame + exact prompt + which surface — never a claimed auto-export on this box.
2. **Free-first.** Reach for paid (Higgsfield basic+ / Muapi) only when Kenneth explicitly opts to pay for headless end-to-end. Default everything to the free path.
3. **Honest about the manual step.** Say plainly: "this clip needs you to run the Colab cell / the free web UI." Don't imply the agents generated it.
4. **No synthetic founder.** AI video supplements Kenneth (B-roll/atmosphere); it never impersonates his face or voice.
5. **Audit new tools.** Any repo/MCP (incl. Open-Generative-AI) goes through Ultron before it runs. Never a DM'd link or unverified fork.
6. **Never automate publishing.** Kenneth posts every export himself.

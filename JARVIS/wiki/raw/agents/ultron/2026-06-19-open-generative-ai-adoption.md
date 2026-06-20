---
agent: ultron
mode: audit
surface: other
date: 2026-06-19
scope: Pre-adoption supply-chain + first-run safety review of Anil-matcha/Open-Generative-AI (local CPU image gen via sd.cpp, no Muapi key) on Kenneth's primary Windows daemon box
p0_count: 0
p1_count: 2
p2_count: 3
p3_count: 2
vision_topics: 2
top_finding: No install-time code execution (no postinstall hooks) — but running a 20k-star monorepo + 3 submodules + an Electron app on the box that holds Supabase/daemon creds is the real risk; isolate, don't trust.
---

# Open-Generative-AI: pre-adoption security audit — 2026-06-19

## Scope

In scope: adopting **github.com/Anil-matcha/Open-Generative-AI** as a free local image-generation engine for the Alt. Ego marketing stack. Reviewed: repo identity/provenance, `package.json` scripts + deps, `npm run setup` chain, `.gitmodules`, `scripts/stage-local-ai-binary.js`, Muapi key handling, sd.cpp/Wan2GP model behavior, Windows isolation. Kenneth's intended config: **local CPU image engine only, no Muapi key, video pushed to free Colab GPU.**

Not in scope: the Muapi cloud path's own security (he's skipping the key); a line-by-line audit of the full source tree (can't clone here — see "Not checked"); the Wan2GP repo itself (he runs that on disposable Colab, not the box).

Access used: public GitHub via WebFetch only. No clone, no execution. **Everything below must be re-verified on clone before first run** — a README and a package.json are necessary but not sufficient.

## Threat model

Realistic adversaries for a solo founder pulling a popular open-source AI tool onto his daemon box:

1. **Repo-substitution / typosquat attacker.** This project has *at least three near-identical copycat forks* (avabbbb/Open-Higgsfield-AI, sunnychase/open-higgsfield-ai, ClabstreamTeam/Open-Higgsfield-AI) using the same README and "Higgsfield" branding. The motive is to get you to clone the *wrong* repo — one with a poisoned `setup` script or a swapped binary. A DM'd or Discord-posted link is the classic delivery. This is the single most likely attack here.
2. **Supply-chain via dependency / submodule.** The tool is an Electron + Next.js monorepo with 3 git submodules and an `axios`/`electron-builder` dependency tree. A compromised transitive npm package or a hijacked submodule remote runs with Kenneth's full user privileges the moment he builds — same box that holds Supabase service creds, the GROQ key (still live per memory), jarvis-voice tokens, and `.env` files across repos.
3. **Bundled-binary tampering.** sd.cpp ships as a pre-built native binary staged into the Electron app. A native binary is opaque — if the *release artifact* were swapped (compromised maintainer account, or a fork's release), you'd be running arbitrary native code, not reviewable JS.

Note this is NOT a nation-state model. It's opportunistic: wrong-repo clone, or a poisoned dep/binary riding a popular project. The defense is provenance + isolation, not deep code audit.

## Findings

### P0 — fix before next deploy

None. No install-time code execution path was found (see [P1-1] for why that conclusion is provisional).

### P1 — fix this week

#### [P1-1] Naming-confusion / repo-substitution risk is live and easy to trip
- **Where:** Repo identity. Canonical = `github.com/Anil-matcha/Open-Generative-AI` (20.1k stars, MIT, latest release **v2.0.0**, 2026-05-23). Copycats surfaced in search: `avabbbb/Open-Higgsfield-AI`, `sunnychase/open-higgsfield-ai`, `ClabstreamTeam/Open-Higgsfield-AI` — all reuse the exact README and "Higgsfield" branding.
- **What:** The forks are functionally indistinguishable on a search page. There is *also* an unrelated, legitimate `higgsfield-ai/*` org (the real Higgsfield company) plus a `claude_ai_Higgsfield` MCP **already wired into Kenneth's environment** — so the word "Higgsfield" is heavily overloaded in his world. A wrong-repo clone, or conflating this CLI with the Higgsfield MCP, is a plausible operator error.
- **Why it matters:** A fork can carry a modified `setup` script, a different submodule remote, or a swapped sd.cpp binary. Cloning the wrong one hands an attacker code execution on the daemon box.
- **Fix:** Clone **only** by exact owner + pinned tag, never a link from anywhere but github.com/Anil-matcha:
  ```bash
  git clone --recurse-submodules --branch v2.0.0 \
    https://github.com/Anil-matcha/Open-Generative-AI.git
  ```
  Then verify you're on the intended commit before running anything: `git rev-parse HEAD` and `git tag --points-at HEAD` should show `v2.0.0`. Confirm star count (~20k) and that the owner is `Anil-matcha` in the GitHub UI. **Never** clone from a DM'd, Discord, or shortened link.
- **Effort:** XS

#### [P1-2] Submodule pulls from a *different* GitHub org (SamurAIGPT) — expand the trust boundary deliberately
- **Where:** `.gitmodules`. `setup` runs `git submodule update --init --recursive`, which clones:
  - `packages/Open-Poe-AI` → `Anil-matcha/Open-Poe-AI` (same maintainer — expected)
  - `packages/Open-AI-Design-Agent` → `Anil-matcha/Open-AI-Design-Agent` (same maintainer — expected)
  - `packages/Vibe-Workflow` → **`SamurAIGPT/Vibe-Workflow`** (a *different* org)
- **What:** Trusting `Anil-matcha` does not transitively mean trusting `SamurAIGPT`. (SamurAIGPT is in fact an alias/org associated with the same author, but the submodule pins to whatever the parent repo references — you inherit a third party's supply chain.) Submodules are pinned to a commit SHA in the parent, which is good, but `--recursive` means any nested submodules come along too.
- **Why it matters:** Each submodule is code that gets `npm run build:packages`-compiled and bundled. A compromise in any of the three runs on Kenneth's box at build time.
- **Fix:** After clone, before `npm run setup`, inspect what came down: `git submodule status` (confirm 3 entries, no surprises) and skim each submodule's own `package.json` for `postinstall`/`preinstall`/`prepare` hooks (the root has none — verify the children don't either). If any submodule has an install hook, stop and review it. Pin discipline is already enforced by the parent repo's recorded SHAs — don't run `git submodule update --remote` (which would float them to latest).
- **Effort:** S

### P2 — fix this month

#### [P2-1] sd.cpp ships as a pre-built native binary; model-weight source is unspecified in docs
- **Where:** `scripts/stage-local-ai-binary.js` + in-app model downloader. The stage script *copies a local pre-built binary* into the build (no remote download, no checksum — confirmed by reading it). The README says weights "download inside the app… nothing installed system-wide," but **does not name the host** (HuggingFace vs civitai vs custom CDN).
- **What:** Two unknowns: (a) the native sd.cpp binary's provenance — it's whatever the release/repo ships, opaque to review; (b) the model-weight download host, which is also a network endpoint and a code/data-integrity surface (a malicious .safetensors is low-risk for RCE but model files have had parser-exploit history; `.ckpt` pickle files are the dangerous format).
- **Why it matters:** Native binary = un-reviewable code. Weight host = un-vetted network call. Neither is exploited *today*, but both are trust delegations you're making blind.
- **Fix:** (1) Prefer the **source-built `setup` path over the pre-built desktop `.exe` installer** — building from the pinned tag is more auditable than trusting an NSIS installer artifact. (2) When the app downloads a model, watch the network (see [P2-2]) and confirm the host is HuggingFace or a reputable CDN. (3) Only use `.safetensors` weights, never `.ckpt`/`.pt` (pickle = arbitrary-code-on-load). Z-Image Turbo / Dreamshaper / Realistic Vision are all available as safetensors.
- **Effort:** S

#### [P2-2] No documented telemetry — but "no mention" ≠ "verified none"
- **Where:** README / docs. No analytics or update-checker endpoint is documented. Absence of a privacy claim is not absence of telemetry.
- **What:** Electron apps commonly phone home via an auto-updater (`electron-updater`) or crash reporter even when undocumented. The dep list shows `electron-builder` but not `electron-updater` at the root — promising, but submodules/workspaces weren't fully enumerated.
- **Why it matters:** On the daemon box, an outbound call you didn't expect is an exfil channel if any dep is later compromised.
- **Fix:** On first run, watch egress for ~5 min. PowerShell, no extra tooling:
  ```powershell
  Get-NetTCPConnection -State Established |
    Where-Object { $_.OwningProcess -in (Get-Process *electron*,*open-generative* -ErrorAction SilentlyContinue).Id } |
    Select-Object RemoteAddress, RemotePort, OwningProcess
  ```
  Expected destinations: the model host (HuggingFace), and **nothing else** in no-key/local mode (no Muapi traffic since he's keyless). Any other persistent remote = investigate. Better: run it the first time behind a per-app firewall rule that allows only the model host.
- **Effort:** S

#### [P2-3] Running on the primary daemon box is the actual exposure, not the code
- **Where:** Host. The box runs jarvis-voice/tts, holds Supabase service-role creds, the still-live GROQ key (per memory — never actually rotated), and `.env` files across multiple repos.
- **What:** Even a *clean* tool, if a dep is later compromised, runs as Kenneth's user and can read every one of those secrets. The tool needs zero access to any of them.
- **Why it matters:** Blast radius. The image generator has no legitimate reason to touch Supabase, JARVIS runtime, or any `.env` — but at his user privilege level it can.
- **Fix (isolation — pick one, in order of strength):**
  1. **Best, low-friction for Windows:** run inside **WSL2** (separate Linux filesystem, no access to Windows `.env`/creds unless you mount them). The model engine is happy on Linux; this also sidesteps the Electron desktop installer entirely (use `npm run dev` web mode).
  2. **Good:** a dedicated **non-admin Windows local user account** that owns only `C:\open-generative-ai\` and the model dir (`OPEN_GENERATIVE_AI_LOCAL_AI_DIR` → a path under that account). It cannot read Kenneth's user-profile `.env`s.
  3. **Acceptable minimum:** a dedicated directory **outside** any repo that holds secrets, run `npm run dev` (web, not the Electron `.exe`), and **never** run `npm run electron:dev`/install the desktop app. Set `OPEN_GENERATIVE_AI_LOCAL_AI_DIR` to a scratch disk path.
  - Do **not** run `npm run setup` from inside the JARVIS repo or any folder under it.
- **Effort:** M (WSL2) / S (dedicated dir)

### P3 — backlog

#### [P3-1] Lockfile-pin the install for repeatability
- **What/Fix:** Use `npm ci` (consumes `package-lock.json` exactly) instead of `npm install` inside the setup chain where possible, so the dep tree can't float between the audit and the install. The repo ships `package-lock.json` — good. `npm ci` makes the pin enforced, not advisory.
- **Effort:** XS

#### [P3-2] If he ever adds the Muapi key, store it server-side, not in localStorage
- **Where:** `ApiKeyModal.js` → browser **localStorage**. Per docs the key is sent only to Muapi endpoints (good), but localStorage is readable by any XSS in the app and persists in plaintext on disk.
- **What/Fix:** He's keyless now so this is dormant. If he ever adopts the cloud path: scope a low-limit Muapi key, treat localStorage as plaintext-at-rest, and rotate on any suspected exposure. Don't reuse it anywhere.
- **Effort:** XS (when/if relevant)

## Not checked

- **The actual source tree** — can't clone/execute in this environment. The "no postinstall hook" conclusion is from the **root** `package.json` only; the 3 submodules' and 3 workspaces' (`studio`, `workflow-builder`, `ai-agent`) own manifests were not individually read. **Verify on clone** (see [P1-2] fix).
- **`npm audit` / Dependabot on the dep tree** — run `npm audit` after `npm install` and before first launch; report any high/critical. The Electron + electron-builder chain is large.
- **The native sd.cpp binary's signature/checksum** — opaque; no in-repo hash to verify against. Mitigated by source-build preference and egress watching.
- **The model-weight host** — undocumented; verify by watching the network on first download ([P2-2]).
- **Wan2GP** — explicitly out of scope (runs on disposable Colab, not the box). If he ever runs it locally, it gets its own audit.

## For Vision (knowledge-gap topics)

- How to verify open-source repo provenance under naming-confusion / typosquat pressure — pinned-tag clones, commit verification, distinguishing canonical from copycat forks  [ultron other 2026-06-19 P1]
- npm/Electron supply-chain attack surface at install time — install hooks (pre/post/prepare), git-submodule trust inheritance, and lockfile pinning (`npm ci` vs `npm install`)  [ultron other 2026-06-19 P1]

## Next pass

After clone, a 15-minute on-box pass: read the 3 submodule + 3 workspace `package.json` files for install hooks, run `npm audit`, and watch first-run egress. If he later wires the Muapi key or runs Wan2GP locally, each is a separate audit. Worth pairing with finally rotating that GROQ key while we're hardening the box (open item from memory).

# Scope — wiring voice JARVIS (ElevenLabs) to the Obsidian vault

Status: scoping. No code written. Decision needed before build (§3).

---

## TL;DR

The vault is already wired. `orchestrator.handle(text, channel="text", ...)` in
`jarvis-voice/jarvis_voice/orchestrator.py` already does capture, park, decide,
agent dispatch, shell, self-answer, morning brief, and resume — and returns plain
text. The Telegram channel (`text_channel.py`) is a thin wrapper around it. There's
even a `--handle` CLI that turns one utterance into JSON.

So the work is **not** building vault logic. It's exposing the existing orchestrator
to ElevenLabs' cloud, which lives off-machine. That reduces to two problems:

1. **Integration shape** — how ElevenLabs talks to the orchestrator (§3).
2. **Reachability + security** — ElevenLabs runs in the cloud; the orchestrator runs
   on Kenneth's Windows desktop. Something has to bridge that gap without exposing a
   remote shell to the internet (§4). This is the hard part, not the wiring.

---

## 1. What already exists (reuse, don't rebuild)

- `orchestrator.handle(utterance, channel=..., text_responder=...)` — the single
  entry point. `channel="text"` means: don't drive the local speaker, return all
  output in `result.spoken` / `result.detail`. Already handles:
  - vault_write (capture / park / decide / area-status, via `router.route` → `vault.append`)
  - dispatch (mercedes / aston / bugatti / ferrari / bmw, async, with readback)
  - shell (allowlisted Windows commands)
  - self_answer (one-line factual)
  - speak_brief / speak_resume (returns the script as text over non-voice channels)
  - converse (decide / coach) — **refuses cleanly over non-voice channels today**
- `text_channel.TelegramChannel` — the template. In-process daemon thread, shares
  the one orchestrator instance, allowlist auth, async dispatch completions routed
  back via a per-message `responder` closure.
- `main.py` `--handle UTTERANCE` — builds a standalone orchestrator, runs one text
  utterance, prints JSON. Proof the orchestrator runs headless.
- Wiring point in `main.py`: Telegram is started ~L736 only if `cfg.telegram.enabled`
  and an orchestrator exists. A new channel mirrors this exactly.

## 2. What's missing

- A network surface ElevenLabs can call. Telegram works because Telegram polls *out*
  to Telegram's cloud. ElevenLabs needs to call *in* — to a local machine with no
  public address. So: a small HTTP server in-process + a tunnel + auth.

---

## 3. THE DECISION — integration shape

Two viable architectures. They diverge enough that the build differs materially.

### Option A — ElevenLabs Gemini brain + server tools (RECOMMENDED for v1)

ElevenLabs keeps the Gemini Flash LLM as the conversational layer (the persona +
first-message in `elevenlabs-agent.md`). We add **server tools** (webhooks) that
Gemini calls when the user wants to *do* something to the system:

- `ask_jarvis(text)` — single catch-all tool → `orchestrator.handle(text, channel="elevenlabs")`
  → returns `spoken`. Simplest: one tool, the orchestrator's own classifier routes.
- Or split into explicit tools (`capture`, `park`, `dispatch_agent`, `morning_brief`,
  `resume_area`) for tighter arg control and so Gemini narrates better.

  Pros: fastest to first working call. Reuses the orchestrator wholesale. Keeps the
  polished ElevenLabs turn-taking, interruption, and voice. Gemini handles chitchat
  and self-answer for free.
  Cons: two brains (Gemini in cloud + orchestrator's Groq classifier). Persona lives
  in the ElevenLabs prompt, routing lives in the orchestrator — a split.

### Option B — Custom LLM = the orchestrator

Point ElevenLabs' "Custom LLM" at an OpenAI-compatible `/chat/completions` endpoint
that *is* the orchestrator. ElevenLabs does STT + TTS + turn-taking only; every user
turn hits the orchestrator, which classifies, acts, and returns the spoken reply as
the assistant message.

  Pros: one brain, one persona, one router. Truest reuse of the existing system.
  No duplicated routing logic.
  Cons: must implement an OpenAI-compatible **streaming** (SSE) chat-completions
  endpoint — more upfront engineering than a couple of webhook handlers. The nice
  ElevenLabs system-prompt/first-message become mostly inert (orchestrator owns
  behavior). Converse mode still needs a decision (refuse, as today, for v1).

**Recommendation:** Option A for v1 — fastest path to "JARVIS, capture this" working
over a phone call, with near-zero new logic. Graduate to Option B only if the
two-brain split starts producing routing disagreements in practice.

---

## 4. THE HARD PART — reachability + security

ElevenLabs is cloud-hosted. The orchestrator runs on Kenneth's desktop behind a home
NAT. Bridging that means a public ingress, and a public ingress to `handle()` is a
**remote-shell risk** — the orchestrator can run allowlisted Windows commands, and a
leaked token would hand that to whoever has it.

Decisions to lock before any code ships:

1. **Tunnel.** Cloudflare Tunnel (named, free, stable hostname, no inbound port) is
   the right call over ngrok (rotating URLs on free tier). The daemon binds
   `127.0.0.1:PORT`; the tunnel fronts it.
2. **Auth.** ElevenLabs server tools support custom headers. Require a strong bearer
   token (32+ bytes) on every request; reject anything else with 401 before the
   orchestrator sees it. Store the token in `.env`, never in config.yaml.
3. **Shell stays OFF on this channel — non-negotiable.** Add a per-channel guard so
   `channel="elevenlabs"` forces `shell.enabled=False` regardless of global config.
   A voice agent reachable from a phone must not be able to run commands on the
   desktop. (Ultron should review before this goes live.)
4. **Bind localhost only.** The HTTP server never binds `0.0.0.0`; only the tunnel
   reaches it.
5. **Rate-limit + log.** Every inbound call logged to `runtime/`; basic per-minute
   cap so a leaked token can't hammer dispatch (which spends agent API quota).

---

## 5. Build plan (Option A, v1)

New module `jarvis_voice/http_channel.py`, mirroring `text_channel.py`:

1. Stdlib `http.server` (or a tiny ASGI app) bound to `127.0.0.1:PORT`, run on a
   daemon thread, started from `main.py` under `if cfg.elevenlabs.enabled`.
2. Routes:
   - `POST /tool/ask_jarvis` — body `{text}`, bearer-auth, →
     `orchestrator.handle(text, channel="elevenlabs")` → `{spoken}`.
   - (optional) explicit `/tool/capture`, `/tool/dispatch`, `/tool/morning_brief`,
     `/tool/resume`.
   - `GET /health` — for tunnel + uptime checks.
3. Per-channel shell guard in the orchestrator (or pass a `shell_cfg` override when
   `channel="elevenlabs"`).
4. Config: add an `elevenlabs` block to `config.yaml` (enabled, port, token_env,
   rate_limit) + `ELEVENLABS_TOOL_TOKEN` slot in `.env.example`.
5. Async dispatch readback: ElevenLabs tools are request/response, so a dispatched
   agent finishing 3 minutes later can't speak back into a closed call. v1: tool
   returns "On it — Mercedes is on the case; the brief lands in your vault." The
   existing Telegram channel remains the place agent completions surface.
6. Cloudflare named tunnel → stable hostname → paste tool URLs into the ElevenLabs
   agent's server-tools config.

## 6. Effort

- `http_channel.py` + config + main wiring: ~half a day (Telegram is the template).
- Per-channel shell guard + auth + rate-limit: ~2 hours.
- Cloudflare tunnel setup + ElevenLabs tool config + end-to-end test: ~2 hours.
- Total: ~1 focused day for a working "call JARVIS, it writes to the vault" v1.

Option B adds ~1 day for the streaming OpenAI-compatible endpoint.

## 7. Open questions for Kenneth

1. Option A (server tools, recommended) or B (custom LLM = orchestrator)?
2. Confirm: shell **disabled** on the ElevenLabs channel for v1? (Strong yes.)
3. Single `ask_jarvis` catch-all tool, or explicit per-action tools?
4. Is the desktop daemon up often enough that a phone-reachable JARVIS is useful, or
   does this need to run somewhere always-on first? (Reachability assumes the daemon
   is running.)

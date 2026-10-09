# 2026-10-09: midas and pagani move from Hermes (Gemini/Mistral) to the Claude headless lane

**Decided by:** Kenneth, directly, in the JARVIS session on 2026-10-09. His answer to the Routing Council question staged by ANVIL (`os/forge/proposals/2026-10-09-midas-pagani-aston-lanes.md`, P1) was: "yes move midas and pagani". The council staged the question; Kenneth ratified it.

**Supersedes, for these two agents only:** `decisions/2026-08-23-class-a-third-party-egress.md`. That decision kept all 16 Hermes profiles on NVIDIA/Gemini/Mistral, with per-payload egress guarding. midas and pagani now leave that lane. The other 14 Hermes profiles are unaffected.

## The call

- **Engine.** midas and pagani run on the `claude -p --agent` engine. Both are added to `_CLAUDE_ONLY_AGENTS` (`jarvis-voice/jarvis_voice/subagent_client.py`) and its PowerShell twin (`bin/agents/_message.ps1`), so `default_engine()` routes them to Claude even though their Hermes profiles still exist on disk.
- **Route.** `routing/policy.json` `agent:midas` and `agent:pagani`: `claude-sonnet-5`, effort medium, Class A. This is the same rationale as `loop:altego-content`: pre-beta Alt. Ego positioning and unreleased product framing.
- **Ledgered runs.** Each gets a `_runner.ps1` registry lane, so its runs write `runtime/agent-usage.log`. Hermes runs never did, which is why pagani looked "never run".
- **Triggers (P2).** midas's autoresearch freshness check and pagani's watcher point at the directory midas actually writes. Without this, neither agent restarts under any engine.
- **No new nightly schedule.** Kenneth makes Alt. Ego reels by hand (`feedback_altego_reels_manual.md`), so these run on their triggers and on demand, not on a fixed clock.

## Why

- Neither has produced anything scheduled in 6+ weeks. Every bus dispatch to them that reached Hermes either timed out (420 s, 720 s) or wrote an unledgered brief.
- Their payloads carry vault context, which makes them Class A. Class A shouldn't sit on Mistral or Gemini, and the prepared `config.yaml.anthropic-2026-08-23.ready` files show this move was already staged once.
- The Claude headless path enforces the fleet Higgsfield deny (`bin/lib/fleet-deny.json`). Hermes doesn't.

## What it doesn't change

- Nothing auto-posts. Kenneth posts every reel by hand.
- Free generation only. Stills come from Cloudflare FLUX.1-schnell. No Higgsfield, no Pollinations.
- The other 14 Hermes profiles, and the 2026-08-23 egress ruling for them.

**Kill condition:** midas plus pagani on the Claude lane cost more than $10/week in `runtime/agent-usage.log`, and no brief from either reaches a posted Alt. Ego reel within 21 days. If both hold, demote them to on-demand only.
**Kill check:** 2026-10-30

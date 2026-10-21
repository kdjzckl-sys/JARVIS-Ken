# Teams remote front door — build brief

**Routed by JARVIS on Kenneth's instruction.**
**Date:** 2026-10-21
**Owner OS:** forge (ANVIL) — infra the other four run on
**Operator:** anvil roster (stark build, ultron gate)

## What Kenneth said

> "is it possible to make my entire multi-os on vercel and communicate to through teams (it will then start in the terminal when my computer is off, asleep or on)"
> → after the tradeoff readout: "I would say teams remote front door and always on compute"

Decision taken: the fleet stays on the box (box is being set always-on in the same session). What's commissioned here is **only the thin remote front door**: Kenneth messages JARVIS from Teams on his phone, the message lands on the box, JARVIS acts, the reply comes back in the same Teams thread.

## What the seat should do

Design and build the thin relay. Target shape (challenge it if a simpler one survives review):

1. **Teams side:** Azure Bot registration (dev tenant / M365 account Kenneth already has). Bot receives his DMs.
2. **Relay endpoint:** webhook the bot posts to. Two candidates to evaluate:
   - **Vercel relay** — dumb forwarder + small queue so messages survive a box reboot. Holds bot auth secret only. NEVER holds Anthropic keys, loop prompts, or pipeline state (Class A stays on the box).
   - **Tailscale Funnel direct to the box** — no third-party relay at all; acceptable now that the box is always-on. Fewer moving parts, no queue.
3. **Box side:** message lands in the existing jarvis-voice channel seam → inbox/bus → daemon picks it up → reply routed back through the bot.

## Known constraints (do not relitigate)

- **Reuse the jarvis-voice channel layer.** Email/SMS/ElevenLabs channels are BUILT (off); Slack+Telegram were REMOVED. Teams is a new channel on the existing seam, not a parallel system.
- **Inbound Teams messages are untrusted input** — same sanitizer/choke-point treatment as hermes-mail inbound. Only Kenneth's AAD identity may be accepted; drop everything else.
- **Ultron gates before live** (CLAUDE.md §6 — any new external surface = supply-chain + injection + auth audit). Staged until audited.
- Pin all package versions; no @latest.
- The relay changes no permissions: it injects a message, it does not grant send/exec authority. Existing draft-only / auto-send gates all still apply to whatever the message triggers.
- No LinkedIn or outbound actions triggered headless from this channel beyond what's already ratified.

## Unknowns for the seat to resolve

- Azure Bot registration on Kenneth's tenant: which account, and does the free tier cover a single-user bot.
- Vercel relay vs Tailscale Funnel — pick one with a one-paragraph justification; default to the simpler one that passes Ultron.
- How the daemon's reply path authenticates back to the Bot Framework (token refresh on a box that may have just woken).

## Done means

Kenneth sends "status" from Teams on his phone with the laptop lid closed → gets a reply from JARVIS within a minute. Ultron audit brief written before the endpoint goes public.

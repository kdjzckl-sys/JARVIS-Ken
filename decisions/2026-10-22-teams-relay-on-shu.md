# 2026-10-22 — The Teams relay runs on Kenneth's SHU account

**Status:** active
**Decided by:** Kenneth, directly. The instruction came through JARVIS on 2026-10-21 ("for the teams relay i want to do it on my shu account for now and that is the override"). He answered the follow-up questions in ANVIL's session, and he ratified filing on 2026-10-22 ("file it"). Drafted by ANVIL at `os/forge/proposals/2026-10-22-decide-teams-on-shu.md`. This is the `/decide` that ultron's go-live checklist (step 10) requires before Funnel.
**Amends:** `decisions/2026-10-21-send-authority-override.md`. Where it says "Kenneth's AAD identity", that now means his SHU identity. Nothing else in it changes.

## The call (Kenneth's words)

- Tenant: "for the teams relay i want to do it on my shu account for now and that is the override"
- SHU acceptable-use policy: "I accept it, skip the read." The AUP read is waived, and he owns that risk.
- If SHU blocks app registration or custom-app upload: "Ask SHU IT to enable it." There is no owned-tenant fallback.
- Duration: "Only on a kill condition." This decision holds until a kill condition fires.

## What it covers

- The Teams front door and the hash-bound approval relay both run in the SHU tenant (`51f07c22-53b7-44df-b97c-a13261d71075`).
- Teams is a Class A transport into SHU's retention and eDiscovery, and Kenneth can't purge it.

## Controls that still bind

These are from ultron's audit, `os/forge/audits/2026-10-21-remote-floor-and-shu.md`.

- **Remote-channel floor.** Remote agents get Read, Grep, Glob and WebSearch only, with no MCP servers. Account lookups are limited to calendar and Spotify. Remote captures are quarantined.
- **TOTP step-up.** A fresh code opens a 4-hour window, and every approval needs its own fresh code. Codes are single-use across Teams and approvals.
- **SHU reply policy.** Replies are capped at 1,200 characters and contact details are masked. On SHU, approval cards show only a pointer, not the content.
- **Mail stays off over Teams.** Gmail is the recovery inbox for GitHub, Vercel, Neon and Stripe.
- **Nothing installs before ultron's round-2 re-gate passes.** As of filing, that re-gate has stalled twice on RAM and has not ruled.

## The risk he accepted, stated so it isn't lost

SHU admins can reset the identity. The TOTP code is the only factor they can't reset. If SHU IT flags the bot, the account lost is lionelke@shu.edu, his S&T recruiting channel. He waived the AUP read knowing this.

## Kill condition

**Kill condition:** Any one of these:
- an SHU sign-in Kenneth doesn't recognize
- a password or security-info change he didn't make, or his password stops working
- Teams traffic he didn't send
- 4 or more "Locked" replies in one ET day

Response, within the hour: `tailscale funnel --https=8443 off`, set `teams.enabled: false`, then rotate the bot secret and the TOTP seed.

**Kill check:** 2026-11-21

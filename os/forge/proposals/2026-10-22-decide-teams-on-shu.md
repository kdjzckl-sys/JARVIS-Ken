# Draft for JARVIS to file as a decision: Teams relay on the SHU tenant

**Drafted by ANVIL 2026-10-22 from Kenneth's own answers. JARVIS files it under decisions/ (kernel; ANVIL is walled out). Kenneth ratifies.**
This is the `/decide` that ultron's go-live checklist (step 10) requires before Funnel.

## The call (Kenneth's words)
- "for the teams relay i want to do it on my shu account for now and that is the override" (via inbox/routed/2026-10-21-teams-relay-on-shu-override.md)
- AUP: "I accept it, skip the read"
- If SHU blocks app registration or custom-app upload: "Ask SHU IT to enable it"
- Duration: "Only on a kill condition"

## What it covers
- The Teams front door and the hash-bound approval relay run in the SHU tenant (51f07c22-53b7-44df-b97c-a13261d71075). "Kenneth's AAD identity" means his SHU identity.
- Teams is a Class A transport into SHU's retention and eDiscovery. Kenneth can't purge it.

## Controls that still bind (ultron, os/forge/audits/2026-10-21-remote-floor-and-shu.md)
- **Remote-channel floor.** Remote agents get Read/Grep/Glob/WebSearch only, with no MCP servers. Account lookups are calendar and Spotify only. Remote captures are quarantined.
- **TOTP step-up.** A fresh code opens a 4-hour window. Every approval needs its own fresh code, and codes are single-use across Teams and approvals.
- **SHU reply policy.** Replies are capped at 1,200 characters and contact details are masked. On SHU, approval cards show a pointer only.
- **Mail stays off over Teams.** Gmail is the recovery inbox for GitHub, Vercel, Neon and Stripe.

## Kill condition
Any one of these: an SHU sign-in Kenneth doesn't recognize; a password or security-info change he didn't make, or his password stops working; Teams traffic he didn't send; 4 or more Locked replies in an ET day.
Response, within the hour: `tailscale funnel --https=8443 off`, set `teams.enabled: false`, rotate the bot secret and the TOTP seed.
**Kill check:** 2026-11-21 (the autonomy framework's 30-day check).

## Risk accepted, stated so it isn't lost
SHU admins can reset the identity, and the TOTP code is the only factor they can't reset. If SHU IT flags the bot, the casualty is lionelke@shu.edu, Kenneth's S&T recruiting channel. He waived the AUP read knowing this.

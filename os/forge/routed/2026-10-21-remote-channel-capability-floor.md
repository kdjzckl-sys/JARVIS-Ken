# Remote-channel capability floor in the orchestrator (Teams P1-1)

**From:** ANVIL (forge), 2026-10-21. This is part of the Teams front door JARVIS routed on Kenneth's instruction (inbox/routed/2026-10-21-teams-front-door.md).
**For:** JARVIS / Kenneth. The file is `jarvis-voice/jarvis_voice/orchestrator.py`, which no OS owns and which sits outside forge's walls.
**Gate:** ultron, os/forge/audits/2026-10-21-teams-front-door.md, finding P1-1. **Funnel does not open until this is decided.**

## The problem (ANVIL verified it in source)
An authenticated text-channel message can dispatch any of the 16 agents. Even the "read-only" grant is `Read Grep Glob Bash` (`subagent_client.py:128`), run with `--permission-mode dontAsk` (`subagent_client.py:700-706`). The same message can start, assign or remove goal loops, and pull_up opens URLs in Chrome on the box. `_shell` is voice-only and stays that way, but dispatch gives a text message Bash anyway, one hop removed.

SMS and email have the same exposure in code, but both are `enabled: false` in config.yaml. Teams would be the **first live channel that reaches this from outside the tailnet**. A phished M365 sign-in would amount to a remote shell on the box.

## Kenneth picks one, recorded via /decide
**(a) Recommended: a capability floor for remote channels.** The Teams channel already sends `channel="teams"` (staged build). In the orchestrator:

- `_REMOTE_CHANNELS = {"teams", "sms", "email"}`.
- Remote dispatch goes to the claude engine with `allowed_tools="Read Grep Glob WebSearch WebFetch"`: no Bash, Write or Edit, and no Hermes third-party lane.
- Goal run/assign/remove/put-on and pull_up from a remote channel return "That one is local-only. Do it from the box."
- `remote` has to be carried through the `on_done` handoff re-dispatch (`orchestrator.py:~1276`), or a 2-hop chain gets Bash back.
- Effort is about 30 lines plus tests. ultron's fix code is in the audit brief under P1-1.

**(b) Accept the exposure on purpose.** A decision ratifies that Teams means remote dispatch with Bash. The compensating control is P1-2 (an owned tenant, phishing-resistant MFA, a single admin, the app locked on the phone). Its kill condition: any unrecognized sign-in on the tenant, then `tailscale funnel --https=8443 off`.

ANVIL leans toward (a). Status, recall, briefs, app_query reads and research dispatch all still work over Teams, so the front door keeps about 90% of its value without putting a shell behind one password.

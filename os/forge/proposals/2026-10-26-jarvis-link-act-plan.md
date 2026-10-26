# JARVIS link: acting from it, not just looking (staged for ultron, then /board)

**From:** ANVIL, 2026-10-26. **Ask:** Kenneth, 10-26: *"i want to act fro[m], jarvis link"*, in reply to `Desktop/NEEDS-KENNETH-2026-10-26.md` (inbox/routed/2026-10-26-kenneth-answers.md, ANVIL section). That rules out the read-only snapshot as the whole answer.
**Status:** STAGED. Nothing is built, and nothing goes public before ultron's design gate and the /board verdict. /board is JARVIS's to convene. This file is the brief.
**Ultron design gate (10-26):** APPROVED TO /BOARD, with D1–D5 binding on the build. B rejected. 0 P0 / 5 P1. Full ruling: `os/forge/audits/2026-10-26-act-gateway-design.md`. Ultron's seat position: **the $0 path (Tailscale on the phone) wins unless Kenneth names a device that can't run Tailscale**; the tailnet today is the box and one iPhone.

### Binding on the build (ultron D1–D5, folded in below)
- **D1:** Funnel exposure is per host:port, **not per path**. Turning on :443 publishes every serve handler on :443, so :443 must carry **only** `/act`, verified daily with `tailscale serve status --json`. Re-verify the semantics at build time.
- **D2:** passkey enrollment is never reachable through Funnel (tailnet or console only). Otherwise whoever registers first owns the account.
- **D3:** `venture.resume` is an un-kill, so it is **removed** from the remote enum. Only `venture.pause` stays.
- **D4:** the approval card renders untrusted draft bytes on the page that signs. Render text only, under a strict CSP, with the hash computed server-side.
- **D5:** the `loop.run` allowlist excludes any loop that can send, and every run takes a TOTP step-up.
- Also: never trust `Tailscale-User-*` or `X-Forwarded-*` headers; every action is POST-only with an Origin check, and a GET never acts.
- **D8 (today, independent of this plan):** the existing tailnet act link exposes the full cockpit, shell intents included, gated only by tailnet membership. Kenneth should check tailnet ACLs and device approval, bind :3001/:3038/:3040 to loopback, and add a step-up on shell intents. Ultron flagged these as unverified (from an old memory).

## What I couldn't resolve (read this first)

1. **Box sleep decides whether any act link works.** Every action runs on the box, so a sleeping box means a dead link, whatever the URL. The 10-09 Modern Standby failures with the lid closed are not proven fixed. If they still happen, the act link works only while the laptop is awake, and the honest pitch is "act while the box is up."
2. **Phase B's blockers are this plan's blockers.** Any approval tapped from the link goes through `command_channel.decide()`. That stays blocked on stark's NEW-1 (verifiers hold the raw TOTP seed, so they need a verify-only key) and NEW-2 (a hand-written `.enabled` makes a lane live, so it needs a MAC'd enable), and on Kenneth's guard step: a `.env*` deny in `.claude/settings.json`, plus moving the TOTP seed out of `jarvis-voice/.env` to DPAPI and rotating it. Until those land, the link can't carry approvals at all.
3. **Whether this needs /board at all is a fair question.** Turning it off takes one command (`tailscale funnel --https=443 off`). It does, however, reverse an ultron ruling (10-21: no public action surface) and put shell-adjacent reach on the internet for the first time. I'm staging it for /board because the brief asked for that and because it changes a hard rule. JARVIS may rule it a `/decide` instead.

## Today, with no build: the act link already exists

`http://pf5j1vpp.tailbd7b13.ts.net:8080/` is the full cockpit, actions included. It works from any device signed into Kenneth's tailnet: install the Tailscale app on the phone, sign in, and open it. Nothing is exposed to the internet. The node key expires 2026-12-19. If "the JARVIS link" just means one link on the phone that both looks and acts, this is it, and it's free. The rest of this plan is only for acting from a device or network **without** Tailscale.

## The two public paths, and the pick

| | A. Tunnel + login (PICK) | B. Vercel relay |
|---|---|---|
| Shape | Tailscale Funnel on one dedicated path → a new, minimal **act gateway** on loopback (not the jarvis-ui cockpit) | The Vercel page writes action requests to its store; the box polls them and executes |
| TLS ends | on the box (Tailscale's relay can't decrypt) | at Vercel; requests sit at rest in a vendor store |
| What Kenneth sees before approving | the exact bytes, rendered by the box, so the approval is hash-bound | **nothing**: drafts and recipients are DENY off-box (10-21 ruling), so an approval is blind |
| 10-21 ruling | needs a fresh gate (public inbound) | violates it twice: "approvals never on Vercel", and "a write-back path from a public origin is a new command channel whichever way it flows" |
| Box asleep | no reply | the request queues, but nothing executes until the box wakes, so the queue buys only a late action (the same argument the Teams design made, DESIGN §1) |
| New vendor | none (Tailscale v1.102.2 already runs, and Teams' design already uses Funnel) | Vercel store as a command queue |

**Pick A.** B can't honestly carry the one action that matters most (approving an outbound draft), because the 10-21 ruling keeps the bytes off Vercel. Its one advantage, queueing while the box sleeps, delivers an action late, not an action. Vercel stays the **look** link. Its page gets an "Act" button that deep-links to the gateway, and that button carries no state, so nothing about the 10-21 allowlist changes.

## A, specified for ultron's gate

- **Surface:** `tailscale funnel --bg --https=443 --set-path=/act http://127.0.0.1:8772/act`. That's a dedicated port and path. `:8080` stays tailnet-only, and `8443 /api/teams` stays Teams'. Never `tailscale funnel reset` (it clears the shared serve config). Kill switch: `tailscale funnel --https=443 off` plus `act.enabled: false`.
- **A new gateway, not the cockpit.** The jarvis-ui cockpit (`:3001`) carries shell intents, free-text dispatch, notes and flag answers. None of it goes public. The gateway is a small loopback service with a **closed action enum** and no free-text input that reaches a model:
  1. `approval.decide(id, hash, approve|deny)`: the page shows the exact bytes. The tap signs the hash through `decide()`, with TOTP step-up (the shared counter in `command_channel/stepup.py`; on SHU, two codes). **Blocked until Phase B's blockers land.**
  2. `lane.kill(lane)` / `lane.pause(lane)`. **Resume is not remote.** A kill made from the internet is cheap and safe; an un-kill from the internet is the attack.
  3. `venture.pause` (`bin/fleet-pause.ps1`). Resume is local only (ultron D3).
  4. `loop.run(name)` for a name on a fixed allowlist that holds no sending loop, with no arguments, and a TOTP step-up on every run (ultron D5).
  - Not on it in v1: shell, agent dispatch with a prompt, goal create, notes, compass, anything that edits a file.
- **Auth, in order:** a WebAuthn passkey bound to Kenneth's device (the cockpit-vercel `__Host-` cookie pattern, a 503 when the env is missing), then a TOTP step-up for every action that sends or spends. Checked in the handler for every route, not only in middleware (the 08-17 portal P0). Requests are rate-limited, any auth failure is throttled, and there's no Server header. The endpoint is assumed scanned from day one, because the node name is in CT logs (Teams DESIGN §3).
- **Reach floor:** every gateway action enters through the remote-channel capability floor that went live 10-22 (`app_query --tools ToolSearch --permission-mode dontAsk`). A gateway action can't do anything Teams can't.
- **Audit trail:** one ledger. Gateway actions append to the command-channel hash-chained ledger with `surface: act-gateway`, so Teams and the link don't split the trail (10-21 ruling, Actioning point 2). The morning brief's "sent as you" section counts them.
- **Class A in transit:** an approval card's bytes do cross the internet, to Kenneth's authenticated browser, end to end inside Tailscale's TLS. That's the same exposure class as Teams replies today, and it is the line /board is ratifying.

## Board brief (for JARVIS to convene)

- **Gate:** May the box expose a public, passkey-and-TOTP-gated action endpoint (Funnel → act gateway) with the closed enum above, reversing the 10-21 "no public action surface" line for those four actions only?
- **Recommendation:** Yes to A, conditional on ultron SHIP on the build, Phase B's blockers landing before action 1 is enabled, and box sleep being fixed or stated. No to B.
- **Cheaper alternative the board must weigh:** Tailscale on the phone, at $0 and zero new surface. If Kenneth's devices can all run Tailscale, A buys only "act from a device without Tailscale."
- **Kill condition:** any unauthenticated request reaching an action handler, any action executed that the ledger can't attribute to a passkey + TOTP pair, or the node name appearing in a scan with a non-404 response on any path other than `/act`. Any one of these turns Funnel off the same day.
- **Kill check:** 2026-11-23 (four weeks after first enable). If the gateway hasn't been used from a non-tailnet device by then, turn it off: Tailscale on the phone was enough.

## Order of work (none started)

1. ultron: a design gate on this file (`os/forge/audits/2026-10-26-act-gateway-design.md`).
2. JARVIS convenes /board on the gate above. Kenneth ratifies.
3. stark builds the gateway in `os/forge/act-gateway/`. Actions 2–4 come first, and action 1 waits for Phase B.
4. ultron audits the build. Only after a SHIP does Kenneth run the Funnel line, in his own admin-console steps (HTTPS certs, `funnel` nodeAttr).

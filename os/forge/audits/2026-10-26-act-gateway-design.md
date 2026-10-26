---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-26
scope: Design gate on os/forge/proposals/2026-10-26-jarvis-link-act-plan.md (ANVIL). Option A, Tailscale Funnel on /act to a new loopback act gateway with a closed action enum; Option B, a Vercel relay; and the "act link already exists" tailnet path. Design only. Nothing is built, so no code was read for the gateway.
verdict: Design APPROVED TO /BOARD, with D1-D5 binding on the build. Ultron's seat position for the board: the $0 alternative (Tailscale on the phone) wins unless Kenneth names a device that cannot run Tailscale. B is rejected, as ANVIL recommends.
p0_count: 0
p1_count: 5
p2_count: 3
p3_count: 2
vision_topics: 2
top_finding: Funnel exposure is enabled per host:port, not per path. `tailscale funnel --https=443 --set-path=/act` makes the whole :443 serve listener public, so any tailnet-only handler mounted on :443, now or later, goes public with it. The design treats /act as the boundary. Tailscale doesn't.
---

# JARVIS act link: design gate, 2026-10-26

Read-only design review. Nothing was built, no `tailscale` command was run, and no serve config was read live. Sources: ANVIL's proposal; the Phase B blockers it cites (stark NEW-1/NEW-2, TOTP seed in `jarvis-voice/.env`); the 10-21 send-lane audit (`2026-10-21-send-cdp.md`); and the Tailscale remote-access memory (dated 2026-08-03, 84 days old, so treat it as unverified current state).

## Verdict

**The shape is right. A over B is correct, and ANVIL's reasons are the right ones.** B makes every approval blind, because drafts and recipients are DENY off-box. It also turns a vendor store into a command queue. The closed enum, "resume is not remote", hash-bound approvals, a handler-level auth check, and one shared ledger are the controls I'd have asked for.

**Approve to /board, with D1–D5 below written into the build spec as binding.** The build then gets its own audit before Kenneth runs the Funnel line (ANVIL's step 4).

**My seat position for the board.** Option A buys exactly one thing: acting from a device that can't run Tailscale. Kenneth's tailnet is two nodes, this box and iphone173. If that iPhone is the device, the act link already exists, with zero new internet surface, and A should not be built. Build A only if Kenneth names a concrete device or network where Tailscale can't run (a locked-down work or school machine, a borrowed phone). "Reversible with one command" is true of the Funnel, but it isn't true of a compromise. This puts a public inbound endpoint on the box that holds every Class A credential in the stack. That's why this is a /board call and not a /decide.

## Threat model

1. **Internet-wide scanners.** The node name is in CT logs from the moment HTTPS certs are issued. Expect probes within hours: path traversal, header spoofing, credential stuffing against whatever login exists.
2. **A targeted attacker going for the enrollment and approval paths.** The prize is a passkey enrolled on their own device, or a signature on a hash they chose, which turns into an outbound send in Kenneth's name.
3. **Hostile content inside JARVIS's own data.** Draft bodies and recipient fields are built from web pages and inbound email. The approval card renders them on the one page that holds the signing capability.

## Design findings

### P1: binding on the build (Funnel stays off until each is in code and tested)

#### [D1] Funnel is per host:port. /act is not the boundary.
- **Where:** proposal §"A, specified": `tailscale funnel --bg --https=443 --set-path=/act http://127.0.0.1:8772/act`.
- **What:** in Tailscale's serve model, internet exposure is a flag on the listener (`AllowFunnel` is keyed by `host:port`). The path mapping is routing *within* that listener. Turning Funnel on for :443 publishes **every** handler that `tailscale serve` mounts on :443, not only `/act`. Today :8080 (cockpit) and 8443 (`/api/teams`) are separate ports, so they're fine. The risk is the next `tailscale serve --https=443 --set-path=/x …` someone adds for tailnet-only use, which goes public silently. Tailscale behavior should be re-verified against current docs at build time. The control below holds either way.
- **Fix (XS):**
  - Port 443 carries **only** `/act`. Any other tailnet-only handler lives on a different port.
  - Before enabling, and on every daily chairman read, run `tailscale serve status --json` and assert:
    - the `:443` handler set is exactly `{"/act"}`;
    - `AllowFunnel` lists only `:443` (plus `:8443` if Teams is on).

    Anything else is a P0, and Funnel goes off the same day.
  - The gateway itself 404s everything outside its exact routes and refuses any `Host` other than the node name.

#### [D2] Passkey enrollment must be impossible through the Funnel
- **What:** the proposal specifies how Kenneth *authenticates* but not how his passkey gets *enrolled*. With WebAuthn, whoever controls the enrollment ceremony owns the account. If `/act/register` (or any first-run "no credential yet → enroll" branch) is reachable through the Funnel, the first scanner to land there enrolls its own authenticator.
- **Fix (XS):**
  - Enrollment is a separate route on a **tailnet-only or loopback** listener, never under `/act`.
  - It requires a TOTP step-up, and it's refused when a credential already exists unless an explicit local `--re-enroll` flag is passed.
  - The credential store is outside the repo and has the same guard protection as the st-autosend ledger.
  - If no credential exists, the public gateway returns 503, the same "env missing = 503" pattern as cockpit-vercel.

#### [D3] `venture.resume` is an un-kill, and the design's own rule forbids remote un-kills
- **Where:** proposal action 3, `venture.pause` / `venture.resume` (`bin/fleet-pause.ps1 -Resume`).
- **What:** the proposal says it itself: "A kill made from the internet is cheap and safe; an un-kill from the internet is the attack." Resuming ventures restarts WOW, Rev and the dispatch lanes, which include sending lanes. That's an un-kill.
- **Fix (XS):** remote gets `venture.pause` only. `venture.resume` stays local or tailnet-only. If Kenneth wants it remote anyway, it needs TOTP step-up **and** a 10-minute delay with a cancel, written into the decision.

#### [D4] The approval card renders untrusted bytes on the page that holds the signing capability
- **What:** action 1 shows "the exact bytes" of a draft (body, subject, recipient). Those bytes come from agent-written drafts, which are built from web content and inbound mail. Injected HTML or script in a draft runs in the gateway's origin and can sign a hash of its own choosing. The hash binding doesn't help when the attacker's script is the thing calling `decide()`.
- **Fix (S):**
  - Render as text only (`textContent`, never `innerHTML`). Show zero-width and bidi characters visibly; reuse the shared `clean()` from the 10-21 audit.
  - CSP `default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'`, with no inline script.
  - The hash covers `{action, approval_id, lane, recipient, exact subject+body bytes, expiry, nonce}`, and the nonce is single-use, claimed atomically.
  - The signature is computed server-side from the stored item, never from bytes the browser sends back.

#### [D5] `loop.run` must not include any loop with an external effect, and it needs step-up
- **Where:** proposal action 4, `loop.run(name)` on a fixed allowlist.
- **What:** some loops in this repo transmit (auctus_autosend, st-autosend `send-next`, rev-engine dispatch, the pipelines that end in a send). A stolen session that can start them gets a send from the internet with no per-item approval. That bypasses action 1's hash binding entirely. Every run also spends Class A tokens, so a session in a loop is a budget DoS.
- **Fix (XS):**
  - The allowlist is checked into the gateway, and each entry is tagged with what its effect is: internal only, no transport, nothing that sends, posts or spends money.
  - TOTP step-up on every `loop.run`.
  - At most N runs per loop per day.
  - A loop can't be added to the allowlist without a re-audit.

### P2

#### [D6] Never trust proxy-supplied identity on a Funnel request
- **What:** tailnet requests through `tailscale serve` can carry `Tailscale-User-*` identity headers, but Funnel requests come from the anonymous internet. If any gateway code path (or a shared helper copied from the Teams relay or the cockpit) reads `Tailscale-User-Login`, `X-Forwarded-For` or `X-Forwarded-User` as identity, that's the 08-17 portal middleware-bypass class again.
- **Fix (XS):** identity comes from the passkey session only. Add a test that sends spoofed `Tailscale-User-Login: kdjzck.l@gmail.com` and `X-Forwarded-*` headers with no session and gets 401 on every route. Rate-limit by session and by credential, not by `X-Forwarded-For`.

#### [D7] The Vercel "Act" button must be a plain link, and every action must be a POST with an Origin check
- **What:** the proposal says the button carries no state. Make that structural. A GET to the gateway never performs an action and never pre-fills an approval from query parameters. Otherwise a link in an email or a page Kenneth visits becomes a forged action while his session cookie is live.
- **Fix (XS):** use a `__Host-` session cookie with `Secure; HttpOnly; SameSite=Strict`, a short lifetime (15 minutes idle), and re-authentication with the passkey after that. Actions are POST only. Refuse any request where `Origin` isn't the node's own origin. Add a test that a GET carrying action parameters changes nothing.

#### [D8] The "act link already exists" path should be hardened before it's recommended as the answer
- **Where:** proposal §"Today, with no build". The memory note (2026-08-03, not re-verified) says `:8080` serves the full jarvis-ui cockpit, including shell intents and free-text dispatch. It also says `100.74.164.111:3001` is reachable directly over the tailnet, bypassing serve, and that 3038/3040 listen on `::`.
- **What:** if the tailnet path becomes Kenneth's daily act link, tailnet membership turns into the auth boundary for shell-adjacent reach. That's acceptable only if membership is tight. I didn't verify any of the following, and they're cheap:
  - Device approval is required for new nodes.
  - There are no shared-in nodes or other users.
  - Tailnet ACLs restrict `:8080`/`:3001` to Kenneth's own devices.
  - iphone173 has a passcode and biometrics.
  - The cockpit's shell intents ask for a TOTP step-up rather than trusting the network.
- **Fix (S):**
  1. Check the admin console: device approval on, no shares, and an ACL of `autogroup:member` → `pf5j1vpp:8080` only.
  2. Bind 3001/3038/3040 to loopback, so serve is the only tailnet door.
  3. Put a step-up on cockpit shell intents.

  The node key expiring on 2026-12-19 is a separate availability item. Disabling expiry for a server node is a normal trade, and it's Kenneth's console.

### P3

- **[D9] Lockout should fail closed onto the switch.** Ten failed passkey or TOTP attempts within an hour set `act.enabled: false`, and only a local action re-enables it. An attacker can lock Kenneth out, and that's the right direction for the failure to go. Logs must never hold TOTP codes, cookies or assertion blobs.
- **[D10] Make the kill condition checkable from off the box.** "The node name answers non-404 on any path but /act" can't be seen from the box itself. Add a daily off-box probe (the Vercel cron that already exists) of `/`, `/act/..%2f`, `/api/`, `/act/register` and a spoofed-header request, expecting 404 or 401. Its result goes to the morning brief.

## Not checked

- The live `tailscale serve status`: which handlers sit on which ports today, and whether any :443 handler already exists.
- Tailnet ACLs, device approval, sharing settings (the admin console is Kenneth's).
- The jarvis-ui cockpit's own auth on `:8080`/`:3001`. Not read in this pass, and the memory describing the ports is 84 days old.
- Phase B's blockers (NEW-1 verify-only key, NEW-2 MAC'd enable, the TOTP seed moving to DPAPI). I took them as stated in the proposal. Action 1 stays blocked on them, as ANVIL says.
- Box sleep and Modern Standby. That's availability, not security, and it's ANVIL's open item 1.

## For Vision (knowledge-gap topics)

- Reverse-proxy and tunnel exposure scope: why "publish this path" in Tailscale Funnel, Cloudflare Tunnel, ngrok and similar is often "publish this listener", and how to verify what a tunnel actually exposes from the outside rather than reading its config.  [ultron jarvis 2026-10-26 P1]
- WebAuthn and passkeys end to end: the enrollment ceremony is the real authentication boundary. Covers first-registrant takeover, attestation versus none, re-enrollment, and recovery without a backdoor.  [ultron jarvis 2026-10-26 P1]

## Next pass

1. If /board approves A and Kenneth names the non-tailnet device, stark builds against D1–D7. I audit the build with live probes on loopback: spoofed headers, a GET with action parameters, enrollment reachability, XSS payloads in a draft, and a `loop.run` of a transport loop. Kenneth's Funnel line comes only after a SHIP.
2. Regardless of the board's call, do D8's three console checks this week. The tailnet path is the act link today.

## Ledger lines (Kenneth pastes into `areas/learning/security-ledger.md`)

```
- 2026-10-26 | jarvis (act-gateway design) | Funnel is per host:port; /act path is not the boundary (D1) | open | design requirement: :443 carries only /act, asserted daily.
- 2026-10-26 | jarvis (act-gateway design) | passkey enrollment reachable via Funnel; remote venture.resume; untrusted bytes on signing page; loop.run reaching transports (D2-D5) | open | binding on build.
- 2026-10-26 | jarvis (tailnet cockpit) | full cockpit incl. shell intents gated only by tailnet membership; 3001/3038/3040 reachable beside serve (D8) | open | ACL + loopback bind + step-up.
```

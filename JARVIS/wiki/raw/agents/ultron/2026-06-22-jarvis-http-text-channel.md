---
agent: ultron
mode: audit
surface: jarvis
date: 2026-06-22
scope: jarvis-voice HTTP text channel (127.0.0.1:8765) + jarvis-ui cockpit front door (/api/handle + CommandBox) — the two-way "talk to JARVIS" path over Tailscale
p0_count: 1
p1_count: 3
p2_count: 4
p3_count: 2
vision_topics: 3
top_finding: Bearer token is UNSET in both .env files — flipping http.enabled:true today ships a shell/vault-capable orchestrator behind loopback-bind ALONE, with the documented "defense-in-depth" gate inert.
---

# JARVIS HTTP text channel: security audit — 2026-06-22

## Scope

In scope, read in full:
- `jarvis-voice/jarvis_voice/http_channel.py` (the new channel)
- `jarvis-voice/jarvis_voice/config.py` (HttpSettings + `_parse_http`)
- `jarvis-voice/jarvis_voice/main.py` (channel build/start/stop + orchestrator construction)
- `jarvis-voice/config.yaml`, `.env.example` (the `http:` block + token slot)
- `jarvis-ui/apps/web/app/api/handle/route.ts` (server-side proxy)
- `jarvis-ui/apps/web/components/CommandBox.tsx` (client command bar)
- `docs/phone-tailscale-cockpit-setup.md` (runbook + stated rules)
- Context: `orchestrator.py` `handle()`/`_shell`/`_llm_path`, `shell_exec.py` (the gate)

Verified live state (not just code): `.env` hygiene via `git ls-files` + `git check-ignore`; token-in-history via `git log -S`; whether `JARVIS_HTTP_TOKEN` is actually set in `jarvis-voice/.env` and `jarvis-ui/apps/web/.env.local`; `NEXT_PUBLIC_*` bundle leak.

Not verified (no live access): Tailscale ACL state, whether Funnel is off, the actual tailnet device list, runtime daemon state. Treated as "operator-asserted" per the runbook.

## Threat model

Realistic adversaries for a solo founder's box exposing a privileged surface on a tailnet:

1. **The tailnet-expansion mistake (most likely).** Kenneth shares the box node, adds a flatmate/teammate device, or a node-sharing invite is accepted. The runbook itself says "don't share the box node with anyone you wouldn't hand a shell" — because that's literally what it is. Any device on the tailnet can drive `/api/handle` with no further credential. The auth boundary is a network ACL Kenneth manages by hand.
2. **The malicious web page (drive-by).** Kenneth's phone, while on the tailnet, visits a hostile site. That page tries to POST to `https://<box-magicdns>/api/handle` (or to the cockpit origin) to silently dispatch agents / write the vault / probe shell. Same-origin and CORS rules decide whether this lands.
3. **The co-resident local process.** Any process running as Kenneth on the box (a dependency postinstall, a compromised npm/pip package — already a tracked supply-chain risk in this ledger) can reach `127.0.0.1:8765` directly and, with no token set, drive the full orchestrator. Loopback is not a trust boundary against local code.
4. **Funnel fat-finger.** One `tailscale funnel` instead of `serve` and the cockpit (no login) is on the public internet. Nothing in the code or the box enforces "serve only."

Not in the threat model at this stage: nation-state, targeted RCE chains. This is opportunistic + own-mistake territory.

## Findings

### P0 — fix before next deploy

#### [P0-1] Bearer token is UNSET — enabling the channel today ships with loopback bind as the ONLY control
- **Where:** `jarvis-voice/.env` and `jarvis-ui/apps/web/.env.local` (both have `JARVIS_HTTP_TOKEN` empty/absent — verified), `http_channel.py:144` (`if not channel.token: return True`), `config.yaml:321-325`.
- **What:** The channel's own docstring and the config comments call the token "defense-in-depth on top of the loopback bind." But `_authorized()` fail-opens when the token is empty, the config default for `token_env` resolves to an unset var, and **neither `.env` actually contains a value**. So the moment `http.enabled` is flipped to `true` (the documented one-line go-live), the surface runs with **no token at all**. The only thing standing between any local process / any tailnet device (via the cockpit, which has no login) and `orchestrator.handle()` is the loopback bind — and the loopback bind does nothing against local processes or against the cockpit proxy, which is the actual intended caller. The "two gates" model collapses to one gate that doesn't cover the real threats.
- **Why it matters:** This is a shell- and vault-capable orchestrator. The advertised second gate is inert exactly when it's needed. An attacker on the tailnet (threat 1) or a local process (threat 3) reaches the full brain with zero credential. The fail-open is reasonable *as a localhost dev convenience* but it is wrong for a network-reachable privileged surface, and the live config makes that the default-on state.
- **Fix:**
  1. Generate a token and put the SAME value in both env files (never commit):
     ```powershell
     $tok = -join ((48..57)+(65..90)+(97..122) | Get-Random -Count 48 | % {[char]$_})
     Add-Content jarvis-voice\.env "JARVIS_HTTP_TOKEN=$tok"
     Add-Content jarvis-ui\apps\web\.env.local "JARVIS_HTTP_TOKEN=$tok"
     ```
  2. Make the channel **fail closed when reachable beyond pure localhost dev**. Don't rely on the operator remembering the token. In `http_channel.py start()`, refuse to start with an empty token unless an explicit `allow_no_token` flag is set:
     ```python
     if not self.token and not self.allow_insecure_no_token:
         log.error("HTTP channel NOT starting: no token set and this surface "
                   "drives shell+vault. Set JARVIS_HTTP_TOKEN or pass allow_insecure_no_token.")
         return
     ```
     Thread `allow_insecure_no_token=False` through `build_from_config` and default it off. This converts "forgot the token" from silent-wide-open to won't-start.
- **Effort:** S

### P1 — fix this week

#### [P1-1] No CSRF/Origin defense on `/api/handle` — a hostile page the phone visits can drive the orchestrator
- **Where:** `jarvis-ui/apps/web/app/api/handle/route.ts:27` (`POST` handler), `CommandBox.tsx:59`.
- **What:** The route accepts any `POST` with `content-type: application/json` and a `{text}` body. There is no `Origin`/`Referer` check, no CSRF token, no custom-header requirement enforced server-side. The cockpit has no login, so there's no session cookie — which removes classic cookie-CSRF, but does **not** remove the threat: any page open in the phone's browser while it's on the tailnet can `fetch('https://<box-magicdns>/api/handle', {method:'POST', body: JSON.stringify({text:'...'})})`. A simple-request JSON POST may be blocked by CORS preflight for cross-origin reads, but the *side effect still fires server-side* even if the attacker can't read the response — and that side effect is "dispatch an agent / write the vault." For threat 2 this is the whole game: the attacker doesn't need to read the reply, only to make JARVIS act.
- **Why it matters:** Converts "must be a malicious device on the tailnet" down to "phone briefly visits a bad link while Tailscale is on." That's a much lower bar.
- **Fix:** Enforce an allowlisted `Origin` server-side and require a non-simple header so cross-origin requests hit preflight and get rejected:
  ```ts
  const origin = req.headers.get("origin");
  const allowed = process.env.JARVIS_COCKPIT_ORIGIN; // e.g. https://desktop-xxxx.tailnet.ts.net
  if (origin && origin !== allowed) {
    return NextResponse.json({ ok: false, error: "bad origin" }, { status: 403 });
  }
  if (req.headers.get("x-jarvis-cockpit") !== "1") {
    return NextResponse.json({ ok: false, error: "missing client header" }, { status: 403 });
  }
  ```
  and add `"x-jarvis-cockpit": "1"` to the `fetch` in `CommandBox.tsx`. The custom header forces a CORS preflight on any cross-origin caller, which (with no permissive CORS headers returned) the browser blocks before the POST ever reaches the handler.
- **Effort:** S

#### [P1-2] `tailnet = auth boundary` is unenforced — cockpit has no auth, Funnel-off is honor-system
- **Where:** `docs/phone-tailscale-cockpit-setup.md:13-21`, cockpit app (no auth middleware anywhere).
- **What:** The entire authn story rests on (a) the operator never running `tailscale funnel`, and (b) the operator never sharing the node and never adding an untrusted device. Both are manual, both are one-click to get wrong, and the blast radius of either mistake is full orchestrator access (shell-capable). There is no cockpit-level auth as a backstop and no machine check that Funnel is off.
- **Why it matters:** Defense-in-depth fails: a single tailnet misconfiguration is a total compromise, with nothing behind it. For a view-only dashboard this is acceptable; for a shell/vault command surface it is not.
- **Fix (pick at least one, ideally both):**
  1. **Tailscale ACL tag** restricting `:3001`/serve to a specific tagged device group (Kenneth's phone + box only), set in the admin console — so adding a device doesn't auto-grant the cockpit.
  2. **A cockpit-level gate on the command path specifically.** The dashboard can stay open-view; gate only `/api/handle` behind a shared passphrase cookie (a tiny middleware checking an httpOnly cookie set by a one-time `/unlock` page). This means even a tailnet device or a funnel slip can *watch* but cannot *command* without the passphrase. Given the surface drives shell, the command path deserves its own auth independent of the network boundary.
- **Effort:** M (ACL: S; cockpit command-gate: M)

#### [P1-3] Shell-no-confirm safety is accidental, not designed — one wiring change opens unconfirmed allowlisted shell to the phone
- **Where:** `main.py:555-575` and `:376-396` (Orchestrator built **without** `on_confirm`), `orchestrator.py:234,750-764` (`_shell`), `shell_exec.py:118-126` (confirm gate), `config.yaml:256-259` (`shell.enabled: true`, `confirm_before_run: true`).
- **What:** Today a typed command from the phone CANNOT execute shell — but for a fragile reason, not a deliberate channel gate. Trace: `confirm_before_run: true` + `on_confirm is None` (never wired anywhere — confirmed by grep) → `_shell` passes `confirm_fn=None` → `shell_exec.execute` hits `if confirm_fn is None: return denied:no_confirm`. So it fails closed by accident. The danger: the moment anyone (a) wires `on_confirm` for the voice path (the natural next feature — voice confirmation *is* the design intent of that callback), or (b) sets `confirm_before_run: false`, the **text channel inherits unconfirmed allowlisted shell with no separate gate**. The text channel has no spoken-confirmation equivalent and no text-confirmation path; it would just run the command. The `confirm_destructive`/confirm machinery was built around a human voice in the loop; routing through `channel="text"` has no analog and nothing in `_shell` distinguishes the channel.
- **Why it matters:** A latent footgun on a privileged surface. The allowlist is currently benign (`git status`, `dir`, `ipconfig`, launching apps), and the hard deny-list blocks `rm`/`del`/`format`/`taskkill` etc. — but `start chrome*` / `code *` / `start cmd` are arbitrary-process launchers, and the allowlist will grow. The text channel must NOT execute shell without an explicit, channel-appropriate confirmation, regardless of the voice confirm wiring.
- **Fix:** Make the text channel's shell behavior explicit and independent of the voice confirm path. In `orchestrator._shell`, hard-refuse shell on non-voice channels unless a deliberate flag is set:
  ```python
  def _shell(self, cmd: str) -> OrchestratorResult:
      if not self.shell_cfg.enabled:
          return OrchestratorResult("noop", "Shell is disabled, sir.", {})
      if self._current_channel != "voice":
          log.warning("Refusing shell on channel=%s: %r", self._current_channel, cmd)
          return OrchestratorResult("noop",
              "Shell commands are voice-only — I won't run that from the cockpit.", {})
      ...
  ```
  This pins the current (accidental) safety into an intentional invariant, so wiring voice confirmation later can't silently open the text path.
- **Effort:** XS

### P2 — fix this month

#### [P2-1] No rate limiting / no per-request auth throttle on a shell-capable endpoint
- **Where:** `http_channel.py` (`ThreadingHTTPServer`, no limiter), `route.ts` (no limiter).
- **What:** `ThreadingHTTPServer` spawns a thread per request with no cap. There's no rate limit on `/handle` (daemon) or `/api/handle` (cockpit). An attacker who reaches either (post-P0/P1 failure) can brute-force the bearer token, or DoS the box by flooding orchestrator calls — each of which can spin an LLM classifier call and an agent dispatch. The 120s proxy timeout means a handful of slow requests can pin threads.
- **Why it matters:** Token brute-force becomes feasible if the token is ever weak; and the orchestrator is expensive per call (LLM + possible dispatch), so even a low request rate is a cheap DoS / cost-amplification.
- **Fix:** Add a simple token-bucket on `/api/handle` (e.g. 10 req / 10s per process, in-memory) and a max-inflight cap on the daemon channel. Also add a small constant delay + a hard cap on auth failures before temp-blocking, to blunt token brute-force.
- **Effort:** S

#### [P2-2] No `Content-Type` enforcement on the daemon channel; lenient JSON decode
- **Where:** `http_channel.py:159-183`.
- **What:** `do_POST` doesn't check `Content-Type`; it reads the body and `json.loads(..., "replace")`. Combined with no Origin check at the daemon layer, this slightly widens what a same-box process can send (e.g. as a `text/plain` simple request). Minor on its own (daemon is loopback), but it removes a cheap filter.
- **Why it matters:** Compounds P0/P1 — fewer filters between an attacker and `handle()`.
- **Fix:** Require `Content-Type: application/json` on `/handle`; 415 otherwise. One line before the body read.
- **Effort:** XS

#### [P2-3] Request text is logged at INFO — vault-grade content lands in `runtime/jarvis.log`
- **Where:** `http_channel.py:185` (`log.info("http <- %r", text[:120])`), `orchestrator.py:275` (`log.info("orchestrator <- %r ...")`).
- **What:** The user's typed utterance can contain sensitive vault content (a parked decision, a private note, client info via Auctus context). It's written to `runtime/jarvis.log` (rotating, plaintext, on disk). The token itself is NOT logged (good — `_authorized` never logs the header value, and the "token=set/none" log is boolean). But the message bodies are.
- **Why it matters:** Lower severity because the log is local and `runtime/` is gitignored (per the ledger/memory). But it's PII/secret-at-rest with no need — a leaked or synced log dir would expose it.
- **Fix:** Drop the message body from INFO logs, or gate it behind a `debug` flag. Log length + action, not content: `log.info("http <- (%d chars)", len(text))`. Confirm `runtime/jarvis.log` is gitignored AND not in any Syncthing/Drive sync path.
- **Effort:** XS

#### [P2-4] Error message leaks daemon URL + run-state to the client
- **Where:** `route.ts:66` (`JARVIS daemon unreachable at ${CHANNEL_URL} — is jarvis-voice running with http.enabled: true?`).
- **What:** The proxy returns the internal `CHANNEL_URL` (`http://127.0.0.1:8765`) and operational hints (whether the daemon is up, what flag to set) to the browser. Low impact (the URL is loopback and not secret), but it's internal topology disclosure to any client that reaches the route.
- **Why it matters:** Minor recon aid; bad habit on a privileged surface.
- **Fix:** Return a generic `"JARVIS is unavailable right now."` to the client; keep the detailed reason in server logs only.
- **Effort:** XS

### P3 — backlog

#### [P3-1] `force-dynamic` route has no method allowlist beyond POST handler absence
- **Where:** `route.ts`.
- **What:** Only `POST` is exported, so other methods 405 by Next default — fine. Noting for completeness: no `GET`/`HEAD` info leak. No action needed unless other methods are added.
- **Effort:** —

#### [P3-2] CommandBox renders replies as text (no XSS) — keep it that way
- **Where:** `CommandBox.tsx:96` (`{turn.text}` in a `whitespace-pre-wrap` span).
- **What:** Replies (including orchestrator/LLM/agent output, which is attacker-influenceable via the prompt) are rendered as React text nodes, NOT `dangerouslySetInnerHTML`. So no XSS today even though the content is untrusted. This is correct — the finding is "don't regress." If anyone later renders the reply as markdown/HTML (e.g. to show links or formatting), it must go through a sanitizer (DOMPurify) because orchestrator output can echo injected content.
- **Effort:** —

## Not checked

- **SSRF via the proxied URL/env (your Q3):** No SSRF. `CHANNEL_URL` is a server-env constant (`route.ts:16`), not derived from the request — the client can't redirect the proxy target. The only request-controlled field is `{text}`, which goes into the JSON body, not the URL. Clean.
- **`hmac.compare_digest` (your Q4):** Confirmed correct and constant-time (`http_channel.py:150-151`). The empty-token fail-open is the real issue (P0-1), not the compare. The `header.startswith("Bearer ")` check before the compare is fine — it leaks only the presence of the prefix, not token bytes.
- **Body-size cap (your Q4):** 16KB cap is adequate for typed utterances and prevents memory balloon. Note it reads `Content-Length` and trusts it for the cap but then `rfile.read(length)` — a lying smaller `Content-Length` just truncates; a lying larger one is capped at 413. Fine.
- **Tailscale ACL / Funnel-off live state:** Could not verify (no tailnet access). Treated as operator-asserted; hardening recommended in P1-2.
- **Live daemon run-state and whether the channel is currently enabled:** `http.enabled: false` in the committed config (good — it's off). This audit assumes the go-live flip.
- **`runtime/jarvis.log` sync exposure:** Confirmed gitignored per memory; did not verify against Syncthing/Drive sync rules (P2-3 fix item).

## For Vision (knowledge-gap topics)

The recurring root cause across P0-1 / P1-3 is a mental-model gap, not a slip: **"defense-in-depth" controls that fail OPEN, and safety that's an accident of unwired code rather than an explicit invariant.** That pattern will recur (the SMS/email channels share the same `channel=` plumbing; future surfaces will too). Worth Vision building the model.

- Fail-open vs fail-closed authentication on privileged local services — why a localhost bind is not an auth boundary against co-resident processes or a server-side proxy, and how to make optional auth fail closed when a surface is network-reachable  [ultron jarvis 2026-06-22 P0]
- Channel-aware authorization in multi-entrypoint systems — when one handler (orchestrator) serves voice/text/SMS/email, how to make per-capability gates (shell, destructive ops) depend on the channel's trust level rather than a single global confirm flag that one entrypoint wires and others inherit  [ultron jarvis 2026-06-22 P1]
- CSRF/SSRF on credential-less same-origin proxy routes — why a no-login proxy that holds a secret server-side is still drivable by a hostile page (side-effect-only attacks), and the Origin-check + forced-preflight custom-header pattern that closes it  [ultron jarvis 2026-06-22 P1]

## Next pass

1. **Re-audit after the P0/P1 fixes** specifically to confirm the channel won't start tokenless and that `_shell` refuses non-voice channels — these are one-liners but they're load-bearing.
2. **Audit the SMS and email channels (`sms_channel.py`, `email_channel.py`) for the same `channel="text"` shell-inheritance question (P1-3)** — they route through the identical `orchestrator.handle(channel=...)` plumbing, so the same latent footgun likely applies. Worth a fast pass before either of those goes live.
3. Live Tailscale ACL review would unlock verifying P1-2 instead of recommending it blind — if Kenneth grants tailnet/admin-console read, I can confirm Funnel-off and device scope.

---

**Go / No-Go for enabling from the phone:**

**NO-GO as currently configured.** Do not flip `http.enabled: true` until P0-1 is fixed — today that ships a shell/vault-capable orchestrator with the token gate inert (both `.env` files have it empty) and loopback-bind as the sole control, which does nothing against the cockpit proxy or local processes. **Conditional GO** after: (1) P0-1 — set the token in both `.env`s AND make the channel fail-closed when tokenless; (2) P1-3 — pin shell to voice-only (one-liner); (3) at minimum P1-1's Origin/preflight check on `/api/handle`. P1-2 (cockpit command-gate or ACL tag) should follow within the week — until then the tailnet really is your only auth and you must treat node-sharing as handing out a shell, exactly as the runbook says.

---
agent: ultron
mode: audit
surface: jarvis
date: 2026-07-01
scope: Stark's uncommitted CSRF hardening on jarvis-ui cockpit — cockpitGuard.ts / cockpitFetch.ts + 13 guarded POST route handlers + 6 client callers. Working-tree gate before ship.
p0_count: 0
p1_count: 0
p2_count: 2
p3_count: 2
vision_topics: 1
top_finding: CSRF hardening is correct, complete, and fail-closed across all 12 browser routes — PASS. But the new Origin-absent-reject breaks /api/dispatch's sole caller (non-browser ElevenLabs, sends no Origin); "just add the header" is an insufficient remediation.
---

# JARVIS cockpit: CSRF hardening audit — 2026-07-01

## Scope

Reviewed Stark's uncommitted working-tree change: the forced-preflight CSRF guard for credential-less state-changing cockpit routes.

In scope, all read live:
- `lib/cockpitGuard.ts` (server guard `requireCockpitRequest`)
- `lib/cockpitFetch.ts` (client wrapper + header constants)
- All 40 `route.ts` handlers under `apps/web/app/api/**` (enumerated every exported HTTP verb)
- 6 client components that were rewired to `cockpitFetch`
- `next.config.ts`, middleware presence, README dispatch topology
- Vision brief `2026-07-01-csrf-credentialless-proxy-forced-preflight.md` (the pattern spec) and the blessed reference `api/handle/route.ts` `[Ultron P1-1]`

Not exercised at runtime (static review only): no live preflight test against a running `next start`, no test that ElevenLabs actually 403s. Called out under Not checked.

## Threat model

The cockpit is a LAN/Tailscale honor-system surface (ledger 2026-06-22 P1). Realistic adversary, in order:

1. **Hostile web page in Kenneth's tailnet-connected browser** — the primary threat. It can `fetch()` a same-origin cockpit route and make the *server* perform a side effect (dispatch an agent, rewrite `deals.json`, burn the NVIDIA key). It never needs to read the response — the write is the payoff. No cookie is involved, so SameSite protects nothing; the load-bearing control is the forced CORS preflight from a non-safelisted header.
2. **Any device that lands on the tailnet** — a lower-layer threat the CSRF guard does *not* address (that's the separate tailnet-ACL/passphrase open P1). Out of scope for this change.
3. **An internet caller, IF the cockpit is Funnel/tunnel-exposed so ElevenLabs' cloud can reach `/api/dispatch`** — see [P2-2]. This one is surfaced, not resolved, by this change.

## Findings

### P0 — none
### P1 — none

The core hardening is sound and I could not find a bypass. Specifically verified:

- **Header check is truly first and unconditional** in every guarded route — `requireCockpitRequest(req)` is the first statement in the `POST` body, before `req.json()` and before any side effect, in all 13 routes (`agent-reply`, `dispatch`, `reels/[id]`, `lambo/{move,priority,deal,ingest-bmw,script}`, `outbound/run`, `playground/{track,grade,new-track}`, `markets/ask`). `handle` keeps its own equivalent inline guard.
- **Fail-closed Origin logic is correct.** `Origin: null` (string) is rejected in both branches — env-set branch fails strict-equality; env-unset branch throws in `new URL("null")` → `originHost` returns `null` → `null !== host` → reject. Origin-absent is rejected outright. No fail-open path exists, unlike `/api/handle`.
- **Host-spoofing can't bypass layer 2.** In the env-unset fallback, a cross-origin attacker's browser sets `Origin` to the attacker page (unforgeable by script) and `Host` to the target — they mismatch → reject. And layer 1 (preflight) already blocks the cross-origin request before layer 2 is even reached. The two layers are genuinely independent, as the brief required.
- **Coverage is complete.** Enumerated every exported verb across all 40 route files: exactly 14 `POST` handlers exist, 0 `PUT`/`DELETE`/`PATCH`. All 14 are guarded (13 via `requireCockpitRequest` + `handle` inline). Every other route is `GET` — including all four `vault/*` (`today`, `search`, `compass`, `area/[...slug]`) — correctly unguarded (reads, no side effect). No state-changing route missed.
- **No broken in-repo caller.** All 6 client components send the header via `cockpitFetch`; `CommandBox.tsx`→`/api/handle` sends it inline. Every remaining plain `fetch("/api/...")` targets a GET read route (`/api/outbound`, `/api/playground`, `/api/reels`, `/api/lambo/deals`) — none is a guarded POST. No feature is silently 403'd by an unconverted caller (except the intended external-config gap, [P2-1]).
- **No permissive CORS to defeat the preflight.** `next.config.ts` has no `headers()` block; there is no `middleware.ts`. Nothing emits `Access-Control-Allow-Origin`/`-Headers`, so the server never approves the preflight the custom header forces. The defense holds.
- **No client/server bundle boundary issue.** `cockpitFetch.ts` imports nothing from `next/server` and is safe in client bundles; `cockpitGuard.ts` imports the two constants *from* `cockpitFetch` (client→server-safe direction) plus `NextResponse`, and is only imported by route handlers (server). The single-source-of-truth for the header name/value is clean.

**Scope call on `markets/ask` + `lambo/script` (paid-LLM, no state write): correct, not over-reach.** Their borrowed ambient authority is the server-held NVIDIA key — a hostile page can burn credits / DoS the key. That is a side effect (spend), which is exactly what CSRF forges here. Guarding them is right. No state-changing route is under-guarded.

### P2 — fix this week

#### [P2-1] `/api/dispatch` remediation as stated is insufficient — the new Origin-absent-reject blocks its sole (non-browser) caller
- **Where:** `lib/cockpitGuard.ts:53-57` interacting with `app/api/dispatch/route.ts`; caller is the external ElevenLabs `dispatch_agent` tool (README topology: `dispatch_agent → /api/dispatch → POST :8300/emit`).
- **What:** The brief and the task frame the dispatch gap as "guarded now, just needs the external ElevenLabs config to add `x-jarvis-cockpit: 1`." That is not enough. `requireCockpitRequest` now does `const origin = req.headers.get("origin"); if (!origin) return forbidden();`. `Origin` is a **browser-emitted** header — a server-to-server HTTP client (ElevenLabs' cloud invoking the tool) sends no `Origin` by default. So even after the header is added, dispatch **still 403s** on the Origin-absent branch. The stricter-than-`/api/handle` hardening (which was the point) is correct for the 11 browser routes but is *browser-caller-shaped*, and dispatch's only caller is not a browser.
- **Why it matters:** Not a security hole — it fails closed (safe). But (a) voice-driven dispatch stays broken with a non-obvious cause, and (b) the remediation everyone will try (add the header) won't work, costing a debugging cycle. The security posture is right; the *stated fix* is wrong.
- **Fix:** Two options. (i) If dispatch must stay a server-to-server endpoint: in the ElevenLabs tool config, set **both** `x-jarvis-cockpit: 1` **and** an explicit `Origin` header matching `JARVIS_COCKPIT_ORIGIN`, and set `JARVIS_COCKPIT_ORIGIN` server-side so layer 2 is strict-equality (don't rely on the Host fallback for a configured caller). (ii) Cleaner: recognize dispatch is not a browser route and give it **bearer-token auth** (shared secret, like `/api/handle`'s downstream daemon token) instead of the browser-CSRF marker — a non-browser caller isn't subject to CSRF, so preflight/Origin is the wrong control for it. Prefer (ii) if [P2-2] confirms internet exposure.
- **Effort:** S (config) or M (token auth).
- **Note:** Same shape latent in `lambo/ingest-bmw` — its own comment invites "a scheduled/server-side task" caller, which would also silently 403 on Origin-absent. No caller today, so no break, but bank the same fix when one is added.

#### [P2-2] If the cockpit is Funnel/tunnel-exposed for ElevenLabs to reach dispatch, the `"1"` marker is weak auth for an internet-reachable side-effecting endpoint
- **Where:** `app/api/dispatch/route.ts` exposure model (not in-repo — a deployment fact to confirm).
- **What:** For ElevenLabs' cloud to POST `/api/dispatch`, the cockpit must be reachable *beyond* the tailnet (Tailscale Funnel = public HTTPS, or a public tunnel). The CSRF guard's threat model assumes the attacker is a *browser on the tailnet* and the defense is a forced preflight. But a **server-side internet caller** is not subject to preflight at all and can set any header — so for that caller the entire gate is a **known constant** (`x-jarvis-cockpit: 1`) plus an `Origin` it can spoof. That is not authentication; it's a public marker. If dispatch is internet-reachable, anyone who reads the README (public repo? or infers the pattern) can drive agent dispatch.
- **Why it matters:** Agent dispatch is a real side effect (fires bus events, can chain downstream agents). An unauthenticated-in-practice internet endpoint driving it is a bigger exposure than the tailnet-browser CSRF this change fixes.
- **Fix:** Confirm the network path ElevenLabs uses. If it is Funnel/tunnel-public: give `/api/dispatch` a real bearer secret ([P2-1] option ii), validate it constant-time, and keep the endpoint off the public surface if at all possible (prefer a loopback-only relay). If ElevenLabs reaches it only over the tailnet (private), this drops to a non-issue — but verify, don't assume.
- **Effort:** M.

### P3 — backlog

#### [P3-1] Set `JARVIS_COCKPIT_ORIGIN` in the deployment so layer 2 uses strict-equality, not the Host-derived fallback
- **Where:** `lib/cockpitGuard.ts:59-69`.
- **What:** When the env var is unset, layer 2 compares `originHost(origin)` to the request `Host` header. `Host` is request-controlled and, behind any TLS-terminating proxy / Funnel / `X-Forwarded-Host` topology, may not equal the browser's `Origin` authority — risking false-*reject* of legit calls. It's safe against the CSRF threat (layer 1 holds; Origin is unforgeable), but it leans on an attacker-influenceable header and is the weaker branch.
- **Fix:** Set `JARVIS_COCKPIT_ORIGIN=https://<cockpit-host>[:port]` in the cockpit's server env so the strong strict-equality branch is used. Document it as a required deploy var. Costs nothing, removes the fragile fallback.
- **Effort:** XS.

#### [P3-2] Host-fallback ignores scheme
- **Where:** `lib/cockpitGuard.ts:78-84` (`originHost` returns `host` only).
- **What:** The env-unset fallback compares host:port but not scheme, so an `http://` and `https://` origin to the same authority both pass. Not a CSRF vector on this surface (layer 1 holds; same-host downgrade isn't the attack), and moot once [P3-1] is applied (strict-equality checks the full origin incl. scheme). Noting for completeness.
- **Fix:** Subsumed by [P3-1]. If the fallback is kept, compare the full origin string against `${scheme}//${host}` derived from `x-forwarded-proto`/`host`.
- **Effort:** XS.

## Not checked

- No runtime test: did not stand up `next start` to observe an actual preflight 403 or confirm ElevenLabs 403s. The Origin-absent break in [P2-1] is reasoned from spec behavior (server clients emit no `Origin`), not observed on the wire — high confidence, but flagged.
- The actual network exposure of the endpoint ElevenLabs hits (tailnet-private vs Funnel-public) — [P2-2] depends on it and I could not determine it from the repo; the ElevenLabs tool config lives outside this repo.
- Did not re-audit `/api/handle`'s own fail-open Origin branch — it's pre-existing, blessed `[P1-1]`, and out of this change's scope. The Vision brief already recommends hardening it to match; I concur but it's not part of this gate.
- Non-CSRF properties of the guarded routes (input validation, path traversal in `reels/[id]/video`, the reel symlink containment P2 from 2026-06-27) — unchanged by this diff, not re-reviewed.

## For Vision (knowledge-gap topics)

- When to apply browser-CSRF controls (forced-preflight custom header + Origin allowlist) vs bearer-token auth: why CSRF is strictly a *browser-ambient-authority* attack, so a server-to-server endpoint needs a secret token rather than an Origin/preflight gate — and why a fail-closed `reject-if-no-Origin` guard silently breaks non-browser callers.  [ultron jarvis 2026-07-01 P2]

## Next pass

- After [P2-1]/[P2-2] are resolved, re-audit `/api/dispatch` specifically once its auth model is decided (token vs configured-Origin) and its exposure confirmed.
- Fold the `/api/handle` fail-open-Origin hardening (Vision-recommended) into the same pass so the whole cockpit uses one consistent, fail-closed guard.
- Consider migrating `handle`'s inline guard to call `requireCockpitRequest` too, so there is exactly one CSRF code path to reason about (handle's fail-open Origin branch is the only divergence).

---

## GATE VERDICT: PASS — ship it

The CSRF hardening is correct, complete, and fail-closed across all 12 browser-facing state-changing routes. Coverage is exhaustive (every POST guarded, every GET correctly left open, `vault/*` confirmed GET-only), the guard is unconditional-and-first, no permissive CORS defeats the preflight, no in-repo caller is broken, and there's no bundle-boundary issue. It strictly improves security over the pre-change state. No P0/P1.

Ship it, and track two must-do follow-ups that this change surfaces around `/api/dispatch` (they do **not** block the other 12 routes):

1. **[P2-1]** Voice dispatch will 403 even after the ElevenLabs config adds the header — a non-browser caller sends no `Origin` and the new fail-closed branch rejects it. Fix the remediation: send an explicit `Origin` too (+ set `JARVIS_COCKPIT_ORIGIN`), or give dispatch bearer-token auth instead.
2. **[P2-2]** Confirm whether the dispatch endpoint is internet-reachable for ElevenLabs. If it is, the `"1"` marker is not authentication for that path — move dispatch to a real shared secret.

Config nit worth doing now: set `JARVIS_COCKPIT_ORIGIN` [P3-1] so the strong Origin branch is used in production rather than the Host-derived fallback.

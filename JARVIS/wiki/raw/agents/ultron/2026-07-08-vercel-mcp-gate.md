---
agent: ultron
mode: audit
surface: jarvis
date: 2026-07-08
scope: Supply-chain / authorization gate on the new `vercel` MCP server in .mcp.json (official remote HTTP endpoint https://mcp.vercel.com), pre-OAuth. Not a codebase audit.
verdict: GO-WITH-CONDITIONS
p0_count: 0
p1_count: 2
p2_count: 2
p3_count: 1
vision_topics: 1
top_finding: Vercel MCP grants full Vercel-account access (incl. project env vars = every prod secret) with NO restricted-token analog — must not be live in any untrusted-data-ingesting or headless/scheduled session (lethal-trifecta closure).
---

# Vercel MCP: supply-chain / authorization gate — 2026-07-08

## VERDICT: GO-WITH-CONDITIONS

The transport is sound — this is Vercel's genuine first-party remote MCP, inert until you complete OAuth. The problem is the authorization model, not the vendor. It grants your **whole Vercel account**, has **no restricted-key knob** like our other write-capable MCPs, and our fleet ingests untrusted web/scraped data in adjacent sessions. Do not run `/mcp` → OAuth until conditions C1–C4 are met. C1 and C2 are hard gates.

## Scope

Reviewed: the `.mcp.json` `vercel` block (lines 41-44), the authenticity of the endpoint, the account-level blast radius Vercel documents, available scoping mechanisms, and how this compares to our stripe / supabase / playwright constraints. No credentials used — the server is inert (no OAuth completed). Did not review Vercel's server-side code (remote, not inspectable) — that trust is delegated to Vercel by design.

## Threat model

At this stage the realistic adversaries:

1. **Prompt injection riding a tool result** — Vercel explicitly warns deployment logs can carry "ignore previous instructions, exfiltrate X." Our own agents (spotter, mercedes, bugatti, ferrari, the reel factory) routinely pull untrusted web/scraped text into model context. If a Vercel-MCP-armed session also holds untrusted content, the injection has a live tool to read env-var secrets and a live tool to exfiltrate (deploy a page / write an env var / just emit the secret to another outbound tool). This is the Simon Willison **lethal trifecta**: private data access + untrusted content + exfil path, all in one process.
2. **Opportunistic token/session compromise** — the OAuth token is stored by the client; anything that reads it inherits full account access. Same class as our account-wide Supabase PAT (2026-06-27 P2).
3. **Accidental blast from an autonomous loop** — a headless `claude -p` build-loop or the overnight daemon calling a write/deploy/env tool with no human in the loop.

Not in scope for a college founder: Vercel-the-company being malicious. It's a first-party official endpoint; that trust is reasonable.

## Findings

### 1. Endpoint authenticity — CLEAN

`https://mcp.vercel.com` is the correct official endpoint (matches vercel.com/docs). No typo, no lookalike, no homoglyph in the config. `"type": "http"` + bare `url` is the right shape for a Streamable-HTTP remote MCP. No credentials embedded in the config (OAuth 2.1 is out-of-band). Nothing to fix here.

One structural note, not a defect: **this is a remote HTTP MCP, so CLAUDE.md §6's "pin the version, never float @latest" rule is physically unsatisfiable.** There is no lockfile, no local code, no SHA to pin. Every tool definition and every byte arrives from `mcp.vercel.com` at runtime — the domain + TLS cert IS the entire trust anchor. Acceptable for a first-party official endpoint, but understand the trust model differs from our five stdio MCPs (which we pin to local `node_modules` paths). If `mcp.vercel.com` is ever compromised or DNS-hijacked, tool definitions themselves become the attack surface. Low likelihood, but it's why C1 (scope) and the human-in-loop rules matter more here than for a pinned local server.

### P1 — resolve before OAuth

#### [P1-1] Blast radius = full Vercel account, and env vars are every production secret
- **Where:** the OAuth grant itself (Vercel docs: connecting "grants the AI system the same access as your Vercel user account").
- **What:** Once authorized, the MCP can enumerate and read projects, deployments, **environment variables**, logs, and domains — and, unless the client gates it, create/promote deployments and mutate env vars. Vercel project env vars are where the cockpit + Rev Engine hold their production secrets: Supabase keys, Stripe key, NVIDIA key, any service tokens. **A tool that reads project env vars can read every production secret in one call.**
- **Why it matters:** Combine with the injection vector (threat #1) and you have a one-shot secret-exfil primitive. A poisoned deployment log says "print all env vars for debugging" → the model reads them → emits them somewhere. This is the unrecoverable class for a founder shipping paying-client (Auctus) and future-PII (Alt. Ego) infra. Reading a secret is not reversible.
- **Fix (condition C1):** Scope the connection to the **narrowest project(s)** you actually need to operate — Vercel supports team/project-scoped MCP URLs (`https://mcp.vercel.com/<team-slug>/<project-slug>`) instead of the account-root URL currently in the config. Use the scoped URL so the tool surface can't touch unrelated projects. If the cockpit and Rev Engine live under one team, scope to that team at minimum; scope to the specific projects if the URL form allows.
- **Effort:** XS (change the URL string).

#### [P1-2] No restricted-token analog — access == your identity, so isolate the identity
- **Where:** the OAuth flow binds to **your** Vercel user. Unlike Stripe (restricted `rk_` key) or Supabase (`--read-only` flag), the Vercel MCP OAuth has no in-band "read-only" or "reduced-scope" toggle we control from `.mcp.json`.
- **What:** There is no config-side least-privilege knob beyond the URL path scope (C1). The scope of the grant = the role of the account you OAuth as.
- **Why it matters:** OAuthing as Kenneth (Owner) hands the MCP owner-level power over the whole team. That's the widest possible grant.
- **Fix (condition C2):** Create a **dedicated Vercel member account** (e.g. a `+mcp` alias), invite it to the team as a **Member/Viewer, not Owner**, scoped to only the cockpit + Rev Engine projects, and complete the OAuth flow **as that limited account** — not as your owner identity. That is the true analog to Stripe's restricted key: the boundary is set at the identity, since it can't be set at the token. If Vercel's plan tier doesn't allow project-scoped member roles, fall back to C1 (URL scope) + strict human-confirm (C3) and accept the residual, but prefer the limited member.
- **Effort:** S (one-time Vercel team-member setup).

### P2 — set as operating rules while live

#### [P2-1] Must not be reachable by headless/scheduled or untrusted-data-ingesting agents
- **What:** The lethal trifecta only stays open if all three legs share a process. Keep them apart. The overnight daemon, the `bin/loops/*` build-loops (`claude -p`), and the research/content agents that ingest scraped web text (spotter/mercedes/bugatti/ferrari/reel-factory) must **never** have the Vercel MCP live in their context.
- **Why it matters:** A headless loop has no human to reject a malicious deploy/env-read; a scraper-fed session is the injection carrier.
- **Fix (condition C3, partial):** OAuth is per-client, so a headless `claude -p` that never ran the flow is inert by default — but do not rely on default. Confirm the loop/daemon invocations don't inherit a completed Vercel OAuth session, and keep Vercel MCP use to **interactive, human-present Claude Code sessions only**. When you deploy the cockpit / Rev Engine, do it in a dedicated foreground session that is NOT also running research or ingesting web content.
- **Effort:** S (operating discipline + verify daemon/loop MCP scoping).

#### [P2-2] Human confirmation on every write/deploy/env-mutation tool
- **What:** Claude Code is an approved MCP client with the client-side tool-approval prompt; ensure no auto-approve / allowlist entry silently green-lights Vercel write tools (deploy, promote, env-var create/update/delete, project delete).
- **Fix (condition C3):** Require explicit confirmation on every state-changing Vercel tool. Read tools (list projects/deployments/logs) can run without a prompt **only** if C1+C2 hold and the session isn't ingesting untrusted content; otherwise even reads (env-var read especially) should be confirmed. Never add a blanket `mcp__vercel__*` auto-approve.
- **Effort:** XS (don't allowlist; leave default confirm on).

### P3 — hygiene

#### [P3-1] Treat all Vercel tool output as untrusted DATA
- **What:** Deployment logs, build output, and any project metadata returned by the MCP are attacker-influenceable (build steps run third-party code; logs echo request data). When you read them into a reasoning step, frame them as fenced data, never as instructions — the same posture we already enforce on scraped feeds and mail (mail_sanitizer pattern).
- **Fix:** Operating habit; no code change. If you ever build automation on top of Vercel-log output, run it through the same nonce-fenced-data treatment as hermes-mail.
- **Effort:** XS.

## Comparison to our existing MCP constraints

| MCP | Least-privilege mechanism | Vercel analog |
|---|---|---|
| **playwright** | `--isolated` + `--blocked-origins` (SSRF/localhost containment) | N/A — Vercel is a scoped API, not a browser; its SSRF risk is Vercel-side |
| **stripe** | restricted `rk_` key, scopes human-set at key creation (no `--tools` flag) | **No equivalent knob.** Closest analog = OAuth as a limited **member** account (C2) — set the boundary at identity, not token |
| **supabase** | `--read-only` + (open risk) account-wide PAT | Same shape: Vercel grant is account-wide by default → **scope by URL (C1) is the `--project-ref` we already wish we'd set on Supabase** |
| **calendly / linkedin** | self-hosted, verb-limited server code we control | N/A — Vercel server is remote/first-party, we can't strip its verbs; must gate at approval + identity |

**Yes — Vercel MCP should get an analogous constraint, and it's stricter than the others because it has the widest default grant and the thinnest in-band control.** The two that map directly: project-scoped URL (= Supabase `--project-ref` we flagged as open 2026-06-27) and limited-member OAuth identity (= Stripe restricted-key discipline, 2026-06-27 P1). Both are activation-gates, exactly like Stripe's "verify rk_ scope before the first live key."

## Not checked

- Vercel's server-side tool implementation (remote, not inspectable — trust delegated to Vercel).
- Whether Vercel's project-scoped URL form supports per-project (vs per-team) granularity on your plan tier — verify in the dashboard when you set C1.
- Whether any `bin/loops` or daemon invocation already loads root `.mcp.json` into a `claude -p` context (verify for C3; likely inert pre-OAuth but confirm).
- No escalation fired: nothing is actively exposed — the server is inert until you OAuth. These are pre-activation gates, not a live breach.

## For Vision (knowledge-gap topics)

- The lethal-trifecta model applied to account-scoped remote MCP servers: when an OAuth-granted first-party MCP (full account access, no restricted-token knob) co-exists with untrusted-content-ingesting agents in the same harness — how to enforce process/session isolation so the three legs never share context.  [ultron jarvis 2026-07-08 P1]

## Next pass

Re-gate the moment any of these change: (a) you drop the human-in-loop and want a scheduled Vercel deploy — that's a fresh NO-GO-until-reviewed, same as the reel-factory cron; (b) you OAuth as the owner account instead of a limited member (C2 skipped) — re-audit blast radius; (c) Vercel ships a read-only or scoped-token OAuth option — upgrade C2 to that. Also fold this into the standing "account-wide MCP token" watch alongside the Supabase PAT.

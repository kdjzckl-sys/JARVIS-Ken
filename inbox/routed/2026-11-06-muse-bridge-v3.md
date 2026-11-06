# Routed to ANVIL: build the Muse bridge (v3) — ratified 2026-11-06

**Routed by JARVIS on Kenneth's instruction.** The decision is `decisions/2026-11-06-muse-mcp-ratified.md`. Read it first. Its six conditions are the floor of this spec, not suggestions.

## Kenneth's words (2026-11-06)
> "So I want to do this. I don't care if they all say says to do not proceed because so it runs through me. So let's say for drafting emails or something, it has to go through me because I'm the one looking at it. And one thing I can do through Moose that I can't do through my current system is I can voice record how I want it to and the tone I want it to do it in. And we take it a step further. I can tell it to do client proposals or whatever. I'm totally fine with that. I don't care if client A information is going out to Moose. I trust Moose. So figure out a way how we can make this work."

Earlier (11-06): "this will be the bridge between me and jarvis and everything else i do". 11-04: see `os/forge/muse-mcp/DESIGN-v2-channel.md`.

## Process — Kenneth, 2026-11-06: "Before you build or anything, I want you to first research, then implement, then test, and then build it fully."
Four phases, in order. No phase starts until the one before it has its deliverable on disk. The numbered list below is the scope; this is the sequence.

**Phase 1: Research.** Deliverable: `os/forge/muse-mcp/RESEARCH-v3.md`. Every question is answered from a primary source (official docs, RFC, spec, source code), or marked UNKNOWN with how to find out. Secondary sources are labelled. No code changes in this phase.
1. **Muse connectors:** transport (Streamable HTTP?), auth (does it send `Authorization: Bearer`, or a custom header?), redirects, timeouts, retries when the server is down. Sources: platform.muse.ai/docs, plus the Muse-written connector file Kenneth pasted 11-06 (helper template with a custom User-Agent, a proxy handler and redirects disabled).
2. **Meta's terms, primary:** does Meta train on or retain data Muse fetches through a connector? Where is the opt-out, and what does it cover?
3. **Tailscale Funnel:** allowed ports, TLS, auth options, bandwidth and rate limits, what happens on node-key expiry, and how to restrict it to one path.
4. **Approval bound to the item:** prior art for a code tied to *what* is approved, e.g. PSD2 SCA "dynamic linking", OATH OCRA (RFC 6287) challenge-response, and WebAuthn transaction confirmation. Which of these works with Kenneth's authenticator app, and which needs a surface Muse doesn't control?
5. **Search without an oracle:** match on redacted text; constant-shape responses.
6. **Python stdlib HTTP hardening:** per-request socket timeout, concurrency caps on `ThreadingHTTPServer`, slowloris behaviour.
7. **Relayed-text injection:** fencing and spotlighting/datamarking patterns for text Muse relays, and how the existing `jarvis_voice.mail_sanitizer` holds up against them.
8. **Draft landing:** which existing path creates a Gmail draft headless (Gmail MCP `create_draft` vs the CDP draft path), and where a proposal document lands per OS.
9. **Handoff without opening seats:** `route.py --dry-run` exit codes and the queued-brief path when the seat is closed.

If research changes the design or contradicts the decision's conditions, stop and report to Kenneth (through JARVIS) before Phase 2.

**Phase 2: Implement.** The fixes, then the v2 + v3 tools, as the research settled them.

**Phase 3: Test.** Unit tests with a mutant that proves each one can fail. An end-to-end run on loopback with a fake Muse client built to the Phase 1 findings (same headers, no redirects). Adversarial cases: an injected instruction in relayed text, an approval substituted to a different item, a search-oracle probe, slowloris. Every one must fail closed.

**Phase 4: Build fully.** Ultron audit filed in `os/forge/audits/`, then Kenneth's `init-token`, then serve, then the Funnel, then one live round trip with Kenneth: dictate in Muse → draft returned → approve → Gmail draft appears in his outbox. The round trip working is the definition of done.

## Scope — what ANVIL should do (stark builds, ultron gates, ANVIL chairs)
1. **Fixes first** (decision condition 2), each with tests and a mutant that proves the test can fail:
   - `search_notes`: match on the egress-filtered text, not the raw line (`server.py:341`), and give one uniform answer whether or not a credential was hit (`:445` vs `:348`).
   - Socket timeout + concurrency cap on the HTTP server (`server.py:534`), and a rate limit on 401 audit writes.
   - Bind the TOTP step-up to the item's sha256 (`command-channel/src/command_channel/approvals.py:565`, `decide_by_prefix` `:596-618`).
2. **The channel** (v2 tools from DESIGN-v2-channel.md on the same gateway, plus the v3 additions):
   - `send_to_jarvis` gains `kind` (`task` | `note` | `draft_email` | `draft_proposal`) and optional `tone`, `to`, `about`. Kenneth dictates by voice in Muse; Muse sends text. `tone` passes through verbatim to the drafter.
   - `get_draft(hash16)` returns the full draft for review in Muse. Class A to Meta here is ratified.
   - Intake: Muse text is fenced as untrusted data (`jarvis_voice.mail_sanitizer` pattern) and routed to the **owning OS's** drafting lane: Auctus proposals and client email to TORQUE's lane, career email to OUTCRY's, personal to nissan. The drafting lane has no send verbs and no shell.
   - Drafts pass the voice gates the lane already uses (`bin/slop`, `bin/outbound/human_voice.py`).
   - `decide(approve)` = **stage only**. An email becomes a Gmail draft through the existing draft path (hermes-mail never sends); a proposal becomes a document in the lane's output folder. Never an external send.
   - Muse reads drafts, never raw `areas/` client files. The v1 deny list stays.
3. **Ultron audit** of the whole surface, filed in `os/forge/audits/`, with `server.py` and `scope.json` pinned by sha256.
4. **Go-live in the decision's order:** fixes → audit → token (Kenneth runs `init-token`; 30-day rotation) → serve → Funnel. Tell Kenneth each step that's his.
5. Put the decision's kill-condition line in `os/forge/muse-mcp/README.md` status. `board/ledger.ps1` tracks the decision itself (kill check 2026-12-18).

## Known
- `server.py check` (11-06): scope 4 roots, 3,087 identity terms, token missing. Ratified: yes, as of this decision.
- The Tailscale node key expires 2026-12-19. Kenneth must disable key expiry in the admin console; the CLI can't.
- Box memory ran 86–95 % commit on 11-06. Respect `bin/agents/ram-floor.json`, and run builds and test suites when the box is idle.

## Unknown
- Whether Muse holds and retries a task while the box is down.
- Whether Muse's custom connectors send a `Authorization: Bearer` header the way the gateway expects. The Muse-written connector file Kenneth pasted 11-06 shows Python helpers in Muse's workspace calling HTTP MCP endpoints with custom headers; a bearer path is unconfirmed. Find out before the token is issued.
- Client-agreement restrictions (decision, Unresolved #2). That one is Kenneth's to check, not ANVIL's.

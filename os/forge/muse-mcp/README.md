# jarvis-muse: a read-only MCP server for Meta's Muse

**Status: BUILT, STAGED, NOT LIVE.** `serve` refuses to start (exit 3) until the kernel ratifies
`decisions/*muse-mcp*.md`. Proposal: `os/forge/proposals/2026-11-04-muse-mcp-class-a-egress.md`.

Kenneth (2026-11-04) asked for an MCP that lets Muse, Meta's personal agent, read **his own data**. That data is
Class A, and CLAUDE.md §8 says Class A never leaves Anthropic. So this is a hard-rule change, and that goes to /board.
The 2026-08-23 precedent kept the rule standing and enforced it per payload, with a guard at the choke point. This
server is that guard for Muse.

## What Muse can do
Five read-only tools: `read_compass`, `read_daily_note`, `list_notes`, `read_note`, `search_notes`. There are no write tools.

## What stops it
| Layer | Rule | Where |
|---|---|---|
| Ratification | `serve` exits 3 without `decisions/*muse-mcp*.md` + `## Ratification` | `ratification()` |
| Network | binds 127.0.0.1 only (in code); a tunnel fronts it | `HOST` |
| Auth | bearer token outside the repo, constant-time compare | `<state>/token` |
| Scope | `scope.json`: compass, daily, weekly, wiki concepts | `scope.json` |
| Hard deny | `areas/ os/ bin/ runtime/ inbox/ queue/ memory/ routing/ board/ .claude/ JARVIS/wiki/raw/ JARVIS/wiki/pages/people/` and names like contact/deal/crm/lead/prospect/client/secret/token. Code, not config | `denied()` |
| Links | junction/symlink targets are re-checked against the deny list and scope | `resolve_note()` |
| Credentials | any credential-shaped string blocks the whole response (rules from `bin/revolver/lib/guard.mjs`) | `BLOCK_RULES` |
| Other people | emails, phones, addresses, cards, SSNs, host paths are redacted, and so are 3,081 filed contact/prospect/firm names from `bin/revolver/lib/denylist.mjs`. No name list = no start | `REDACT_RULES`, `build_identity_terms()` |
| Abuse | 64 KB body, 48 KB output, 30 calls/min, Origin header refused, POST only | `Gateway` |
| Off switch | `server.py kill`: every request 503 | `<state>/KILL` |
| Record | `<state>/audit.jsonl`: tool, args, bytes, sha256, redaction counts. Never the text | `audit()` |

`<state>` = `%LOCALAPPDATA%\jarvis\muse-mcp` (outside the repo, because os/forge is auto-pushed).

## Measured on the real repo (2026-11-04)
360 files in scope. 0 blocked by credentials. 1,980 pattern redactions (1,856 are token-shaped ids, mostly commit SHAs)
plus 346 name redactions across 104 files. Tests: `py -3 -I os/forge/muse-mcp/test_server.py`, 32/32. Mutation check:
16/16 mutants caught against a passing control (bind-all, auth bypass, traversal, junction escape, no credential block,
no PII or name redaction, any-file ratification, no kill switch, any origin, no body cap, no rate limit, deny lists off,
serve without names).

## What still leaves (the residual the board has to accept)
- **Kenneth's own data, by design:** his plans, finances, health, training and whatever else is in his daily notes and compass.
- **Names nobody filed:** a prospect who appears in a daily note but not in areas/network or the pipeline JSON passes as plain text.
- **Over-redaction:** card and phone patterns hit some plain numbers, and firm names shared with his own entities get redacted. That is the safe direction.
- **Meta's side:** what Muse stores, trains on or forwards is outside this box. Ars Technica reported a "serious 0-day" in Muse on 2026-09-22 (clipping title only; details unverified).

## Go-live order (each step is Kenneth's or the kernel's, never ANVIL's)
1. `/board` on the proposal. Kenneth ratifies, and JARVIS writes `decisions/2026-11-xx-muse-mcp.md` with `## Ratification`.
2. ultron audits this folder and returns SHIP. Since 2026-11-07 this step is **enforced in code**: `serve` refuses unless a
   file `os/forge/audits/*muse-mcp*.md` carries these exact full lines for the bytes on disk:
   `muse-mcp-pin: server.py <sha256>`, `scope.json`, `stepup.py`, `denylist.mjs` and `drafter-prompt.md` lines the same
   way, `muse-mcp-pin: store <sha256>` (only when a proposal store is set), and `muse-mcp-verdict: SHIP`. Pins are exact,
   so any change to the bridge needs a new audit. A non-SHIP verdict on the same bytes vetoes. Since gate 3 (G3-3),
   every seat-side `queue` verb checks the same gate, so a seat never drains with edited code.
3. `py -3 -I os/forge/muse-mcp/server.py init-token`, then `check`, which must say `serve: would start`. The token expires
   after 30 days: `serve` refuses an older one. `rotate-token` writes a fresh one; paste it into Muse, then restart `serve`.
4. `py -3 -I os/forge/muse-mcp/server.py serve` (port 3391; `MUSE_MCP_PORT` to change).
5. Public HTTPS: Muse runs on Meta's cloud, so it needs a tunnel, e.g. Tailscale Funnel to `http://127.0.0.1:3391`. Exposing a public endpoint is Kenneth's command.
6. In Muse: add the URL plus the `Authorization: Bearer <token>` header. Third-party write-ups say Muse Code takes MCP servers in a settings file and the consumer app builds its own connectors. Unverified against Meta's docs.
7. Off: `server.py kill`, then take the tunnel down. `kill` stops Muse (503) and the seat side too: `queue draft`,
   `release` and `staged` refuse until `unkill` (gate 4 G4-3).

Widening `scope.json` is a change ultron re-gates, and the pin gate refuses to serve it until ultron has. The hard deny list can only be widened by editing code, which ultron also re-gates.

**Draining (ultron re-gate N-1, 2026-11-07): see `DRAIN.md`.** Every OS has a lane (Kenneth: "connect to Jarvis and all the
OS's").
- **Tasks and notes are captured, never executed.** A seat sees the id; Kenneth reads his own words in Muse.
- **An email is drafted by `queue draft`.** It runs a headless Claude (`drafter-prompt.md`, model `claude-sonnet-5`) in
  `--safe-mode` with `--permission-mode dontAsk`, no tools, no MCP servers, no settings, an empty working dir and a
  minimal environment.
  - Its stream-json init event must come first and show no tools, no MCP servers, only `@builtin` plugins and
    `dontAsk`. It is checked on every run, so a CLI auto-update can't undo it silently. A child that fails is killed
    before it replies (gate 3 G3-1).
  - Not fully sealed: for its 2-4 s the child is still a registered Claude Code peer, with a messaging pipe another
    session could write to (gate 4 G4-2). The CLI has no switch to turn that off yet. What the gateway can do, it
    does: after the init only `assistant`, `rate_limit_event` and `result` events are accepted. An injected turn, a
    notification, any new event type or a tool call kills the child on sight. A message folded silently into the
    turn can't be seen. The command must be the native `claude.exe` (G4-1).
  - The brief and the one contact record (`areas/network/contacts/<client_ref>.md`) go to it on stdin. The record is
    cleaned like relayed text first (NFKC, the invisible strip, fence forgery; G3-2). The child reads nothing.
  - Its reply must be `TO / SUBJECT / BODY` or `FAIL`, and every recipient must appear in that record.
  - The seat sees only `drafted <hash16>` or a fixed reason.
- **No seat-side verb prints relayed text or takes a seat-written body.** There is no `claim`, `submit-email` or
  `submit-proposal`.

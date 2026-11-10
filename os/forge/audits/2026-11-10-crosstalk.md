---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-10
scope: os/forge/crosstalk/ (Muse <-> ChatGPT relay MCP server), gate 1 under CLAUDE.md 6
p0_count: TBD
p1_count: TBD
p2_count: TBD
p3_count: TBD
vision_topics: TBD
top_finding: TBD
---

# crosstalk relay: ultron gate 1 — 2026-11-10

## What I could not resolve

(IN PROGRESS. server.py has been read in full. Next: the imported Muse bridge, the tests, the mutants (read only),
the proposal and the decision.)

## Scope

## Threat model

## Pins (recomputed 2026-11-10, sha256)
All five match the brief:
- os/forge/crosstalk/server.py ff64443b72e2585079656c04b277ac5ab816083480afed6bfd26252cc2107877
- os/forge/muse-mcp/server.py 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05
- bin/revolver/lib/denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
- os/forge/crosstalk/test_server.py 62b515cabf10b235674ff0f7f3d3855963443b3745b6684066d47b33b2dd291c
- os/forge/crosstalk/mutants.py d55178f03134a45fc7544a7566ef719cf2cb9fb32f160bd26f93f5d22d82a62b

## Working notes (provisional, from server.py; to be verified against the bridge and tests)

- N1. `ratification()` and the name list read `REPO_ROOT`, which the `CROSSTALK_ROOT` env var overrides. `audit_gate()`
  is pinned to `CODE_ROOT`, but ratification is not. `serve` has no TTY check, so any process that can launch serve can
  pass a "ratified" decision, class A included, plus a name list of its choosing, without writing to decisions/.
  Candidate P2.
- N2. RULED OUT. A `Content-Length` that passes `isdigit()` but fails `int()` (\xb2, or more than 4,300 digits) raises
  ValueError before auth. But the bridge's `CappedServer.handle_error` (muse-mcp/server.py:1979-1982) sends it through
  the capped pre-auth audit: no traceback, no uncapped write. The attacker loses only its own response.
- N1 (revisited). The bridge does the same with `MUSE_MCP_ROOT` (muse-mcp/server.py:85, :477), and gate 1 on the bridge
  ruled that pin gates guard against "drift and accident, not a same-user writer". By that standard this is P3. The
  accident path is real, though: a leftover CROSSTALK_ROOT pointing at a test fixture would silently serve class A with
  a toy name list. And unlike the bridge's `check`, the relay's `check` doesn't print the repo root.
- N3. The `oauth` and `token` rate buckets are global and are charged BEFORE the client is validated. 20 junk
  requests a minute from anyone lock out Kenneth's consent page and ChatGPT's hourly refresh. Availability only.
  Candidate P3.
- N4. The API lane sends the stored thread to api.openai.com without re-filtering it against the CURRENT name list.
  The ChatGPT app's read path re-filters its output, but `_context` does not. Candidate P3.
- N5. The 40/day ask cap counts only DELIVERED answers. Refused or failed calls, which OpenAI still bills, don't count.
  The real ceiling is Muse's send cap: 20 an hour, 100 a day. Answers over 4,000 characters are dropped entirely
  (1,500 output tokens can exceed that). Candidate P3.
- N6. The CLI's `revoke` and `clear --yes` delete their files without taking the store lock. A token or send write that
  serve has in flight can bring the deleted state back. `rotate-client` uses the locked `revoke_all()`. Candidate P3.
- N7. A later decision that SUPERSEDES or revokes crosstalk, if it carries `## Ratification`, still counts as ratified.
  decisions/ is append-only, so the kernel has no in-band way to un-ratify. Candidate P3.
- N8. The README says "TTY only, so a seat or script can't mint one". A seat that can run code can wrap `pair` in a
  pseudo-console. It can also read client.json and messages.json in the state dir directly. The TTY check is a speed
  bump, not a boundary. Doc correction.
- N9. MEASURED. The drain is bounded per recv, not in total. `_drain` does `settimeout(DRAIN_S)` and then a single
  `rfile.read(n)`, and BufferedReader keeps calling recv until it has n bytes. G5-3 specified a monotonic TOTAL deadline
  with a `read1` loop. Loopback probe (scratchpad probe_drain.py, in-process server on 127.0.0.1): a client that sends
  headers and then nothing got its 401 at 0.52 s. A client that trickles 1 byte every 0.3 s got NO answer during a 4 s
  trickle. So an anonymous trickler holds a slot until the reaper's 30 s, which is the case G5-3 warned about.
  `test_the_drain_is_bounded` only covers the silent client. P3 (same class as gate 1's A-2, which was P3).
  The pre-auth OAuth body reads (`_body(4096)` and `_body(8192)`) have the same exposure: 10 s per op, up to 30 s total.
- Cleared so far: the OpenAI opener (fixed URL, ProxyHandler({}), every redirect refused, TLS verification on by
  default); store=false, no tools, pinned model; failure notices are built from codes only; the code, refresh and PKCE
  logic; Basic auth; the consent race; CSP and frame-ancestors on the pages; tokens stored hashed; latest-wins revoke.

## Attack areas

### 1. OAuth
### 2. Pairing gate
### 3. Egress
### 4. Injection between the assistants
### 5. Availability on a public URL
### 7. OpenAI API lane
### 8. Gates

## Findings

### P0
### P1
### P2
### P3

## Test run
- C: had 6.2 GB free. One run of `py -3 -I os/forge/crosstalk/test_server.py` on test_server.py 62b515ca...:
  **Ran 80 tests in 14.876s, OK.** (PowerShell 5.1 wraps unittest's stderr dots as NativeCommandError; exit was OK.)
- I did not run mutants.py: ANVIL runs all 66 on the same bytes. I read it only.
- One extra loopback-only probe (N9). It started the relay's own server in-process on 127.0.0.1, with state in a temp
  dir, and made no outbound call.

## Not checked

## For Vision (knowledge-gap topics)

## Next pass

(pin and verdict lines pending)

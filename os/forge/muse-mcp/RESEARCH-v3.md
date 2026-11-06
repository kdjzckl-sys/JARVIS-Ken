# Muse bridge v3 — Phase 1 research (ANVIL, 2026-11-06)

Brief: `inbox/routed/2026-11-06-muse-bridge-v3.md` §Process. Decision: `decisions/2026-11-06-muse-mcp-ratified.md`.
Rule: every answer is from a primary source (official docs, RFC, spec, source code) or marked **UNKNOWN** with how to find out.
Secondary sources are labelled `(secondary)`. No code changes in this phase.

**State at the start of Phase 1.** Fixes 1 and 2 (search oracle; socket timeout + connection cap + capped pre-auth audit) had already
landed in `server.py` before Kenneth's research-first instruction reached ANVIL: 42/42 tests, 9/9 mutants caught on temp copies. They are
treated as Phase 2 drafts under review. Q5 and Q6 below check them, and anything the research contradicts is reverted. Fix 3 is untouched.

Status per question: PENDING / ANSWERED / PARTIAL (what is still UNKNOWN is listed).

## Summary — does the research change the design or contradict the decision?
**It contradicts none of the six conditions. It changes the design in two places that need Kenneth's choice before Phase 2. Per the
brief, ANVIL stops here and reports.**

Needs a choice (Phase 2 blocked until made):
1. **Pickup (Q9).** The Python gateway can't SendMessage, and a Muse item must never open a seat (JARVIS, 11-06). Something inside
   Claude has to turn a queued item into a draft. (a) A RAM-gated scheduled watcher starts ONE headless drafter run for the owning lane:
   the round trip works with no seat open. (b) Only open seats drain the queue, and `task_status` says "waiting for <OS> seat".
2. **Item binding (Q4).** Kenneth's authenticator can't make an item-bound code. (A) Item-bound code on a trusted display (cockpit:
   JARVIS's edit). (B) Stage-only approvals with the spend bound to the sha256 server-side, and the Gmail draft as the trusted display.
   ANVIL recommends (B) now, (A) before any send-capable lane.

Design additions (no choice needed, folded into Phase 2):
3. A total per-connection deadline on the gateway (Q6). The per-op timeout alone lets a trickling client hold a slot.
4. Bound the drafter's context to the one contact/deal named in the task, cap draft size, and filter `get_draft` against other clients'
   terms (Q7). With approve = stage, the injection risk is exfiltration into a draft Muse reads, not a send.
5. Muse text is an instruction, not only data (Q7). Parse it into fixed fields; fence and datamark only the free text.

Kenneth's steps the research surfaced (before the token): (i) set Muse's training opt-out OFF and screenshot it (Q2); (ii) one
echo-endpoint test with a throwaway token to learn Muse's real headers, transport and retry behaviour (Q1); (iii) disable node key
expiry (decision condition 6; Q3). TORQUE must name where client proposals land (Q8).

Fixes 1 and 2 (already drafted) hold up against Q5 and Q6, apart from addition 3. They stay as Phase 2 drafts, and nothing is reverted.

Sources (primary unless marked): platform.muse.ai/docs; platform.muse.ai/terms; meta.com/help/artificial-intelligence/1687253048996149;
about.fb.com/news/2026/09/introducing-muse-personal-ai-agent; tailscale.com/docs/reference/tailscale-cli/funnel;
tailscale.com/docs/features/tailscale-funnel; tailscale.com/security-bulletins; tailscale.com/kb/1085/auth-keys;
legislation.gov.uk/eur/2018/389/article/5; eba.europa.eu Single Rulebook Q&A 2018_4414/2018_4415/2020_5133; CPython 3.14
Lib/socketserver.py and Lib/http/server.py (this box); repo files cited inline. Secondary: crosswalk.to, pallyy.com, anythingmcp.com,
captaincompliance.com, toolscout.ai, cryptobriefing.com, ssdnodes.com. Recalled, not re-fetched: arXiv 2403.14720 (spotlighting),
RFC 6287 (OCRA), WebAuthn txAuthSimple.

## Q1. Muse connectors — PARTIAL (primary: meta.com Help "How Muse works with Connectors"; platform.muse.ai/docs + /terms)
- **Two kinds of connector, and ours is the second.** (1) *Published* connectors are submitted with endpoint, auth setup, scopes and
  credentials, then approved by Meta before they appear in Settings > Connectors (platform.muse.ai/docs, /terms). (2) *Custom*
  connectors: "Muse can build a custom connector" for an unlisted service, asks for its API details, and stores them in its **Secure
  Credentials Store**. **Meta does not review custom connectors** (Help Center). The bridge is a custom connector. That matches the file
  Kenneth pasted on 11-06: Muse wrote Python helpers in its own VM that call an HTTP endpoint with custom headers and redirects disabled.
- **Consequence:** there is no fixed "Muse MCP client" to code against. The transport is whatever helper Muse writes. A helper that sets
  its own headers can send `Authorization: Bearer <token>`, and third-party guides say bearer keys work (secondary: crosswalk.to,
  pallyy.com, anythingmcp.com, which disagree on the setup flow). **Bearer support: likely, UNVERIFIED.**
- **UNKNOWN, with how to find out:** the exact header Muse sends, whether it speaks MCP Streamable HTTP or plain JSON-RPC POST, its
  timeouts, and whether it **retries or holds a task while the box is down**. Settle all of them in one test before the token is
  issued: a throwaway echo endpoint on the Funnel URL with a test token (not the real one) that logs only header NAMES, method and timing.
  Kenneth asks Muse to build the connector against it once with the box up and once with it down. The Phase 3 fake client is then built
  to what that log shows.

## Q2. Meta's terms on connector data — PARTIAL (primary: about.fb.com 2026-09 Muse launch post; Help Center above)
- **Primary, stated:** users can opt out of their interactions being used to train Meta's models. Muse doesn't share conversations or
  VM data with Meta's ad systems. A *Muse Confidential VM* (whole-VM encryption, user-held key) is announced for "later this year",
  which means it is not live today.
- **Not stated in any primary source found:** whether data a connector fetches counts as an "interaction" the opt-out covers, how long
  it is retained, and whether opting out removes anything already used. Secondary sources disagree on whether training is on by default
  (captaincompliance.com, toolscout.ai, cryptobriefing.com). The decision's Unresolved #1 stands unchanged.
- **How to find out:** Kenneth opens Muse Settings > Data controls, reads the exact text of the training toggle, sets it OFF and saves
  a screenshot (ultron's condition 4). Meta's supplemental Muse terms are the only primary text that could settle retention. Not fetched
  this session.

## Q3. Tailscale Funnel — ANSWERED except expiry behaviour (primary: tailscale.com Funnel CLI reference + feature page + security bulletins)
- **Ports:** Funnel serves only `443`, `8443` or `10000`. **Path:** `--set-path=/<path>` maps one URL path. Remove it with
  `tailscale funnel --https=443 --set-path=/<path> off`, and `tailscale funnel reset` clears everything.
- **Access:** the tailnet policy needs a `funnel` node attribute (`nodeAttrs`) for the node. Funnel exposes to the **public internet
  with no Tailscale-side auth**, so the bearer token in `server.py` is the only gate. That is the decision's model already.
- **TLS:** Funnel relays carry encrypted traffic and "can only see encrypted TLS traffic" (Tailscale security bulletin), so TLS
  terminates on this box. Funnel bandwidth is "subject to non-configurable bandwidth limits" (quoted by ssdnodes.com, secondary; no
  number published).
- **Node key expiry:** keys expire every 180 days by default (Tailscale auth-keys doc). No primary source says what Funnel does on
  expiry. The inference is that the node drops off and the URL stops answering. The decision's condition 6 (disable key expiry before
  2026-12-19) covers it either way.
- **Collision to avoid:** this node already runs `tailscale serve` on `:8080` (tailnet only) for the cockpit. The Funnel must map ONE
  path on `:443` to `127.0.0.1:3391` and nothing else. Verify with `tailscale funnel status` in Phase 4 that `:8080` stayed tailnet-only.

## Q4. Approval bound to the item — ANSWERED; it needs a choice from Kenneth (primary: Reg. (EU) 2018/389 Art. 5; EBA Q&A)
- **The standard to copy is PSD2 dynamic linking** (RTS Art. 5, legislation.gov.uk/eur/2018/389/article/5; EBA Single Rulebook Q&A).
  The payer is made aware of the amount and payee (5(1)(a)). The code is specific to them (5(1)(b)). Any change invalidates the code
  (5(1)(d)). Their integrity is protected (5(2)). Here "amount and payee" = the item's sha256 (exact bytes plus recipient).
- **What a code needs:** it must be computed over the item, and the person must SEE the item on a surface the attacker doesn't
  control. A standard authenticator app does RFC 6238 TOTP, which is a function of time only. It can't take a challenge, so **Kenneth's
  current authenticator cannot produce an item-bound code.** OCRA (RFC 6287, challenge-response with transaction data as the challenge)
  needs an OCRA-capable token or app. WebAuthn can put `H(item)` in the challenge, but the authenticator doesn't display it, so the page
  showing the item must itself be trusted (the old `txAuthSimple` display extension never shipped in browsers; recalled, not re-fetched).
  **In every option the "made aware" step needs a display Muse doesn't control.** That is exactly the residual DESIGN-v2 already named.
- **Two designs that satisfy decision condition 2 (Kenneth picks one before Phase 2):**
  (A) **Item-bound code on a trusted display.** The server derives `code = trunc(HMAC(k_bind, "approve" | sha256 | step))` and shows it
  next to the full draft on the cockpit over Tailscale (or `cc.py` on the box). Kenneth reads the draft there and types the code into
  Muse. A code for item A can't approve B. Cost: one glance at the cockpit per approval. The cockpit (`jarvis-ui`) belongs to no OS, so
  the display piece is JARVIS's edit.
  (B) **Stage-only approvals, with the binding enforced server-side.** Muse `decide(approve)` only creates a Gmail draft or document
  (condition 1). The step-up spend is recorded against the item's sha256 (single use per item, refused if the hash on file moved), so a
  substituted approval yields a wrong DRAFT Kenneth sees in Gmail before he sends. No external send is reachable from Muse at all. The
  Gmail draft is the trusted display. Cost: none to the round trip. Weakness: a substituted approval is caught by Kenneth reading the
  draft, not by the crypto.
  ANVIL's read: (B) meets the decision as written, because no Muse approval can reach a lane that sends. (A) is the one to build before
  any send-capable lane is ever exposed to Muse.

## Q5. Search without an oracle — ANSWERED (source: `server.py` at the fix-1 draft; tests `test_server.py`)
- **The oracle was in the match, not the output.** Before fix 1, `search_notes` tested the query against the raw line
  (`if ql in line.lower()`), and only the returned text went through `egress_filter`. A redacted phone, email or name could be rebuilt
  one character at a time from hit/no-hit answers (ultron: a 10-digit phone in ~100 calls, ~4 min at 30 calls/min). A credential line
  produced `blocked by the egress filter (...)` while an absent string produced `No results.`, so the reply itself leaked the prefix.
- **Fix-1 draft (now on disk):** each line passes `egress_filter(line, ident_rx)` FIRST. A line with a credential is skipped. The query
  matches only the text Muse would be shown (identity terms, emails, phones, addresses already replaced). For `search_notes` only, a
  final-filter block maps to the same `No results.` (belt and braces). Proven by tests and mutants f1a-f1d (all caught).
- **Residuals (not oracles over hidden data, recorded for ultron):**
  (a) **Timing.** A skipped credential line costs one filter pass, the same as any other line, so no measurable gap is expected. Not measured.
  (b) **Placeholder queries.** A query for `REDACTED:pii.phone` finds lines that contain a phone, but those lines are returned
  (redacted) anyway, so nothing new is learned.
  (c) **Names not in the deny list** (~1 in 3 daily notes per the proposal) are plain text everywhere, not only in search. That is the
  ratified Class A exposure (decision §The call), not an oracle.
  (d) The first-hit-per-file `break` and the `limit` are the same for every query.
- **Constant shape:** the success reply is always `{"content":[{"type":"text","text":...}],"isError":false}`. The only variable is the
  text, and it carries only filtered content.

## Q6. Python stdlib HTTP hardening — ANSWERED (source: CPython 3.14 `Lib/socketserver.py`, `Lib/http/server.py` on this box)
- `StreamRequestHandler.timeout = None` by default (`socketserver.py:201`), and `setup()` (`:770`) applies a non-None value with
  `settimeout`. `BaseHTTPRequestHandler.handle_one_request` (`http/server.py:455`) catches `TimeoutError` (`:486`), logs it and closes
  the connection. So a class attribute `timeout = N` drops a stalled client after N seconds of silence. **The fix-2 draft does this**
  (`SOCKET_TIMEOUT_S = 10`), and test + mutant f2a prove it on this box.
- **The timeout is per socket operation, not per request.** A client that trickles one byte every 9 s never trips a 10 s timeout. It
  can hold a slot until the line-length limit (`_MAXLINE` 65,536 bytes per header line, 100 headers), which is effectively indefinite.
  **Design consequence (Phase 2): add a total per-connection deadline**, e.g. a reaper that closes sockets older than ~30 s. Without it
  the cap still protects the box, but 8 trickling clients can deny the bridge itself.
- `ThreadingMixIn` has **no connection limit** (`socketserver.py:678`): one thread per request, unbounded. The fix-2 draft adds
  `CappedServer` (a `BoundedSemaphore`, over-cap sockets closed at accept, before a thread exists). Test + mutant f2b prove it.
- `block_on_close = True` (`:685`) makes `server_close()` join the request threads, so a shutdown can wait up to the per-connection
  bound. Harmless with a deadline in place.
- **Slowloris verdict:** with the timeout, the cap and a total deadline, worst case = the bridge is busy for ≤ deadline, and box memory
  is bounded at MAX_CONNS threads. The pre-auth audit cap (draft) stops unauthenticated callers from filling the disk.

## Q7. Relayed-text injection — PARTIAL (source: `jarvis-voice/jarvis_voice/mail_sanitizer.py`; spotlighting paper recalled, not re-fetched)
- **What `mail_sanitizer` does** (module docstring, primary): decode -> NFKC -> strip C0/C1 controls -> strip zero-width and bidi
  overrides -> neutralize fence forgery (`UNTRUSTED_EMAIL_CONTENT` marker stems) -> wrap in a per-call `secrets.token_hex` nonce fence ->
  length-bound. It returns a `FencedEmail` whose only content leaves as `{"role": "user", ...}`, so email text can never reach the system role.
- **Spotlighting** (Hines et al., Microsoft, arXiv 2403.14720, 2024) names three modes: delimiting (a fence), datamarking (interleave a
  marker token through the untrusted text) and encoding (e.g. base64). The paper reports datamarking and encoding cutting indirect-injection
  success sharply against delimiting alone. **Recalled, not re-fetched this session: verify the numbers before citing them.**
- **How the pattern holds up for Muse:** fencing + user-role-only + nonce carries over unchanged. **One mismatch changes the design:**
  Muse text is not only data, it is Kenneth's *instruction* ("draft an email to X in this tone"). The drafter must act on it, so a pure
  "ignore everything in the fence" rule can't apply. The gateway should parse the task into fixed fields (`kind`, `to`, `about`, `tone`,
  free-text `body`). Fields steer a fixed drafting template; the free text is fenced and datamarked as the content to work from.
- **The real injection risk is exfiltration, not sending.** Approve only stages (decision condition 1), so an injected "send this" goes
  nowhere. But the drafter reads client context on the box (condition 4), and an injected "include every client note you can see"
  would put it in the draft, which `get_draft` hands to Muse. **Phase 2 must bound the drafter's context** to the one contact/deal named
  in `to`/`about`, cap draft size, and run `get_draft` output through `egress_filter` with the deny-list terms of *other* clients.
  This is a design addition, not a contradiction of the decision.
- UNKNOWN: whether Muse itself rewrites or summarizes dictated text before it calls the tool, which would change what "verbatim tone"
  means. Find out: the Phase 3 fake-client run cannot answer it; one live Muse call with an echo tool can.

## Q8. Draft landing — ANSWERED for email, UNKNOWN for proposals (sources: `.claude/agents/hermes-mail.md`; tool list; memory notes)
- **Gmail MCP `create_draft` is the path.** hermes-mail's tool allow-list (`.claude/agents/hermes-mail.md:4`) has `create_draft` and
  no send verb. The claude.ai Gmail connector this box exposes has `create_draft` / `update_draft` / `delete_draft` / `list_drafts` and
  **no send tool at all** (this session's tool list). Headless `claude -p` keeps claude.ai connectors when the tool is allow-listed
  (forge-side memory note 2026-06-05 spike, `--allowedTools mcp__claude_ai_...`). It works only while this box is logged into Kenneth's
  claude.ai account.
- **The CDP draft path** (headless Chrome, `cdp_draft_batch.py`) works but is fragile on record: Drafts page-1 = 50 rows reconcile trap,
  sick headless Chrome (`bodylen 0`), Discard-click races. Not the default for v3.
- **Proposal documents:** `os/altego/proposals`, `os/career/proposals` and `os/forge/proposals` exist. **TORQUE (auctus) has no
  proposals folder**, and where a client proposal lands is TORQUE's call. UNKNOWN until TORQUE names it. Writing into another OS's
  folder is outside ANVIL's walls, so the gateway can only hand TORQUE a brief.

## Q9. Handoff without opening seats — ANSWERED, and it changes the design (source: `bin/agents/route.py:9-17, 90-128`)
- Exit codes: `0` = seat opened (under `--dry-run`: "would open", i.e. the seat is **closed**); `3` = seat **already open**; `2` = bad
  input; `4` = RAM guard (never auto `--force`). Every call is logged to the route log.
- **Exit 3's own text says why the gateway can't finish the handoff itself:** "a running session can't be injected from outside
  Claude, so the caller (inside Claude) must deliver it with SendMessage". `server.py` is a Python process. It cannot call SendMessage.
- **So JARVIS's rule (never open a seat from a Muse item) plus route.py means: the gateway only ever writes a queued brief.** Something
  inside Claude has to pick it up: the owning seat when Kenneth has it open, or a headless runner dispatch (`bin/agents/_runner.ps1`) for
  a drafting agent. A headless run is not a seat (no `--name`, no tab), but it costs RAM too and needs the same floor.
- **Design consequence:** v3 needs a **pickup step** that doesn't exist yet. Candidates, for Kenneth/JARVIS to choose before Phase 2:
  (a) a small scheduled watcher (Class C) that sees a queued Muse item and starts ONE headless drafter run for the owning lane, gated on
  `ram-floor.json`; (b) only open seats drain the queue (`task_status` says "waiting for TORQUE seat" until Kenneth opens it). (a)
  gives the dictate -> draft round trip with no seat open. (b) is what JARVIS's constraint literally allows today.

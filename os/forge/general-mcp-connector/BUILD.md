# BUILD: general-mcp-connector (forge)

stark, 2026-11-08. This is the hardened copy of the downloaded connector at `Downloads/general-mcp-connector/general-mcp-connector/`. The download was treated as untrusted: it was read with file reads only. It was never run, imported or installed, and no interpreter ever used that folder as its cwd. Input: ultron's audit (0 P0, 2 P1, 9 P2, 3 P3), vision's pin research, and stark's app map.

**Not self-certified.** This build touches auth, secrets, Class A data and an unauthenticated cockpit, so ultron's gate decides SHIP. Nothing is installed or wired into any client.

## Decisions

- **Two profiles at launch.** `CONNECTOR_PROFILE` is read from the process environment before `secrets.env` is loaded, so a secrets file can't pick the profile. Any value other than `docs` or `apps` refuses to start.
- **App transport is `http.client`, not urllib.** The target is a fixed loopback host:port, and `http.client` has no redirect follower and no proxy lookup. Nothing has to be stripped out of an opener, as `ProxyHandler({})` + `NoRedirects` would need (P2-1). A `threading.Timer` shuts the socket down at the 20 s deadline. That bounds slow-trickled headers as well as bodies, which a per-chunk deadline check alone can't (P3-3).
- **State dir is `%LOCALAPPDATA%\jarvis\general-mcp-connector\`.** This matches muse-mcp's `jarvis\` namespace, not the audit's `%LOCALAPPDATA%\general-mcp-connector`. It holds `secrets.env`, `workspace\`, `audit.jsonl` and, once installed, `venv\`. `GENERAL_MCP_STATE` overrides it, under the same guards.
- **Model `claude-sonnet-5-5` is hardcoded** with `output_config={"effort":"low"}`, `max_tokens=4096`, timeout 45 s and `max_retries=1`. `output_config` was confirmed present in the installed anthropic 0.100.0 (`resources/messages/messages.py`). Pinned 2.6.0 is newer but was not executed.
- **Server-side refusal fallback deliberately NOT enabled.** The claude-api skill defaults Sonnet 5.5 code to `fallbacks: "default"`. That form routes a declined request to an unnamed model, which breaks Kenneth's pin-full-model-ids rule (it is a silent re-route). A `refusal` stop returns `Claude reply refused`. Kenneth can opt in later.
- **Env scrub at start.** Every `ANTHROPIC_*` except the key goes, which covers `BASE_URL`, `AUTH_TOKEN`, `PROFILE`, the federation variables and `LOG`. Every `*_PROXY` goes too. Least privilege: the apps process drops `ANTHROPIC_API_KEY`, and the docs process drops `CONNECTOR_*_TOKEN`. A registry (WinINet) proxy, which an env scrub can't remove, refuses `ask_claude`.
- **The egress-filter idea from muse-mcp applied to everything returned to the model.** Invisible and format characters are stripped first, then content matching a known credential shape (`BLOCK_RULES`: muse's set plus, since 11-10, NVIDIA, Groq, Stripe and Hugging Face) refuses the whole result, then Windows/unix home paths are redacted. There is no PII redaction: Class A going to Anthropic is permitted, and redaction would gut the tool.
- **Self `sys.path` scrub** at the top of `server.py` and `test_server.py`. A module planted beside them can't shadow the stdlib even when `-I` is forgotten (proven by a subprocess test). `-I -B` stays the documented launch.
- **No HTTP transport, so there is no default port in code.** Port 8767 is reserved in the docs and the refusal message for a future, separately gated HTTP transport. It was checked free on 2026-11-08 (`Get-NetTCPConnection -LocalPort 8767`: 0 rows). It is never 8000, 3391 or 8765.
- **Wired slots follow the app map exactly.** dealflow_os (:3002, 6 GETs), propsignal_ai (FastAPI dev port, 3 GETs), alt_ego (:3000, 4 GETs) and auctus_ops (:3001, `torque_status` only) are wired. intent_os and distressbuild stay `.invalid` placeholders. Every slot uses `token_env: ""`.
- **Deviation for ultron to rule on:** `alt_ego.native_courses_match` takes 4 string params (archetype, shadow, life_phase, category, each <=40 chars). P2-3's list of param-taking actions does not include it, but the app map wires `/match`, whose only function is those filters on a public, read-only catalog. Delete the `params` block to revert.
- **Deviation for ultron to rule on:** P2-7 verify (1) says "exactly one JSONL line" per call_app. The build writes one `start` line before the request, which is the fail-closed gate P2-7 also requires, plus one `end` line after it. The test asserts exactly that pair.

## Findings

| ID | Status | What changed | Test(s) |
| --- | --- | --- | --- |
| P1-1 | fixed (a, b, c); d is Kenneth's | (a) `validate_config` refuses any `method` other than exactly `"GET"`; the POST search action is deleted. (b) docs/apps profiles, never both. (c) Workspace text, listings, app bodies and Claude replies all come back in the `untrusted_content` envelope, and the server `instructions` say so. (d) Session wiring rule written into CONNECTOR.md. | TestProfiles, TestGetOnly, TestEnvelope |
| P1-2 | fixed | Secrets, workspace and audit log moved to the state dir outside the repo. Start is refused for: a secret-looking file beside server.py (`.env*` except `.env.example`, `secrets*`, `*.env`, `*.pem`, `*.key`); a state dir inside the folder or any git worktree; a workspace inside a git worktree. The nested `.gitignore` adds the audit's list plus `*.pem`, `*.key` and `workspace/*`. No `workspace/` ships. After the hook ran, `git ls-files` shows only the 8 source files. | TestSecretsOutsideRepo (includes a live `git check-ignore --no-index` over 14 paths, and `.env.example` staying trackable) |
| P2-1 | fixed | Config is loaded once, at import. `base_url` must be `http://<loopback>:<port>` with no path, query, fragment or userinfo, or a `.invalid` placeholder. HTTPS is dropped. `token_env` must be empty or `CONNECTOR_*_TOKEN`. `auth_variable` and every env name are gone from `list_apps`. No proxy is consulted. | TestAppsConfig |
| P2-2 | fixed | Tokens and the API key are validated at start; the message names the app or setting, never the value. Every tool returns a fixed code, and each tool body catches `Exception` and logs only `type(e).__name__`. | TestErrors |
| P2-3 | fixed | Per-action `params` schema (`max` / `int` / `enum`). No `params` means no params. Unknown keys, nested values, bools, floats, empty strings and control characters are refused before any request. The query is built in spec order. `/api/kpis`, `/api/lambo/deals`, `/api/leads`, `/api/export` and `/api/buyers` are absent. | TestParams |
| P2-4 | fixed | stdio only: any `MCP_TRANSPORT` other than `stdio` refuses before a socket exists. The HTTP paragraphs, `MCP_TRANSPORT` and `MCP_PORT` are removed from docs and `.env.example`. | TestTransport (patched `socket.socket`; grep of .py files and CONNECTOR.md) |
| P2-5 | fixed | Hardcoded model and `base_url`, no env model override, `max_tokens` 4096 with low effort. `max_tokens` or empty text returns `Claude reply truncated_or_empty`. Routing env is scrubbed. | TestClaude (fake client; plus the REAL anthropic 0.100.0 client built with an env base_url set after start: its base_url stays api.anthropic.com, and the decoy got 0 hits) |
| P2-6 | fixed; closure deferred | Exact `==` pins with wheel sha256 for mcp 2.3.0, mcp-types 2.3.0, anthropic 2.6.0 and python-dotenv 1.2.4. Install is documented only as `--require-hashes --no-deps` into the venv outside the repo. Python floor is 3.11. | TestRequirements |
| P2-7 | fixed (see deviation) | JSONL audit in the state dir, UTC timestamps. `call_app` writes start (fail-closed) and end lines; `read_workspace_file` logs path and bytes before returning (fail-closed); `ask_claude` logs prompt length, sha16 and usage tokens (fail-closed start). Prompts, payload values, contents, bodies and tokens are never logged. Nothing is written to stdout. | TestAudit |
| P2-8 | fixed | Readable suffixes are `.md`, `.txt` and `.csv` only, and SECRETISH names are refused. The workspace may not be: home, LOCALAPPDATA or any of their parents; a drive root; the server folder; the state dir (or anything in it other than `workspace\`); a dot-folder under home; or anything inside a git worktree. | TestWorkspace |
| P2-9 | fixed | Docs: Anthropic clients only, stdio only, never hosted. `mcp install` and the third-party-client paragraph are removed. The example config uses the venv python with `-I -B` and `CONNECTOR_PROFILE=apps`, and stays an example. | TestIsolation (planted `json.py` skipped under `-I` and loaded without it; planted `hashlib.py` beside server.py is never imported) |
| P3-1 | fixed | Read refuses a symlink, junction or reparse point at any path component, then re-checks the resolved path. The single read is capped with no stat-then-read. Listing uses `os.walk(followlinks=False)`, prunes linked, hidden and secret-named dirs, and is bounded at 5,000 entries and 100 results. | TestJunctionsAndCaps (real junctions via `_winapi.CreateJunction`) |
| P3-2 | fixed | 25 Claude calls per process, under a lock. | TestClaude.test_budget_caps_calls_per_process |
| P3-3 | fixed | 20 s total deadline (timer plus socket shutdown), 8 KB `read1` chunks, 100 KB cap, `RecursionError` caught, a short Content-Length body reported as `app_unreachable`, 3xx reported and never followed. | TestTimeoutsAndFailures (trickled body and headers, RST mid-body, clean short close, closed port, redirect, oversize) |

## Deferred, with reasons

- **P2-6 transitive lock.** The closure (httpx2, httpcore2, truststore, starlette, uvicorn, sse-starlette, pydantic, pyjwt[crypto], anyio, python-multipart, jsonschema, opentelemetry-api, pywin32) is not pinned. Resolving it needs pip or network, and this run allowed neither; it belongs to ultron's supply-chain review. Until then `requirements.txt` is deliberately not installable with `--no-deps`. P2-6 verify (2), the OSV re-query, is deferred for the same reason.
- **P1-1 (d) session wiring.** The rule is documented. It lives in the host client, so the connector can't enforce it. Kenneth's call after the gate.
- **anthropic 2.6.0 / mcp 2.3.0 behaviour not executed.** mcp is stubbed in every test, and tool registration is checked against the stub. The real SDK's DNS-rebinding, CORS and error-surface claims are moot under stdio-only but remain unexecuted. anthropic `base_url` precedence was executed against 0.100.0 only.
- **Key entitlement.** It is unverified that Kenneth's key can call `claude-sonnet-5-5`, because no API call was made.

## Residuals (not findings fixed here; for ultron)

- **Check-then-open race.** A local writer inside the workspace could swap a component for a junction between the checks and `open()`. Hardlinks to files outside the workspace are not reparse points and read normally. Both need write access inside the workspace, which already lets that writer copy the file in.
- **Over-blocking.** The credential rules over-block: a doc that quotes `NAME_API_KEY=<8+ chars>` or a JWT-shaped string is refused whole. OneDrive or cloud placeholder files are reparse points and are refused.
- **Proxy check.** The registry-proxy check applies to `ask_claude`. App calls use `http.client`, which has no proxy path at all.

## Verification

```powershell
py -3 -B C:\Users\lionelke\Downloads\JARVIS\os\forge\general-mcp-connector\test_server.py
```

Result on 2026-11-08 (Python 3.14.3, Windows): `Ran 96 tests in 16.119s, OK`, 0 skipped. The junction test, the real-anthropic base_url test and the `git check-ignore` test all ran.

Stubs: `mcp` is always stubbed, since it isn't installed. `python-dotenv` is stubbed because it isn't installed. anthropic: a fake client for every call path, plus the installed 0.100.0 for the one base_url test.

**Mutation check:** 31 one-line reverts of the fixes, run with `GENERAL_MCP_SERVER_PY=<mutant>` from a scratchpad script. None of it was shipped, and nothing was written to the repo. **31/31 killed.** The first pass had 2 survivors:
- Removing the home/LOCALAPPDATA workspace rule survived, because the state-dir rule overlapped it in tests. Fixed with an isolated `check_workspace` test.
- Removing the per-component junction check survived, because the post-resolve checks overlapped it. Fixed with a junction to a visible in-workspace folder, which only that check refuses.

**Other checks run:**
- `git check-ignore -v` from the repo root matched every one of `.env`, `.env.txt`, `.env.bak`, `secrets.env`, `.venv/x`, `workspace/a.md`, `audit.jsonl` and `__pycache__/x.pyc`, and `.env.example` is not ignored.
- `git ls-files os/forge/general-mcp-connector` lists only the 8 source files.
- Port 8767 was free.
- `%LOCALAPPDATA%\jarvis\general-mcp-connector` does not exist: no test touched it.

## sha256

The hashes are of the bytes on disk at write time. BUILD.md can't hash itself; its hash is reported in the run output.

```
739e923bd7d2df9753bc9871a2718a07da97d38377dbee333571b501e23c1189  .env.example
48e82766d387811f920e582896e05af5c6bcfecaf168989e3ba68a9adc8d0bc1  .gitignore
67e12057061d3c2bc4c68e5d14f6bc00da7a2869d3bcc2973c31063537f63739  claude_desktop_config.example.json
df873050d3e5c18e58663925901237e2ce8ca02ddd0b5ae7b04dcdd7b131cd1c  connector.json
7a17f280e77f520f0b059351f2224974f580c13fdc72488589ff0eab61b9b3a4  CONNECTOR.md
f3b790a8ddbf94bc5dab2f9ca379ee630087e3e99235329c84644daa74f0c567  requirements.txt
438218debc71c5207ae639a54a434537bb75e18eeb376f2c032173396541a702  server.py
7a78d19b792e2c06a08d3a174fdec51aa3354d9f5b10738fcd385469f4f031d8  test_server.py
```

## Fix pass, 2026-11-10 (ultron's gate: `os/forge/audits/2026-11-08-general-mcp-connector.md`, SHIP-WITH-FIXES)

ANVIL landed these inline, on Kenneth's go to work on the connectors ("work on them", "ok continue").
| Finding | Fix | Test |
|---|---|---|
| P1-1 wiring | `claude_desktop_config.example.json` removed; `apps.mcp.example.json` and `docs.mcp.example.json` hold one entry each and point at the installed copy. CONNECTOR.md steps 5-7 give the single-server Claude Code launch (flags checked on 2.1.322) and the observed-tool-list gate; Claude Desktop is not supported for apps | `test_example_config_uses_isolated_mode` (both files, exactly one entry, no repo path) |
| P2-1 lock | Kenneth's step: resolver-only dry run, then ANVIL writes the hashed closure (CONNECTOR.md step 2) | open |
| P2-2 install | Kenneth's step: pin-verified copy to `%LOCALAPPDATA%\jarvis\general-mcp-connector-app` (CONNECTOR.md step 5) | open |
| P3-1 workspace | `_under_appdata` (APPDATA, LOCALAPPDATA and PROGRAMDATA refused unless `<state>\workspace`); UNC refused on the raw string before resolve; nested repos skipped in listings and refused on reads. The harnesses now use `<state>/workspace` | `test_app_data_workspaces_are_refused`, `test_unc_workspace_is_refused`, `test_a_repo_nested_in_the_workspace_is_skipped` |
| P3-2 key shapes | nvidia, groq, stripe (sk/rk live/test), stripe webhook and huggingface rules; the docs now say "a known credential shape" | `test_this_boxs_provider_key_shapes_are_blocked` (samples built at runtime) |
| P3-3 TLS env | SSLKEYLOGFILE, SSL_CERT_FILE, SSL_CERT_DIR, REQUESTS_CA_BUNDLE and CURL_CA_BUNDLE scrubbed | `test_routing_env_scrubbed_at_start` (extended) |
| P3-4 loopback | `LOOPBACK` = 127.0.0.1 and ::1 only; port must be 1-65535 | `test_port_zero_is_refused`, `test_localhost_is_refused`, `test_literal_loopback_still_reaches_the_app` |
| P3-5 stdio | `mcp.run(transport="stdio")`; the keyword is still to be confirmed against the 2.3.0 source during the P2-1 pass (a wrong keyword raises at start) | `test_stdio_default_runs` asserts the explicit argument |

Tests: unit 100/100, adversarial 41/41.

Pins after the pass (sha256):
```
6c32957fb8ae780683ac01da187df7aa30ec6107a3362179f1edd8f320c56293  server.py
df873050d3e5c18e58663925901237e2ce8ca02ddd0b5ae7b04dcdd7b131cd1c  connector.json (unchanged)
2f31ef067e2ae5a514d629e8a67354114a6866ca395d3560707c6ef2d440d823  apps.mcp.example.json
0e2ff84325acd63e5d3a3111bfb4d57a4d25a355a4374c1229ae4c274414ce37  docs.mcp.example.json
f3b790a8ddbf94bc5dab2f9ca379ee630087e3e99235329c84644daa74f0c567  requirements.txt (the closure is still unlocked)
```

**Not live:** the re-gate comes after P2-1, so it can pin the locked `requirements.txt` with these files.

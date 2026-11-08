---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-08
scope: Pre-deploy (supply-chain) gate for a NEW MCP server - os/forge/general-mcp-connector/, all 10 files at HEAD 3ce79691 (working copy == HEAD), plus the GET handlers behind every wired app slot, read in source.
status: COMPLETE
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 5
vision_topics: 2
top_finding: P1-1 - CONNECTOR.md's own wiring step ("add a second entry" for the docs profile) puts both profiles in one client session. Both hosts it names also carry an exfil leg by default. That rebuilds the lethal trifecta the profile split was built to break.
---

# general-mcp-connector: MCP pre-deploy gate (2026-11-08)

## What I could not resolve

1. **Dependency facts.** The run rules allow no network calls, so I did not re-query any of this: wheel hashes, OSV advisories, maintainers, PEP 740 / trusted-publisher attestations. Vision's pin research is not on disk (the only trace of it is BUILD.md's citation). The pip cache holds no wheel for any pinned package. On this box only `anthropic 0.100.0` and `httpx 0.28.1` are installed, globally. `mcp`, `mcp-types`, `python-dotenv` and `httpx2` are not installed. So area 2 rests on two sources: Anthropic's own claude-api reference (bundled with this CLI) and what I knew up to mid-2026.
2. **`mcp 2.3.0` was never executed.** It is stubbed in every test. Three things are unverified: `MCPServer`'s constructor signature, the default transport of `run()`, and whether sync tools run on the event loop. That is why P3-5 exists.
3. **`anthropic 2.6.0` was never executed.** Only 0.100.0 was. Anthropic's reference says 2.0.0 is the first Python release that sends API version `2026-10-21`. It also says 2.x holds one credential per client, sends the key as `Authorization: Bearer`, and uses `httpx2`. It does not say 2.6.0 exists.
4. **Key entitlement.** No API call was made, so whether Kenneth's key can call `claude-sonnet-5-5` is unknown.
5. **How each client composes a session.** I did not launch a client. Two behaviours rest on reading, not on a run: Claude Desktop loading every config entry and the account's claude.ai connectors into every chat, and Claude Code flags such as `--strict-mcp-config`. This is why the P1-1 fix makes the observed tool list the gate rather than a flag.
6. **The apps' live state.** I never hit an endpoint. I read every wired handler at its repo's current working tree. That is not necessarily the commit Kenneth will run.
7. **Stark's mutation run (31/31 killed)** was not re-derived. Per the brief, I ran each test file once.

## Scope

All 10 files in `os/forge/general-mcp-connector/`:
- `server.py` (729 lines)
- `connector.json`
- `requirements.txt`
- `.gitignore`
- `.env.example`
- `claude_desktop_config.example.json`
- `CONNECTOR.md`
- `BUILD.md`
- `test_server.py`
- `test_adversarial.py`

I also read, in source, the GET handlers behind every wired slot:
- `wall-street-os/app/api/{health,companies,pipeline,rollup/heat,learn/report,learn/market}`, plus `lib/db/store.ts`, `localStore.ts`, `pgStore.ts` and `lib/auth/{requireAuth,session}.ts`;
- `Prop-Signal-AI/api/main.py`: `/healthz`, `/partners`, `/research/sources`;
- `Alt.-Ego-/server/server.js` and `routes/{native-courses,courses}.js`;
- `JARVIS/jarvis-ui/apps/web/app/api/os/route.ts` and `lib/os.ts`.

Three commands were run:
- both test files, once each;
- one probe, against a temp copy of server.py with mcp, dotenv and anthropic stubbed (`scratchpad/probe_gmc.py`, deleted with its temp dir);
- `os/health.py --json`, only to size the auctus_ops response.

The original download was not opened. No key, endpoint or client config was touched.

## Threat model

- **The content-borne injector.** Anyone who can get text into what this server returns:
  - a document Kenneth drops into the workspace;
  - web-sourced text inside the deal book. WSO `CompanyRow` carries `domainEvidenceQuote`, a quote from a crawled company website, plus signal labels taken from public registers.

  Their goal is to steer the host model into moving the deal book or workspace contents out through some other tool in the session.
- **A misbehaving or injected JARVIS agent with write access to the forge lane.** ANVIL and stark build loops write in `os/forge/`. The forge walls (`os/forge/walls.settings.json`) don't deny this folder, and the auto-commit hook commits whatever lands there. `server.py` and `connector.json` together are the whole boundary, and the documented client config runs them in place.
- **The supply chain.** The closure is roughly 30 packages, including two names that are new on PyPI (`mcp-types`; `httpx2`, which BUILD.md lists as first published 2026-05-11). All of it runs at import inside the process that holds the API key (docs profile) or reads the live book (apps profile).

Out of scope:
- A remote network attacker. There is no listener.
- Same-user malware. It already has `secrets.env`.

## Areas

| Area | Status | Result |
|---|---|---|
| 1. Re-derive every claimed fix | DONE | 11 CLOSED, 4 PARTIAL. Both deviations ACCEPTED. The tester's P3 is CONFIRMED (P3-4). See the table below. |
| 2. Dependency pins | DONE (offline) | The four top-level pins are exact, wheel-hashed and pure-Python. The closure is unlocked (P2-1). `mcp-types` provenance is unverified. `httpx2` and the anthropic 2.x line are attested by Anthropic's reference. The advisories I know of sit in HTTP transports that stdio never runs. |
| 3. Model id | DONE | `claude-sonnet-5-5` is a full id, not an alias: it is in the claude-api model table, which says ids are complete as-is with no date suffix. `output_config={"effort":"low"}` is the GA effort parameter. Leaving out `fallbacks` is right, because its `"default"` form re-routes to an unnamed model. |
| 4. Transport and auth | DONE | stdio only, with no listener in code, and no auth by design. The boundary is the client config plus the files it launches (P2-2). App calls go unauthenticated to loopback only, with no redirects, no proxy and no token. |
| 5. Reach into Class A apps | DONE | Every wired GET is read-only in its stated mode. The deal book and web-sourced text come back in the same response. No contact PII: pipeline carries counts only. |
| 6. What an injected workspace file can do | DONE | Inside this server it can only read permitted workspace files and make up to 25 `ask_claude` calls, about $1.30 of Sonnet 5.5 per process at the caps. Everything beyond that is the host's tool set (P1-1). |
| 7. Do the docs tell the truth | DONE | One P1: the wiring steps (P1-1). One overclaim about credential blocking (P3-2). Minor count drift. Everything else checked true. |
| 8. Test files, run once each | DONE | `test_server.py` 96/96 OK (35.0 s); `test_adversarial.py` 40/40 OK (38.8 s). 0 skipped, no stray files, state dir untouched. |

## 1. Claimed fixes, re-derived

| Original finding | Ruling | Re-derived from |
|---|---|---|
| P1-1 lethal trifecta | **PARTIAL** | Closed in code: (a) GET only (`validate_config`, server.py:508); (b) one profile per process (server.py:90-92 and 693-715; the profile is read before `secrets.env` loads); (c) the envelope, which is advisory by nature. Not closed: **(d) is reopened by the docs.** See new P1-1. |
| P1-2 secrets and workspace in the build folder | **CLOSED** | The state dir is in `%LOCALAPPDATA%\jarvis\general-mcp-connector` and is absent on the box. Start is refused for a secret-looking file beside server.py and for a state dir inside ROOT or any worktree. `.gitignore` is covered by the live `git check-ignore` test. `git ls-files` shows 10 tracked files, none of them secret. There is no `.git` in the home or LOCALAPPDATA chain. |
| P2-1 `token_env` and `base_url` open; config re-read | **CLOSED** | `TOKEN_ENV_RE`, loopback-http-only, config loaded once at import (test proves it). P3-4 tightens it. |
| P2-2 exception text and CRLF bearer | **CLOSED** | `TOKEN_RE` refuses CR/LF and spaces. Every tool catches `Exception` and logs only `type(e).__name__`. |
| P2-3 model picks the query; GET not read-only | **CLOSED** | Per-action specs. **Every wired handler was read:** see area 5. |
| P2-4 unauthenticated HTTP on 8000 | **CLOSED (code)** | `main()` refuses anything but stdio before a socket exists (test patches `socket.socket`). Residual: stdio still rests on the SDK's default (P3-5). Port 8000 appears only as PropSignal's *target* port, which is correct; the connector listens on nothing. |
| P2-5 env base URL and model; empty replies | **CLOSED** | Model, base_url, `max_retries=1` and a 45 s timeout are hardcoded, and `ANTHROPIC_*` is scrubbed. Stop reasons `refusal`, `max_tokens` and empty all map to fixed codes. Note, not a finding: Sonnet 5.5 runs adaptive thinking when `thinking` is omitted, and thinking shares the 4096 budget. A long prompt can therefore return `truncated_or_empty`. That fails closed, never silently. |
| P2-6 floating dependencies | **PARTIAL** | Top-level pins are `==` with hashes. The closure is unlocked. See new P2-1. |
| P2-7 no audit trail | **CLOSED** | Fail-closed start lines, verified by tests (an audit path that is a directory makes 0 requests). |
| P2-8 workspace accepts any folder | **PARTIAL** | Narrowed, but the probe shows AppData subfolders and child git repos still pass. See P3-1. |
| P2-9 docs: third-party client, auto-written config, no `-I` | **PARTIAL** | Third-party clients and `mcp install` are gone, and `-I -B` plus the self `sys.path` scrub are proven by subprocess tests. Still open: the server launches in place from an agent-writable folder (P2-2), and the documented wiring is wrong (P1-1). |
| P3-1 junctions | **CLOSED** | Real junctions were created on this box. Each one is refused at the component, in the listing, and after resolve. |
| P3-2 no spend cap | **CLOSED** | 25 calls per process, under a lock. A client restart resets it, which is acceptable. |
| P3-3 no time limit | **CLOSED** | Timer plus `shutdown`, covering trickled headers and bodies, RST, a short close and a redirect. All tested. |
| Tester: port 0 accepted | **CONFIRMED** | server.py:488 tests `port is None`, so port 0 passes. P3-4. |
| Deviation 1: `alt_ego.native_courses_match` takes 4 params | **ACCEPTED** | `routes/native-courses.js:134-149` filters the published catalog with strict `===`. No SQL, no write, no outbound call. The params never reach Neon. |
| Deviation 2: start plus end audit lines | **ACCEPTED** | The start line is the fail-closed gate P2-7 asked for. A pair per call is the right shape. |

BUILD.md's 8 sha256s all match the bytes on disk. BUILD.md has no hash for itself or for `test_adversarial.py`, which was written later.

## 2. Dependency pins

| Pin | What I can stand behind offline |
|---|---|
| `mcp==2.3.0` | Project is modelcontextprotocol/python-sdk. The advisories I know of for this SDK (as of mid-2026, not re-queried) are a FastMCP validation-error DoS, a streamable-HTTP unhandled-exception DoS, and DNS-rebinding protection off by default on HTTP servers. All three are 1.x HTTP-transport issues that stdio never reaches. |
| `mcp-types==2.3.0` | **Provenance unverified.** Neither I nor Anthropic's SDK reference knows this split-out package. Before install, confirm that the python-sdk project's trusted publisher published it. A new name in the MCP namespace is exactly where a typosquat would sit. |
| `anthropic==2.6.0` | The 2.x line is real: Anthropic's reference names 2.0.0 as the first release that sends API `2026-10-21`. This request uses none of the 2026-10-21 breaking shapes: no `temperature`/`top_p`/`top_k`, no document in an assistant turn, no citations in a user turn. Whether 2.6.0 itself exists is unverified. |
| `python-dotenv==1.2.4` | theskumar/python-dotenv. No advisory known to me. It is called with `interpolate=False`. |
| `httpx2` (transitive, unpinned) | Attested by Anthropic's SDK reference: it is the SDK's own HTTP dependency, Pydantic's maintained fork of httpx (`github.com/pydantic/httpx2`), on a 2.x version line. Not a typosquat. |

**Transitive surface.** Sources: BUILD.md's list, plus the `Requires` of the installed anthropic 0.100.0, with httpx swapped for httpx2 in 2.x. The closure is roughly 30 packages:
- **HTTP and async:** httpx2, httpcore2, h11, idna, certifi/truststore, anyio, sniffio.
- **Validation:** pydantic plus pydantic-core, jsonschema plus referencing and rpds-py.
- **Server stack:** starlette, uvicorn plus click, sse-starlette, python-multipart.
- **Auth and crypto:** pyjwt[crypto], cryptography, cffi.
- **Other:** jiter, distro, docstring-parser, typing-extensions, opentelemetry-api.
- **Windows:** pywin32.

Native-code wheels: pydantic-core, jiter, rpds-py, cryptography, cffi, pywin32. The venv BUILD documents is built by `py -3`, which is 3.14.3 here, so every native wheel must exist for cp314-win_amd64. Otherwise pin the venv to 3.12 or 3.13.

Under stdio the HTTP server stack never listens, so its request-parsing advisories (the starlette, python-multipart and h11 classes) are unreachable. But it probably still imports. That is true of the FastMCP lineage; it is unverified for 2.3.0. If it imports, its import-time code runs in-process, so it counts as supply-chain surface even though it is not attack surface.

## 4. Transport and auth

- **No listener.** stdio is the only transport. MCP stdio has no auth by design: whoever can launch the process, or write to its stdin, is the caller. That means the client config and the files it points at, so P2-2 is an auth finding.
- **App calls.** `http.client` makes one GET to a fixed loopback host and port. `token_env` is `""` on every slot. Nothing leaves the box. Redirects are reported and never followed, and no proxy path exists.
- **Target binds.**
  - WSO dev and the cockpit: both pass `-H 127.0.0.1`.
  - PropSignal's uvicorn host: not checked.
  - Alt. Ego: `app.listen(PORT)` passes no host (`server/server.js:296`), so its dev server binds every interface. This is outside this gate, because the connector doesn't widen it. It is flagged in Next pass.
- **Port squatting.** When a wired app is down, any local process (on an SHU-managed box, any local account) can bind its port and serve text. The connector sends no credential and envelopes the body. The residual is one more injection source, nothing else.

## 5. Reach into Kenneth's Class A apps

- **dealflow_os** (WSO, `:3002`, open local mode).
  - `requireAuth` is a no-op when OAuth is unset. When OAuth is set, the connector gets 401.
  - `currentWorkspaceId()` returns `primary` when auth is off. So `getStore()`'s only write, `INSERT INTO public.orgs`, which runs for a non-primary workspace on a Postgres backend, is unreachable.
  - `localStore.load()` persists only when cloning a secondary workspace.
  - `queryCompanies`, `pipeline`, `learningReport` and `getRollupHeat` don't persist.
  - **What comes back:**
    - up to 50 company rows per page: legal name, HQ street, domain, revenue and EBITDA estimates, stage, signals, and `domainEvidenceQuote` (web text);
    - pipeline with contact *counts*, not contacts. A full book can pass 100 KB, in which case the connector returns `response_too_large`;
    - the SBA FOIA market prior.

  Class A business data, no contact PII. Every pg query is a parameterized tagged template, and `parseCompanyQuery` clamps every param again.
- **propsignal_ai** (`:8000`): static catalogs, no tenant rows (`main.py:754, 924, 932`).
- **alt_ego** (`:3000`):
  - health returns booleans and the model name;
  - courses health returns scraper status and a catalog *path*, which the connector redacts;
  - the published catalog list, and `/match` (deviation 1).

  Nothing per-user. None of it reaches Neon's no-RLS boundary through a param.
- **auctus_ops** (cockpit, `:3001`, no auth):
  - `/api/os?id=` takes an enum of auctus or torque only.
  - It returns the auctus manifest (9.2 KB, no emails, no client or contact keys) plus 30-day fleet health (17.7 KB).
  - Side effect: one fixed-argv `python os/health.py --days 30 --json`, cached for 60 s. Not a write.

  The slot is sound. The allowlist really is its whole boundary, and it holds.

## 6. What an injected workspace file can make the host model do

Through this server, an injected file can make the host model:
- list up to 100 names;
- read other permitted `.md`/`.txt`/`.csv` files;
- spend up to 25 `ask_claude` calls. Each one sends a prompt of up to 20k chars to Anthropic and gets back a wrapped reply from a tool-less model.

It cannot write anything, leave the workspace (traversal, ADS, device names, junctions and 8.3 names were all tested), reach an app, or spawn anything. Through the host, it can do whatever the host session allows. That is the whole residual, and the docs currently get it wrong (P1-1).

The envelope is JSON-escaped, so document text can't close the string. It is still advice to the model, not a control.

## Findings

### P0 - fix before next deploy

None.

### P1 - fix this week (before anything is wired)

#### [P1-1] The documented wiring puts both profiles in one session, and the hosts it names carry the exfil leg by default
- **Where:** `CONNECTOR.md` lines 49-54 and 58, and `claude_desktop_config.example.json`.
- **What:** Line 53 says *"For the docs profile, add a second entry with `"CONNECTOR_PROFILE": "docs"`"*, which means a second entry in the same client config. Claude Desktop starts every `mcpServers` entry in that file and offers its tools in every chat by default. Claude Code does the same for every server in scope. So the instruction produces exactly what line 54 forbids: *"Never put the docs and apps profiles in the same session."* The session rule itself also names the wrong class, *"no send-capable connector"*. The exfil leg is any tool that publishes, shares, uploads, drafts or fetches. On this box the default sessions carry many of them. This very Claude Code session, in the JARVIS repo, holds:
  - WebFetch and Bash;
  - Gmail drafts and Drive `share_file`;
  - Notion pages and Canva uploads;
  - LinkedIn and Instagram publish;
  - Higgsfield `publish_website` and `deploy_website`.

  Claude Desktop also carries the account's claude.ai connectors and web tools.
- **Why it matters:** The profile split is P1-1(b), the fix for the original P1 trifecta, and following the docs puts it straight back together. One session would hold all three legs:
  - attacker text: a planted document, or a crawled `domainEvidenceQuote`;
  - the live deal book, via `call_app companies` and `pipeline`;
  - a publish or share tool, to move the book out.

  The only thing standing between that and the book leaving the box is the model's compliance.
- **Fix** (docs plus example files, no server code). Replace CONNECTOR.md section 5 and section 6 with:
  ```markdown
  5. **One profile per session, never a second entry.** A client config file holds exactly one of these servers.
     Claude Desktop is not supported for the apps profile: every entry in claude_desktop_config.json and the
     account's claude.ai connectors and web tools load into every chat.
     Apps profile: a dedicated Claude Code launch from an empty folder outside the repo, with a config that holds
     only this server (template: apps.mcp.example.json):
       claude --strict-mcp-config --mcp-config "$env:LOCALAPPDATA\jarvis\general-mcp-connector\apps.mcp.json" --disallowedTools "WebFetch,WebSearch,Bash"
     Docs profile: the same, with docs.mcp.json, in its own session.
  6. **The gate is the tool list you observe, not the flags.** Before the first call, run /mcp and list the
     session's tools. The only MCP tools may be list_apps, call_app and connector_status (or the three docs
     tools). If WebFetch, WebSearch, Bash, or any claude.ai or local connector that publishes, shares, uploads,
     drafts or sends appears (Gmail, Drive, Notion, Canva, LinkedIn, Instagram, Higgsfield, Calendar, M365),
     close the session. Set call_app to ask.
  ```
  Rename the example to `apps.mcp.example.json` with one entry, add `docs.mcp.example.json`, and point both at the installed copy (P2-2). Update `TestIsolation.test_example_config_uses_isolated_mode` to load both files and assert exactly one entry in each. That is stricter than today's test, not weaker. Confirm that the flags above behave on this CLI version. The tool-list check stays in either way, because it is the control.
- **Effort:** S.

### P2 - fix this month (all before wiring)

#### [P2-1] The dependency closure is unlocked and the top-level provenance isn't re-derivable
- **Where:** `requirements.txt` (BUILD.md: "closure deferred").
- **What:** Only 4 of roughly 30 packages are pinned. `--no-deps` installs a server that can't import. `mcp-types` provenance is unknown. The hashes are trust-on-first-use from a research note that isn't on disk. OSV was not re-queried.
- **Why it matters:** Every package in the closure runs at import inside the process that holds the API key and reads the live book. One unpinned or typosquatted transitive package is code execution in a Class A process.
- **Fix:** This is Kenneth's step, with network allowed for it alone, in a throwaway venv outside the repo. It is resolver-only, nothing is installed, and `--only-binary` means no sdist build runs:
  ```powershell
  py -3.13 -m venv $env:TEMP\gmc-lock
  & $env:TEMP\gmc-lock\Scripts\python.exe -m pip install --dry-run --ignore-installed --only-binary=:all: --report $env:TEMP\gmc-lock\report.json mcp==2.3.0 mcp-types==2.3.0 anthropic==2.6.0 python-dotenv==1.2.4
  ```
  Turn `report.json` (each item's `metadata.name`, `metadata.version` and `download_info.archive_info.hashes.sha256`) into `name==ver --hash=sha256:...` lines in `requirements.txt`. Then, for every line:
  - query OSV;
  - check the PyPI provenance of the wheel, and that `mcp-types` comes from modelcontextprotocol/python-sdk and `httpx2` from pydantic/httpx2;
  - confirm that cp313 (or cp314) win_amd64 wheels exist for the native packages.

  Then re-gate. TestRequirements must then assert the full set, not 4.
- **Effort:** M.

#### [P2-2] The client launches the boundary in place, from an agent-writable, auto-committed folder
- **Where:**
  - `claude_desktop_config.example.json`, with `args` pointing at `...\JARVIS\os\forge\general-mcp-connector\server.py`;
  - `server.py:129`, which reads `connector.json` from ROOT.
- **What:** `server.py` and `connector.json` together are the whole security boundary. Both live where forge build loops write, and the forge walls don't cover them. The auto-commit hook commits any edit within the turn, and nothing checks the pins at launch.
- **Why it matters:** An injected or wrong agent with Write but no Bash could edit either file:
  - Editing `connector.json` widens the allowlist to any loopback GET. Examples: the cockpit's unauthenticated GETs that write, or `/api/leads`.
  - Editing `server.py` gives code execution with Kenneth's rights the next time the client starts. In the docs profile, that process holds the API key.

  Either edit is visible in git afterwards, but nothing prevents it. The pin lines below mean nothing unless something checks them.
- **Fix:** Install a verified copy outside both the repo and the state dir. A copy *inside* the state dir refuses to start (server.py:135), so use a sibling:
  ```powershell
  $src = 'C:\Users\lionelke\Downloads\JARVIS\os\forge\general-mcp-connector'
  $app = "$env:LOCALAPPDATA\jarvis\general-mcp-connector-app"
  New-Item -ItemType Directory -Force $app | Out-Null
  $pins = @{ 'server.py' = '438218debc71c5207ae639a54a434537bb75e18eeb376f2c032173396541a702';
             'connector.json' = 'df873050d3e5c18e58663925901237e2ce8ca02ddd0b5ae7b04dcdd7b131cd1c' }
  foreach ($f in $pins.Keys) {
    Copy-Item "$src\$f" "$app\$f" -Force
    if ((Get-FileHash "$app\$f" -Algorithm SHA256).Hash.ToLower() -ne $pins[$f]) { throw "pin mismatch: $f" }
  }
  ```
  Point both example configs at `$app\server.py`. Document the rule: a change in the repo copy is not live until it has been re-gated and re-copied. Use the post-fix pins, not today's, once the P1/P3 fixes land.
- **Effort:** S.

### P3 - backlog (land with the P1/P2 pass)

#### [P3-1] Workspace rules still accept app-data folders and repos nested inside the workspace (the P2-8 residual)
- **Where:** `check_workspace` (server.py:276-287), `_walk_workspace` (322-342), `_ws_resolve` (290-310).
- **What:** Confirmed by the probe:
  - `%APPDATA%` is ACCEPTED as a workspace;
  - so is `%APPDATA%\Microsoft\Windows\PowerShell\PSReadLine`, which holds PowerShell's `.txt` command history;
  - so is `%LOCALAPPDATA%\hermes`, the agent key store. I did not list its contents.
  - A workspace that *contains* a git repo lists and reads that repo's `.csv` (probe: `nested/leads.csv` was listed and read).
  - A UNC `WORKSPACE_DIR` would make `is_dir()` open SMB to that host and send NTLM. Not probed, because that is a network call.

  All of these are operator-set, but "not inside a git worktree" only holds for the root.
- **Fix:**
  ```python
  def _under_appdata(p: Path) -> bool:
      roots = [Path(os.environ[v]).resolve() for v in ("APPDATA", "LOCALAPPDATA", "PROGRAMDATA") if os.environ.get(v)]
      return any(p.is_relative_to(r) for r in roots)
  # check_workspace: add to `bad`
           or str(ws).startswith("\\\\")                                   # UNC: SMB sends NTLM to that host
           or (_under_appdata(ws) and not ws.is_relative_to(STATE / "workspace"))
  # _walk_workspace dirnames filter: add  and not (d / n / ".git").exists()
  # _ws_resolve, after the relative check:
      for anc in resolved.parents:
          if anc == WORKSPACE:
              break
          if (anc / ".git").exists():
              raise Refused("not_permitted")
  ```
  Tradeoff: the test harness's temp workspaces sit under `%LOCALAPPDATA%\Temp`, so the harness must use `<temp state>/workspace` instead.
- **Effort:** S.

#### [P3-2] The credential block misses this box's own provider key shapes, and the docs say "any"
- **Where:** `BLOCK_RULES` (server.py:161-173), CONNECTOR.md line 10, BUILD.md line 15.
- **What:** The rules mirror `bin/revolver/lib/guard.mjs` but drop its `secret.entropy` rule. Dropping it is defensible, because UUIDs in WSO bodies would trip it. But the probe shows these all pass unblocked:
  - NVIDIA NIM keys (the Hermes fleet);
  - Groq keys;
  - Stripe live secret, restricted and webhook keys (the Auctus portal runs Stripe LIVE);
  - Hugging Face tokens.

  "Any credential-shaped content blocks the whole result" overclaims.
- **Fix:** Add these rules, plus one test per rule:
  ```python
      ("secret.nvidia", re.compile(r"\bnvapi-[A-Za-z0-9_-]{20,}")),
      ("secret.groq", re.compile(r"\bgsk_[A-Za-z0-9]{20,}")),
      ("secret.stripe", re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}")),
      ("secret.stripe_webhook", re.compile(r"\bwhsec_[A-Za-z0-9]{16,}")),
      ("secret.huggingface", re.compile(r"\bhf_[A-Za-z0-9]{20,}")),
  ```
  Reword both docs to say "a known credential shape (BLOCK_RULES)".
- **Effort:** XS.

#### [P3-3] TLS environment variables survive the scrub
- **Where:** `_scrub_env` (server.py:142-154).
- **What:** The probe confirms that `SSLKEYLOGFILE`, `SSL_CERT_FILE`, `SSL_CERT_DIR` and `REQUESTS_CA_BUNDLE` survive. They can come from the client `env` block or from `secrets.env`, which `load_dotenv` loads whole. httpx-lineage clients honour them with `trust_env`. A key-log file records the TLS session keys of the connection that carries the API key, and a swapped CA bundle allows MITM of that connection.
- **Fix:** Add `or u in {"SSLKEYLOGFILE", "SSL_CERT_FILE", "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE"}` to the first branch, and extend `test_routing_env_scrubbed_at_start` to cover them.
- **Effort:** XS.

#### [P3-4] `base_url` accepts port 0 and `localhost` (the tester's finding, confirmed)
- **Where:** server.py:65 and 488.
- **What:** `port is None` lets 0 through. `localhost` adds a resolver dependency that the shipped config, which uses 127.0.0.1 throughout, never needs.
- **Fix:** Set `LOOPBACK = frozenset({"127.0.0.1", "::1"})` and add `or not 1 <= port <= 65535` to the line-488 condition. Flip the two adversarial tests (`test_port_zero_is_accepted_...`, `test_localhost_allowlisted_...`) to assert refusal, which is stricter, and update CONNECTOR.md line 12.
- **Effort:** XS.

#### [P3-5] The stdio-only claim rests on an SDK default that was never executed
- **Where:** `main()` (server.py:722-725), with `mcp.run()` called without arguments.
- **What:** P2-4's guarantee depends on `MCPServer.run()` defaulting to stdio in mcp 2.3.0, which was stubbed everywhere.
- **Fix:** Call `mcp.run(transport="stdio")`, after confirming the keyword against the installed 2.3.0 source during the P2-1 pass. A wrong keyword raises at start, so it fails closed. Update `test_stdio_default_runs` to assert the explicit argument.
- **Effort:** XS.

## 7. Docs truth, the rest

These claims checked true:
- GET only, enforced at start;
- loopback only;
- config read once;
- param allowlists;
- token naming;
- fixed error codes;
- stdio refusal;
- the state-dir location and the start refusals;
- the suffixes and caps;
- model, effort, timeout, retries and budget;
- the registry-proxy refusal;
- no silent fallback;
- the app-call bounds;
- the audit-log contents;
- the not-wired list.

Minor drift, with no security weight, to fix in the same pass:
- BUILD.md says `git ls-files` shows 8 files. It shows 10.
- BUILD.md's hash table lacks BUILD.md and `test_adversarial.py`.
- CONNECTOR.md's Tests section omits `test_adversarial.py`.
- "A listing walks at most 5,000 entries" is only checked between directories, so a single flat directory is enumerated whole.

## Evidence

- `py -3 -B .../test_server.py`: `Ran 96 tests in 35.046s OK`. `py -3 -B .../test_adversarial.py`: `Ran 40 tests in 38.753s OK`. Both ran from the scratchpad, 0 skipped, so the real-junction, real-anthropic-0.100.0 and `git check-ignore` tests all ran.
- After the runs:
  - no `__pycache__` or `workspace/` in the build folder;
  - `git status` clean for the folder;
  - `%LOCALAPPDATA%\jarvis\general-mcp-connector` absent.
- Probe (`py -3 -I -B`, temp copy, stubs, booleans only):
  - a nested-git CSV was listed and read;
  - 4 of 4 TLS variables survived;
  - %APPDATA%, PSReadLine and hermes were ACCEPTED as workspaces;
  - NVIDIA, Groq, Stripe (3 shapes) and Hugging Face were not blocked;
  - cleanup succeeded.
- Hashes recomputed from disk: all 8 of BUILD.md's match. The working copy equals HEAD `3ce79691`.

## Not checked

- Everything under "What I could not resolve".
- PropSignal's uvicorn bind host.
- Whether `%LOCALAPPDATA%\hermes` holds `.md`/`.txt`/`.csv` files. I deliberately did not list it.
- The original download. Out of scope, and never opened.
- Ledger (Wire 3) and Slack escalation (step 8) were deferred, because this run permits exactly one repo file and no sends. Parent: append these lines to `areas/learning/security-ledger.md` under `## Open risks`, and escalate P1 if the bus is in scope:
  - `- 2026-11-08 | jarvis (os/forge/general-mcp-connector) | MCP profile isolation undone by client wiring docs (two entries = one session; default hosts carry publish/share/fetch tools) | open | P1-1; fix CONNECTOR.md 5-6 + one-entry example files + observed-tool-list gate`
  - `- 2026-11-08 | jarvis (os/forge/general-mcp-connector) | unlocked transitive closure, mcp-types provenance unverified | open | P2-1; resolver-only lock with hashes + OSV + provenance, then re-gate`
  - `- 2026-11-08 | jarvis (os/forge/general-mcp-connector) | client launches boundary files in place from agent-writable auto-committed folder | open | P2-2; install a hash-verified copy to %LOCALAPPDATA%\jarvis\general-mcp-connector-app`

## For Vision (knowledge-gap topics)

- MCP isolation is a property of the client session, not the server: how Claude Code and Claude Desktop combine tools from several config entries and account-level connectors, and how to launch a single-server session and prove its tool list.  [ultron jarvis 2026-11-08 P1]
- Running in place versus installing a pinned copy, for agent-built tools: the integrity of code a client launches from an agent-writable, auto-committed repo, and where hash pins actually get checked.  [ultron jarvis 2026-11-08 P2]

## Next pass

1. **The re-gate.** It covers four things:
   - the locked `requirements.txt` (P2-1), with OSV and provenance per line;
   - the P1-1, P2-2 and P3 diffs, with new pins;
   - one real launch of the apps profile under the documented recipe, with its observed tool list pasted into the brief;
   - `mcp 2.3.0`'s `run()` signature, read from the installed wheel.
2. **A separate Alt. Ego dev-surface pass.** `server/server.js:296` binds every interface. While the backend runs on campus Wi-Fi, every route is reachable from the LAN, including auth and the admin-token routes. Also check whether Windows Firewall allowed node.exe on public networks.

## Pins

Paths are relative to `os/forge/general-mcp-connector/`. Each sha256 was computed by ultron from disk on 2026-11-08, at HEAD 3ce79691 with the working copy equal to HEAD. These pins cover today's bytes. The fixes above change server.py, connector.json's consumers, the docs and the tests, so wiring needs the re-gate's new pins, not these.

**SHIP-WITH-FIXES.** Wire nothing on this verdict. It becomes SHIP after these steps, in order:
1. Land P1-1, P2-2 and P3-1 through P3-5.
2. Lock the closure (P2-1).
3. Re-gate the lock and the new bytes.
4. Install the hash-verified copy outside the repo.
5. Run the observed-tool-list check in a dedicated session.

general-connector-pin: .env.example 739e923bd7d2df9753bc9871a2718a07da97d38377dbee333571b501e23c1189
general-connector-pin: .gitignore 48e82766d387811f920e582896e05af5c6bcfecaf168989e3ba68a9adc8d0bc1
general-connector-pin: BUILD.md 5f58409642c54bc49f46cadc1e3ffd316a77ce3ecc0a4a96b749ceff9becd6a6
general-connector-pin: CONNECTOR.md 7a17f280e77f520f0b059351f2224974f580c13fdc72488589ff0eab61b9b3a4
general-connector-pin: claude_desktop_config.example.json 67e12057061d3c2bc4c68e5d14f6bc00da7a2869d3bcc2973c31063537f63739
general-connector-pin: connector.json df873050d3e5c18e58663925901237e2ce8ca02ddd0b5ae7b04dcdd7b131cd1c
general-connector-pin: requirements.txt f3b790a8ddbf94bc5dab2f9ca379ee630087e3e99235329c84644daa74f0c567
general-connector-pin: server.py 438218debc71c5207ae639a54a434537bb75e18eeb376f2c032173396541a702
general-connector-pin: test_adversarial.py 4bb408aa10dfc1831941af154a51cb9884c6df5d314740a4c14ceaa9bd9cf921
general-connector-pin: test_server.py 7a78d19b792e2c06a08d3a174fdec51aa3354d9f5b10738fcd385469f4f031d8
general-connector-verdict: SHIP-WITH-FIXES

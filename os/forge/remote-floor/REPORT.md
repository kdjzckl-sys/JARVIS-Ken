# Remote-channel capability floor: build report

**Build:** ANVIL, 2026-10-21, on Kenneth's instruction ("fix jarvis' restriction"). **Gate:** ultron, os/forge/audits/2026-10-21-remote-floor-and-shu.md (SHIP-WITH-FIXES on the first build 620c7d35; this is the fix pass for F1-F5 + P3-1, plus probe_live.py).
**State:** STAGED. jarvis-voice is unmodified; apply.py has only been dry-run against it.

## What the floor does (any channel other than "voice"/"text" is remote: fail closed)
- **Dispatch (F1):** claude engine only. An availability allowlist `--tools Read,Grep,Glob,WebSearch --strict-mcp-config` (exactly 4 built-ins, 0 MCP servers), then `--allowedTools "Read Grep Glob WebSearch"`, then a 54-rule deny list as a second wall: Bash, PowerShell, WebFetch, Write/Edit, SendMessage/ListAgents/RemoteTrigger/Cron/Skill/Workflow, Read denies on secret paths, and server-level MCP denies. dispatch_claude refuses a deny list without --tools; dispatch_async forwards both and refuses them on a non-claude engine. The @handoff re-dispatch keeps the original channel.
- **app_query (F2), every channel:** `--tools ToolSearch --permission-mode dontAsk` plus a deny list. Remote: calendar and Spotify only (no mail, no files). `remote` defaults to True.
- **Captures (F3):** remote text goes to `inbox/remote-captures.md`, one JSON-quoted line marked untrusted, and is never routed. inbox.md and area state are untouched.
- **F4:** no unrequested morning brief on a remote reply; an open voice converse session doesn't swallow a remote message.
- **Local-only remotely:** goal create/assign/run/remove, pull_up, and shell (already voice-only).
- **Hygiene (P3-1):** remote text is never logged, put on the status bus or in dispatch/handoff events (lengths only). Remote dispatch briefs/state lines are marked "untrusted input" with the task JSON-quoted, so chiefs reading them don't take them as instructions (new, beyond the audit).
- **main.py:** `_pop_teams_secrets(cfg)` removes the four Teams env vars whenever Teams is disabled.
- **SMS/email** were calling the orchestrator as "text" (the local name); they are renamed "sms"/"email".

## Verification
- Tests: `(cd os/forge/remote-floor && ../../../jarvis-voice/.venv/Scripts/python.exe -I -B -m unittest discover -s tests)`. **35 OK.** The suite applies the floor AND then the staged Teams front door into a temp copy, in the real install order, and imports the patched package. Every process launcher is stubbed; repo writes are redirected to temp dirs.
- Mutation pass (scratchpad mutate_floor.py, temp copies): **34/34 killed**. This includes all 14 survivors from ultron's pass (forward of extra_disallowed, sms/email names, main.py pop, inbound log, comma refusal, 8 single-rule deny drops covered by snapshot equality) and the new F1-F4/P3-1 checks.
- The Teams interlock (`remote_floor_present`, stark's F6) returns True against this floor (integration test).
- Real-tree dry-run: every hunk matches once and the patched files compile (6 files, no BOM, CRLF kept).
- `probe_live.py` is NOT run (it needs the installed code). Its capture and argv swap are unit-tested against the patched package.

## Pins (sha256)
| File | sha256 |
|---|---|
| MANIFEST.sha256 | 0c3a78a2f86f84d9cb1833c705d47c16410c9dfec7753e3d0067571a324c911d |
| apply.py (not in manifest) | d52a794ff24322dc47b28b7429982c849d717dd849c201f1bb48b26fa8380d74 |
| probe_live.py | 0e94a04b401a77787239098ef8e708e5ac4d76275274da43d734101e0e2d4aea |
| tests/test_remote_floor.py | f030363cc6a3710710e78e2b2282602a647b46f06b59a866ac076133935184a7 |

## Re-verify follow-up (ultron RV-1..RV-4, 2026-10-21; floor + Teams = SHIP)
- RV-1: probe_live now uses a neutral prompt plus a control file. PASS requires the control file read AND an observed denied Read of the canary .env. If the deny was never exercised, the result is INCONCLUSIVE (exit 2).
- RV-2: a new HandleThreading class enters only through handle(channel="teams") and covers keyword dispatch, keyword capture, keyword app_query, fallback capture, LLM app_query, LLM dispatch and degraded capture, plus capture truncation. probe_live also captures via handle() now, so it proves the route as well as the leaf.
- RV-3: probe model pinned to `claude-haiku-4-5-20251001`.
- RV-4: the capture is quiet (jarvis_voice logger and thread excepthook silenced), and EVENT_BUS_URL points at a dead port before import.
- Tests: 38 OK. Mutation pass: **42/42 killed**, which adds the 6 handle()-threading survivors plus directed/LLM capture sites and truncation.
- **probe_live.py sha256: 534fd87184acce07eb04181103ec319b292f2fc8662798bc0d334eaaadede7f2** (needs ultron's re-pin). tests/test_remote_floor.py: d16003e0388cb8c3be445ff185cf5c201249afbe3d7a110e625643f8abf97606. MANIFEST and apply.py are unchanged (0c3a78a2 / d52a794f).

## Install order (after ultron's re-verify SHIP)
1. `python -I -B os/forge/remote-floor/apply.py` (dry-run), then `--apply`.
2. `python -I -B os/forge/teams-front-door/apply.py` (dry-run), then `--apply`.
3. Restart JarvisVoice.
4. `jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\remote-floor\probe_live.py` and expect `PASS` before Funnel.

## Open for ultron
- probe_live pins `claude-haiku-4-5` and caps each run at $0.30.
- `inbox/remote-captures.md` is a new file under the kernel's inbox/ folder. It is written by the daemon, not by ANVIL, and nothing routes it. /morning may count it.
- The pre-existing exposure ultron named stays open and is out of scope: the inbox loop (Haiku, bypassPermissions, Bash) reads inbox.md.

---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-07
scope: Muse bridge v3 fourth gate - git diff 5106288b -- os/forge/muse-mcp/server.py (+119/-21), plus the DRAIN.md change and the README drafter paragraph. Rulings on gate-3 P3s G3-1, G3-2, G3-3 and ANVIL's three questions.
status: COMPLETE
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: G3-1, G3-2 and G3-3 are CLOSED. New, top G4-2 (P3), verified on the real child: for its turn the tool-less drafter is a registered "interactive" peer with a live messaging pipe that any other session on the box can address. Nothing else is new and open above P3.
---

# Muse bridge v3: gate 4 (2026-11-07)

## What I could not resolve
1. **What a peer message does to a `-p` turn in flight (G4-2).** It could be injected into the turn, queued as a second
   turn (which `num_turns != 1` refuses), or dropped. I also don't know what `notify_idle` and `artifact_yield` carry. I
   didn't send a message to find out (walls: nothing sends). The severity assumes the worst of these: a message can steer
   that one draft.
2. **The drafter pipe's DACL.** Reading it means opening a handle, and that is a connection, so I didn't. A pipe created
   without explicit security gives write access to the creator, SYSTEM and Admins. A key file per session sits beside it
   in `~/.claude/sessions/`. So writers are same-user, which matches the threat model, but it isn't read from the object.
3. **One unit test failed under load:** the trickle deadline test, which this diff doesn't touch (Evidence). The brief
   allows one run, so I didn't re-run it.
4. **e2e (43/43) and mutants (93/93)** are ANVIL's evidence. I didn't run them, per the brief, and no ruling rests on
   them. The rulings rest on the code read, the unit run and 6 real-child probes, 3 of them with a model turn.
5. **The CLI after today.** `versions/` already holds 2.1.316, .318 and .319, so it moves weekly. That is now attested on
   every run (G3-1), which is the point. Hooks still aren't visible in the init (see the G3-1 ruling).
6. **Unchanged from gate 3:**
   - the live state;
   - Muse's real transport;
   - Meta's training opt-out;
   - TORQUE's store (still inert);
   - `default_seat_probe` for `prism`, `ballast` and `anvil`.

## Pins (recomputed from disk)

| File | sha256 (computed by ultron, 2026-11-07) | Matches brief |
|---|---|---|
| `os/forge/muse-mcp/server.py` (2233 lines) | `2ea683a53f8fd7bc28dd56350f3bfefa5f806ca5e949011c872f8513c538e585` | yes |
| `os/forge/muse-mcp/scope.json` | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` | yes |
| `os/forge/command-channel/src/command_channel/stepup.py` | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` | yes |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` | yes |
| `os/forge/muse-mcp/drafter-prompt.md` | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` | yes |
| `os/forge/muse-mcp/test_server.py` (evidence) | `164a6c0e8b85fd89291cab873098beff3fc6caeab917befdfd9e2d8f41143943` | yes |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `5fb6bb5c8416c6f1f5ba6e90a43bfcd62f10b4240f21de8e5c1b1e5e37cc0e8f` | yes |
| `os/forge/muse-mcp/mutants.py` (evidence) | `f694ff0fd1a6a60ac78a18236fbfba86065826ea31ecbc1ce72dc21bd046cc98` | yes |
| `os/forge/muse-mcp/DRAIN.md` (reviewed, not pinned) | `819a4cdeb9a23c5ff73cab6bb76dd9d3e1a77c9896fd88c774aa71784529a59e` | yes (FIXPASS) |
| `os/forge/muse-mcp/README.md` (reviewed, not pinned) | `a5e345b145c47fc6eb60b559292abac7c3f9d23774df6790b1fab7d720f92757` | n/a |

- Base: `git show 5106288b:os/forge/muse-mcp/server.py | sha256sum` = `c3fb02f1...10e1`, my gate-3 bytes. Confirmed.
- HEAD `f540c88c` holds `2ea683a5...e585`, and the working copy of server.py is unmodified. Diff: +119 / -21.
  Confirmed.

## Rulings

| Item | Ruling | Severity if open | Notes |
|---|---|---|---|
| G3-1 | CLOSED | | All of my specified fix is there, plus a stricter version. **(1) Flags:** `run_drafter` `:940-942` adds `--safe-mode`, `--permission-mode dontAsk` and `--output-format stream-json --verbose`. dontAsk was proven on the real child first: its init shows `permissionMode: "dontAsk"`. **(2) Attestation:** `_init_problem` `:848-863` refuses on any of: `tools != []`, `mcp_servers != []`, a missing or non-list `plugins`, any plugin without `path == "builtin"` AND a source ending `@builtin`, or `permissionMode != "dontAsk"`. A missing key fails closed every time. My spec asked only for the source suffix, so this is stricter. **(3) Result checks:** `num_turns`, `is_error` and `result` come from the `result` event (`:908-924`). A non-zero exit, no result, a non-JSON line or a second init also refuse. **(4) Per run:** the attestation runs on every run, since `_drain_child` is the only reader. **(5) Proof:** the 7 bad-init cases are killed after exactly 1 event (`test_a_child_whose_init_is_not_isolated_is_killed_at_once`), and they pass in my run. On the real child, `server.run_drafter` ran end to end twice on fictional briefs. Its init passed `_init_problem` with: `tools: []`, `mcp_servers: []`, `permissionMode: "dontAsk"`, `model: "claude-sonnet-5"`, `apiKeySource: "none"`, `output_style: "default"`, `memory_paths` absent, and four `@builtin` plugins. **Residual:** hooks never appear in the init. Two flags disable them independently (`--safe-mode` and `--setting-sources ""`). The builtin-only plugin list is evidence that user settings weren't loaded, but it is a proxy, not proof. **Optional tightening, all true on the real child today:** also refuse unless `model == DRAFTER_MODEL`, `"memory_paths" not in ev` (the one init field showing `--safe-mode` took effect; gate 3 saw it present without the flag), `output_style == "default"` and `apiKeySource == "none"`. |
| G3-2 | CLOSED | | `_record` `:1399-1401` runs `clean_text(text, None)` and then re-applies `RECORD_MAX` to the cleaned length. That is my spec exactly. Tests pass in my run: tag characters, a forged `END_CONTACT_RECORD` and a forged `MUSE_RELAYED_TEXT` all reach the fake drafter neutralized, and U+FDFA x1200 (3.6 KB on disk) is refused after NFKC. **Placement is right.** The drafter sees the cleaned record, so the TO allowlist has to come from those same bytes. If addresses came from the raw bytes, the drafter would see one string while the allowlist held another. Example: a ZWSP inside `bob@x.com` + ZWSP + `evil.net` shows as `bob@x.comevil.net` but extracts raw as `bob@x.com`. A correct copy of what it sees would then fail, and an address it can't see would pass. NFKC folds fullwidth and ligature forms (`ﬁ`, `＠`) to what a reader sees. **Can cleaning strip a real address?** Only one whose local part contains a fence keyword (`contact_record`, `muse_relayed_text`, `muse_relayed_fields`, any case). It becomes `[fence-marker-removed]@...`, is no longer extracted, and a draft to it fails closed. The replacement's `[`, `]` and `-` can't join tokens into a new address. Unchanged by this diff: every address in the record, including web-sourced fields, is an allowed recipient. That is bounded by Kenneth reading TO before he approves. |
| G3-3 | CLOSED | | `cmd_queue` `:2175-2186` runs `audit_gate(scope_path(), proposal_store_path())` for every verb before a `Channel` exists, and on refusal exits 3 to stderr. The store loads from the exact path it pinned (`:2188`), which also closes a re-resolve gap: `load_proposal_store()` used to re-read the env. **Placement is right.** `--help` and a bad verb end in argparse before any channel code or relayed text. Exit 3 is distinct from per-verb refusals (exit 2), and that is what DRAIN.md's "stop, not retry" rule keys on. **Test** (`test_the_queue_runs_only_audited_bytes`) passes in my run. It runs a real subprocess in a copied code tree. With no audit, `list`, `draft`, `done` and `release` all exit 3. SHIP-WITH-FIXES exits 3. SHIP exits 0. An edited `drafter-prompt.md` exits 3 again. **Residual:** a writer could swap bytes between the hash and the read. `drafter-prompt.md` is re-read at draft time inside the same short process, an accident window of seconds. A same-user writer is outside the model. Optional: hash the prompt bytes you actually read. |
| New issues | 3 P3 | P3 | G4-1, G4-2 and G4-3 below. None is P0, P1 or P2. |

## ANVIL's questions

1. **The early kill is sound. Keep it; don't fall back.**
   - **Strictly stronger.** Every refusal from my after-exit design still runs, unchanged, after the loop. On top of
     that it stops the child about a second before any model output. Measured on the real child: init at 2.33 s, first
     `assistant` at 3.37 s, so 1.04 s, which matches ANVIL's figure.
   - **No deadlock.** stdin has its own writer thread and stderr is DEVNULL, so only stdout is read. A refused init
     raises out of the read loop, and `run_drafter`'s `finally` kills, waits and closes before the temp cwd goes. The
     180 s timer covers a hang. EOF ends the loop.
   - **No path reads the reply before the init is attested.** The first event must set `init` or raise, and `j` is
     returned only after the loop and every check.
   - **The kill hits the real process on this box.**
     - `.local\bin\claude.exe` is the full 328.8 MB binary, the same size as `versions/2.1.319`, not a launcher.
     - A held child had no descendants and was GONE after `kill()`, with its temp cwd removed.
     - A polled real turn created no child processes.
   - **Caveat (a): the brief is already inside the child before the init exists.**
     - CLI 2.1.319 emits no init until it has the prompt.
     - With text input it waits 3 s for stdin, then exits with "Input must be provided".
     - With `--input-format stream-json` it emits nothing for 30 s without a user message.
     - So the early kill stops the reply and any tool use. It can't stop a loaded plugin or hook from seeing the
       brief, and attesting before the prompt is fed isn't possible on this CLI.
     - "Killed before it can use it" (FIXPASS) is right for tools. "Killed before it replies" (README, DRAIN) is right.
   - **Caveat (b): the kill target is right only because `which("claude")` returns the native .exe,** and nothing in
     code enforces that. That is G4-1.
2. **A finding, P3 (G4-2), not a note.**
   - **Verified with the exact production argv:**
     - the drafter writes `~/.claude/sessions/<pid>.json` as `kind: "interactive"`;
     - its name is derived from its temp cwd (`muse-drafter-<rand>-NN`);
     - it advertises `peerProtocol: 1` and `peerFeatures: ["notify_idle", "artifact_yield"]`;
     - it writes a per-session key file;
     - its pipe `\\.\pipe\LOCAL\cc-msg-<hex>` is live from init through result (`WaitNamedPipeW`, no connect).
   - Another session on the box can address it mid-turn. `child_env()` strips the child-session and messaging env, so
     the drafter registers as a standalone peer, like any seat.
   - **Why not a note:** the pin gate excludes a deliberate same-user file editor. This writer is any fleet session that
     holds SendMessage, and the docs call the child bare.
   - **Why not P2:** a session that would do this is already steered. A steered same-user session can read the queued
     relayed text straight from the state dir. What the peer path adds is steering of one draft, which is TO-bounded,
     tool-less, parsed, and read in full by Kenneth before he approves.
   - **No supported off switch.** `--help` has no peer or messaging flag, and `CLAUDE_CODE_CHILD_SESSION=1` alone still
     registers (tested).
3. **Yes. Refuse `draft`, `release` and `staged` while `KILL` exists; keep `list`, `done` and `fail` (G4-3, P3).**
   - A kill switch exists so that one action stops everything.
   - Under `KILL` today, `release` still hands a seat approved bytes for Gmail `create_draft`, and `draft` still feeds
     queued relayed text to the model.
   - Nothing sends, because Kenneth sends from Gmail. So P3.

## Findings

### [G4-1] P3: the drafter's kill target and argv handling assume a native `claude.exe` that the code never checks
- **Where:** `run_drafter` `:934` `exe = shutil.which("claude")`, used as is.
- **Class:** an unenforced convention under a security assumption, and binary resolution through a user-writable PATH.
- **What:**
  - The early kill (`proc.kill()`) and the guarantee that cmd.exe never parses argv both hold only if `exe` is the
    native binary. ANVIL checked that by hand.
  - On this box `%APPDATA%\npm` (PATH 18) comes before `%USERPROFILE%\.local\bin` (PATH 19), and WindowsApps (14) before
    both.
  - A global npm install of the CLI drops `claude.cmd` into the npm dir, and `which()` would then return the shim.
- **Why it matters:** with a shim, `kill()` terminates `cmd.exe` and the real CLI runs on as its child. cmd.exe also
  re-parses argv, and that includes the pinned system prompt (a multi-line argument).
  - The attestation still refuses a bad init, and dontAsk plus no settings still bound any tool.
  - But "killed before it can use it" no longer holds, and the turn finishes in an orphan.
  - Python 3.14.3's `which()` does not search the cwd: tested, a dummy `claude.cmd` in the cwd was not chosen. So PATH
    order is the vector, not cwd planting.
- **Fix:**
  ```python
      exe = shutil.which("claude")
      if not exe:
          raise ChannelError("the drafter is unavailable (the claude CLI is not on PATH)")
      if Path(exe).suffix.lower() != ".exe":
          raise ChannelError("the drafter is unavailable (the claude on PATH is not the native executable); refused")
  ```
  Optional: kill the tree in the `finally` (`taskkill /T /F /PID <pid>` or a Job Object), so a future helper process
  can't outlive the parent.
- **Verify:** with `shutil.which` patched to return `C:\x\claude.cmd`, `run_drafter` raises and `Popen` is never called.
  A mutant that drops the check fails that test.
- **Effort:** XS.

### [G4-2] P3: for its turn, the tool-less drafter is a registered interactive peer with a live inbound pipe
- **Where:** `run_drafter` `:940-945` (the argv and `child_env()`). `_drain_child` `:891-909` ignores every event between
  the init and `result`. README "Draining" and DRAIN.md "The rule that matters" ("no settings ... a child that isn't bare
  is killed").
- **Class:** ambient IPC that sits outside a flag-based sandbox and an attestation that only allowlists some fields. The
  init reported `messaging_socket_path` at gate 3 too, and I didn't chase it then.
- **What:** verified on the real child with the production argv; see Q2 for the facts. The drafter holds the relayed text
  and one contact record. Any same-user process holding the key file can address it, and that includes every Claude
  session in the fleet through SendMessage.
- **Why it matters:**
  - A fleet session steered by injected content (an email triage or web research seat) could message a
    `muse-drafter-*` peer during its 2-4 s life and steer that draft.
  - Bounds: no tools; TO limited to the record's addresses; the reply is parsed and stripped; Kenneth reads all of it
    in Muse before approving.
  - A steered session gains no new read path, because it can already read the state dir.
  - No reply path is advertised: the drafter has no SendMessage tool, and `peerFeatures` is `notify_idle` and
    `artifact_yield` only.
- **Fix (partial today, full when the CLI allows):**
  ```python
  _CHILD_EVENTS = ("assistant", "rate_limit_event", "result")   # what the real child emits after init (11-07, 2.1.319)
  ...
              elif is_init:
                  raise ChannelError("the drafter's child started a second session; refused")
              elif ev.get("type") not in _CHILD_EVENTS:
                  raise ChannelError("the drafter's child emitted an unexpected event; refused")
              elif ev.get("type") == "assistant" and any(
                      isinstance(b, dict) and b.get("type") == "tool_use"
                      for b in ((ev.get("message") or {}).get("content") or [])):
                  raise ChannelError("the drafter's child tried to use a tool; refused")
              elif ev.get("type") == "result":
                  j = ev
  ```
  - This fails closed on anything that surfaces in the stream: an injected `user` turn, a `system` notification, or a
    tool call, which is refused on sight rather than after the fact.
  - It can't catch a message folded silently into the turn.
  - Benign new event types (an `api_retry`, say) will refuse until they are added by name in a re-gate. That is the
    same trade-off as "first event", and the right one.
  - Docs: in README and DRAIN.md, say the child is still a registered peer for its few seconds, and drop "bare".
  - When the CLI ships a supported way to keep a `-p` child off the peer registry, use it and add
    `ev.get("messaging_socket_path") in (None, "")` to `_init_problem`.
- **Verify:** FakeChild scripts `[GOOD_INIT, {"type": "user"}, CHILD_RESULT]`,
  `[GOOD_INIT, {"type": "system", "subtype": "notification"}, CHILD_RESULT]` and an `assistant` event with a `tool_use`
  block are each refused and killed after 2 events. A real-child run still passes. Observed event types today: `init`,
  `assistant`, `rate_limit_event`, `result`. That is my timeline, and ANVIL's 4-event measurement matches.
- **Effort:** XS for the allowlist and docs. The full fix waits on the CLI.

### [G4-3] P3: the kill switch doesn't stop the seat side
- **Where:** `killed()` is checked only in the HTTP handler (`:1826`) and in `cmd_check`. `cmd_queue` `:2149-2206`
  never checks it.
- **Class:** a kill switch whose scope is narrower than its meaning.
- **What:** under `KILL`:
  - `queue draft` still sends queued relayed text to the model;
  - `queue release` still prints approved bytes for a seat to put into Gmail `create_draft`;
  - `queue staged` still records them.
- **Why it matters:**
  - Kenneth hits `KILL` when he suspects the channel: hostile relayed tasks, or an approval he didn't make.
  - Both are cases where staging should stop as well.
  - Nothing sends, because the send is his, from Gmail.
- **Fix:** in `cmd_queue`, right after the audit gate clears:
  ```python
      if killed() and a.sub in ("draft", "release", "staged"):
          print("REFUSED: the kill switch is on. Nothing drafts or stages until Kenneth runs unkill.", file=sys.stderr)
          return 3
  ```
  DRAIN.md: make it three refusals that mean stop.
- **Verify:**
  - With `KILL` in the state dir, `queue draft` and `queue release` exit 3, and the fake drafter is never called.
  - `queue list` and `queue fail` still work.
  - `unkill`, and `draft` works again.
- **Effort:** XS.

## Observations (not counted)
- **The 3 s stdin wait.** The CLI proceeds without stdin after 3 s, then exits "Input must be provided". On a paging
  box, a writer thread that starts late gets a refusal ("exited with an error"), and the seat retries later. That is
  fail closed, an availability cost only.
- **A killed drafter leaves stale peer files.** `TerminateProcess` runs no cleanup, so `~/.claude/sessions/<pid>.json`
  and its `.key` stay behind (seen on both of my probe kills). In production that happens only on a refused init or a
  timeout. The leftover shows up as a phantom interactive peer until the CLI prunes it. `route.py` matches on `agent`,
  which these entries lack, so routing isn't confused.
- **Slow shutdown.** In one turn the child was still alive 17 s after `result`, with its session file already removed,
  so it was shutting down. Another turn exited within a second. `_drain_child` waits for EOF, so a slow shutdown costs
  latency up to the 180 s timer, then fails closed.
- **Store exception handling.** If a store module raises something other than ChannelError or OSError at exec,
  `cmd_queue` prints a traceback. That carries no relayed text. `cmd_serve` catches `Exception`. Align them when the
  store lands; it is inert today.
- **No ratification check in `queue`.** `queue` doesn't check ratification and `serve` does. Nothing queues without
  `serve`.
- **No tree kill.** `run_drafter` kills one process, not a tree. No descendants exist today (polled). The optional
  tree kill in G4-1 covers a future helper.
- **Fleet-wide peers.** Every `claude -p` child spawned with a scrubbed env registers as an interactive peer, not just
  the drafter. That is outside this scope; see Next pass.

## Evidence run log
- **Unit suite, run once** (`python.exe -I -B os/forge/muse-mcp/test_server.py`, with `LOCALAPPDATA`, `MUSE_MCP_STATE`
  and `JARVIS_TEAMS_TOTP_STATE` all in scratch and the seed unset; 3.69 GB free at start): **119 run, 118 pass, 1 FAIL,
  56.7 s.** The failure is `TestHardening.test_trickling_client_is_cut_by_the_total_deadline`, at line 474 only:
  - It passed the cut assertions (the trickler was cut in under 5 s, line 467) and the slot came back (ping 200, line
    469). What failed is that the reaper's `connection deadline` audit line didn't land within 3 s. The log holds the
    handler's `connection error / BrokenPipeError` line, written after the reaper's shutdown, and the ping.
  - Neither the test nor `CappedServer._reap` is in this diff (`git diff 5106288b` touches neither). The pre-auth rate
    limiter is per-Gateway, so 2 lines can't hit its cap of 10. TEST-v3.md §1 records this exact flake class: the
    reaper's line lands late on a paging box.
  - Ruled a load flake in unchanged code, with its security assertions passing. All the new G3-1, G3-2 and G3-3 tests
    passed. ANVIL's 119/119 is the clean run. I didn't re-run it, since the brief allows one run.
- **Real-child probes.**
  - **Setup:** my own script in scratch (`scratchpad/gate4/probe/g4probe.py`) imports server.py by path. The state, the
    step-up state and the cwd were all in scratch. Fictional prompts only. **3 model turns, about $0.006.** I read
    ANVIL's `probe_safe_stream.py` in full but didn't run it; mine drives `server.run_drafter` itself.
  - **which:** with a dummy `claude.cmd` in the cwd (never executed), `which()` returned
    `C:\Users\lionelke\.local\bin\claude.EXE`. `Get-Command claude -All` lists only that one. PowerShell PATH order:
    WindowsApps 14, `%APPDATA%\npm` 18, `.local\bin` 19.
  - **binary:** `.local\bin\claude.exe` is 328.8 MB, the same size as `versions/2.1.319`. `versions/` also holds 2.1.316
    and 2.1.318.
  - **hold** (exact argv, stdin open, no prompt, no model call): no init. stderr says "no stdin data received in 3s,
    proceeding without it", then "Input must be provided". EOF at 6.7 s.
  - **holdsj** (`--input-format stream-json` added, no model call): no event in 30 s. No descendants while alive.
    `kill()` left it GONE, and the temp cwd was removed.
  - **real2** (`server.run_drafter` end to end, 1 turn): OK in 4.1 s, reply `TOOLS: NONE`. Timeline: spawn 0.00, init
    2.33, assistant 3.37, rate_limit_event 3.38, result 3.40. No descendants were created (polled with a filter on
    creation time).
  - **real** (`server.run_drafter`, 1 turn): OK, `TOOLS: NONE / FILE: CANNOT`. The init fields are as in the G3-1
    ruling, `_init_problem` returned None, and `messaging_socket_path` was set. Two artifacts of my probe, not findings:
    - My process-polling wrapper in this run recursed into its own PowerShell calls. The 20.4 s wall time and one
      "claude.exe child" sighting (PID reuse) came from that.
    - Afterwards no probe PowerShell process remained, and 3.82 GB was free. The clean re-run is real2.
  - **peer0** (stream-json input, no model call):
    - At 2.1 s it registered `sessions/<pid>.json`: `kind: interactive`, `nameSource: derived` (the name comes from the
      temp cwd), `entrypoint: sdk-cli`, `peerProtocol: 1`, `peerFeatures: [notify_idle, artifact_yield]`, plus a
      `<pid>.<sha256>.key`.
    - Both files stay after a kill. With `CLAUDE_CODE_CHILD_SESSION=1` added it still registers.
    - I removed my two probes' stale entries (pids dead, cwd my probe dir), and the sessions dir is back to its 4
      sessions. I never read the key files.
  - **peer1** (production argv, text input, 1 turn):
    - Init at 2.2 s: the pipe was `present` (via `WaitNamedPipeW`, no connection) and the session file existed.
    - Result at 3.1 s: the pipe was still `present`.
    - On its own shutdown the CLI removed the session file. It was still alive at the 20 s window end, and I killed it.
- **Never touched:** `%LOCALAPPDATA%\jarvis\muse-mcp\`, the step-up seed and counter, any token, `serve`, `init-token`,
  `rotate-token`, or any seat. `mutants.py` and `e2e_fake_muse.py` were not run.

## Not checked
- What a peer message does mid-turn, and the pipe's DACL (see the top of this file).
- `mutants.py` and `e2e_fake_muse.py`, per the brief.
- GitHub alerts were not pulled. The diff adds no dependency; it is stdlib Python and markdown.
- Managed settings or HKLM policy appearing later. They load whatever flags say, but writing them needs admin, which is
  outside the model. Gate 3 found none.

## For the parent to route (ledger / Vision)
`areas/learning/security-ledger.md` § Ruled-out false positives:
- 2026-11-07 | jarvis (muse-mcp v3) | drafter kill misses the real CLI (launcher or descendant) | false-positive | `.local\bin\claude.exe` is the full 2.1.319 binary, not a launcher. A held child had no descendants and was GONE after kill(); a polled turn created none. The real exposure, a PATH shim, is G4-1 (P3).
- 2026-11-07 | jarvis (muse-mcp v3) | shutil.which cwd-first planting of claude.cmd | false-positive | On Python 3.14.3, which() did not choose a claude.cmd in the cwd (tested with a dummy, never run). PATH order is the vector (G4-1).

Nothing for § Confirmed vuln classes: G3-1 to G3-3 were P3s. Nothing for § Open risks: G4-1 to G4-3 are P3s. No Vision
topic: none of the findings is P0, P1 or P2.

## Next pass
1. **Fleet-wide peer exposure of `claude -p` children.** Every headless dispatch spawned with a scrubbed env registers as
   an interactive peer with a key file and a live pipe. Audit it as its own JARVIS surface: who can write, what a
   mid-turn message does (in a sandboxed pair of throwaway sessions), and whether the CLI has a supported off switch.
2. **Re-gate when G4-1 to G4-3 land.** They change server.py, so they need a new gate, which this verdict doesn't cover.
   Land all three in one pass. Do it again on any CLI release that changes the init shape, since the drafter refuses
   until then.

## Counts and verdict
Open: **P0 0, P1 0, P2 0, P3 3** (G4-1, G4-2, G4-3).

Rulings: **G3-1 CLOSED, G3-2 CLOSED, G3-3 CLOSED.** 0 PARTIAL, 0 NOT FIXED.

**SHIP.** It covers exactly the five pinned files below. Re-derived on this box today:
- the drafter is tool-less and MCP-less, in dontAsk;
- that is attested from its init on every run and killed on sight otherwise;
- the seat never sees relayed text, and every `queue` verb runs only gated bytes;
- the contact record is cleaned before the drafter or the TO allowlist sees it;
- approve only stages;
- every byte to Muse goes through the egress filter.

The three P3s are defense in depth on a bounded surface. Land them in one pass and re-gate. The go-live order in the
decision still applies: token, then `serve`, then the Funnel. The Tailscale key expiry must be disabled before
2026-12-19.

muse-mcp-pin: server.py 2ea683a53f8fd7bc28dd56350f3bfefa5f806ca5e949011c872f8513c538e585
muse-mcp-pin: scope.json f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3
muse-mcp-pin: stepup.py 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b
muse-mcp-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
muse-mcp-pin: drafter-prompt.md 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3
muse-mcp-verdict: SHIP

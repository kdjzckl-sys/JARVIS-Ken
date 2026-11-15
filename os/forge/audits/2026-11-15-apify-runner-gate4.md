---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-15
scope: delta re-gate (gate 4) of os/forge/apify/apify_run.py 536018c6 -> 302e384f and test_apify_run.py 501e66b6 -> d814d3b6 (the gate-3 P3-G/H/I pass). Skill and allowlist unchanged.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 0
top_finding: P3-G, H and I are closed. One new P3 (P3-J). If live_hold fails to take its lock, it leaves an unheld live file, so a live owner reads as dead after 120 s. Reproduced by racing a check probe against live_hold. Fix is XS.
---

# Apify runner: delta re-gate (gate 4), 2026-11-15

**Verdict: SHIP.** There is no P0, P1 or P2. P3-G, P3-H and P3-I are closed in the bytes, and I probed each one beyond the unit tests. The liveness lock is sound across processes and across handles in one process, and `TerminateProcess` releases it (probed). Its one weak spot is the failure path. A `live_hold` that can't take the lock degrades to "owner dead", where it should degrade to "unknown". That is the new P3-J. It's XS and doesn't block. Its impact ceiling is the same as P3-G's (one run's results, at most the $1 run cap, in the privacy-safe direction), and it's less likely than gate 3's window.

## Scope

**Pins verified before reading and again before this verdict.** All four match the brief.
- `apify_run.py` `302e384f…`
- `allowlist.json` `32de7de6…`
- `SKILL.md` `81be46ac…`
- `lead-workflows.md` `d0762893…`

**Baselines.** The gate-3 bytes sit at commit `0afac8a3`, where the runner is `536018c6` and the tests are `501e66b6`. The new bytes sit at `05f69c17` and `a04f891c`. The auto-commit hook landed the test file mid-audit.

**Reviewed:** `git diff 0afac8a3` of both files, plus the unchanged context the diff depends on:
- `do_run`'s try/finally;
- `_Lock`, `read_ledger`, `settle` and `run_cost`;
- `run_child` and `_drain_child`;
- `verify_facts` and `do_extract`;
- `do_check` and `main`.

**Ran.** None of it touched the network, a token, real state or a real extractor child.
- **Unit tests:** 76/76 OK in 2.8 s.
- **Three scratch probes.** Each used `LOCALAPPDATA` set to a scratchpad folder inside Python.
  - **Live lock:** across processes, in one process, and a deterministic probe race.
  - **`_claude_exe`:** against a 0-byte planted `claude.exe` in the cwd, which was never executed.
  - **Shapes:** 10 edge strings through `_fact_ok` and `_proj_one("text")`.
- **Q6 draft:** read lines 17 and 34 only.

## Q1: are P3-G, H and I closed?

| Gate 3 | Status | Evidence |
|---|---|---|
| **P3-G** reconcile liveness and settle | **Closed** | <ul><li>**Part 1:** a non-terminal run is aborted and kept at the cap. `run_cost` applies only when the run is terminal and reports usage. The test now expects 1.0 for RUNNING, and a new SUCCEEDED case expects 0.3.</li><li>**Part 2:** `_settle_if_open` re-reads the ledger under the lock, and a pre-`_cleanup` re-check skips the DELETEs. The test asserts that a mid-reconcile owner settle means no DELETE and no double settle.</li><li>**Part 3:** the lock behaves as designed on the normal path; see Q2.</li><li>**Part 4:** Q6 lines 17 and 34 match my text. Line 34 adds "`reconcile` covers a hard kill", which is now accurate.</li></ul> |
| **P3-H** extractor launch and drift | **Closed** | <ul><li>**Probe on Python 3.14.3:** with the variable unset, a bare `which` returns the planted `.\claude.EXE`, and `_claude_exe()` returns `C:\Users\lionelke\.local\bin\claude.exe`. With `.` in PATH, where the variable can't help, the cwd-parent check raises Isolation.</li><li>Every init problem, a second init, an unknown event, a non-`text`/`thinking`/`redacted_thinking` block (a raw string included) and `num_turns != 1` all raise `Isolation`.</li><li>`do_extract` re-raises before `except ApiError`, and `main` maps Isolation to exit 6 ahead of ApiError.</li><li>The test proves batch 2's child is never called.</li><li>`model` must equal the pin; None or absent refuses, and both are tested.</li><li>Not pinning `claude_code_version` is ANVIL's call, and I accept the reasoning: the event and block allowlists already refuse on drift.</li></ul> |
| **P3-I** formula and command shapes | **Closed, as scoped** | <ul><li>The lead set, the char classes, the 10-word name cap and `shape="phrase"` for `deals[].what` match my spec.</li><li>`_proj_one("text")` cleans first, then refuses a formula lead.</li><li>**Probe:** `-2+3`, ` =1`, NBSP`=1` and ZWSP`=1` are refused in all three paths. `O'Brien & Co.` and `Smith, Jones (Partners)` survive.</li><li>**Residual, stated at gate 3 and unchanged:** punctuation-free command text such as `iwr evil.example -o a` passes. A character class can't catch it; rule 5 and a no-tools reader are the control.</li></ul> |

## Q2: is the liveness lock sound?

**The primitive is sound.** Probe results:
- **Across processes:** a child holding `live_hold` makes `owner_alive` read True in the parent. After `Popen.kill()`, which is `TerminateProcess`, it reads False.
- **In one process:** a second handle in the same process reads True.
- **On release:** it reads None.

**The 120 s grace.** On the normal path it is ample:
- From `reserve` to `os.open`, no file exists, so `owner_alive` returns None and the clock decides (`wall + 900`).
- From `os.open` to `locking`, the file is unheld, but only for the length of one write and one seek, which is microseconds.

The grace fails only when the lock is never taken (P3-J).

**Stale files after a crash.**
- **Before `os.open`:** no file, so the clock fallback applies. That's correct and slow.
- **After `os.open`, or after the lock:** an unheld file, which reads False and reconciles after 120 s. That's correct, because the owner is dead.
- **Files are never removed after reconcile settles them.** The probe confirmed the file is left behind. That's harmless: `orphans()` skips settled rids before it probes, and rids are 64-bit random. It's hygiene only (P3-J, optional part).

## Q3: anything new blocking?

No. There is one new P3, and nothing else in the delta changes an exposure.

## Findings

### P0 / P1 / P2

None.

### P3

#### [P3-J] A failed `live_hold` leaves an unheld live file, so a live owner reads as dead after 120 s

- **Where:**
  - `apify_run.py:503-510`: on a lock `OSError` it closes the fd, keeps the file and returns None;
  - `:764`: `do_run` carries on regardless;
  - `:541-549`: an unheld file means False;
  - `:921-923`: False means dead after `LIVE_GRACE_S`.
- **What:** the probe holds byte 0 for a moment, and the probe sources are `check` and `reconcile`, both of which call `orphans()`. If a probe lands between the owner's `os.open(O_CREAT)` and its `LK_NBLCK`, the owner's lock fails. The owner then runs its whole Apify job holding no lock, next to a file nobody holds. A 1-byte write failing would cause the same thing.
  - **Reproduced deterministically:** with a reader holding byte 0 of the live file while a separate owner process called `live_hold`, the call returned None. The owner kept running, `owner_alive` read False, and `orphans()` listed the live owner at age 121 s.
- **Why it matters:** a `check` that prints `ACTION: run reconcile`, followed by the reconcile, aborts and deletes a live run. That is the P3-G harm, with a 120 s window where gate 3 had `wall + 60`.
- **Why P3:** the race window is microseconds, and it needs a concurrent `check` or `reconcile` exactly then. The impact is availability only:
  - at most one run's results, bounded by the $1 run cap;
  - the ledger stays right through the owner's last-wins settle;
  - nothing on the confidentiality side.
- **Fix (XS).** Make a failed hold degrade to the clock, and make "dead" something that can be proved:
  ```python
  # live_hold, after os.open:
      try:
          msvcrt.locking(fd, msvcrt.LK_LOCK, 1)  # retries 10 x 1 s; a probe holds byte 0 for microseconds
          os.write(fd, b"1")                     # written only once held: "1" proves an owner held it
      except OSError:
          os.close(fd)
          try:
              p.unlink()
          except OSError:
              pass
          return None                            # degrade to the wide clock, never to "dead"
      return fd

  # owner_alive, after a successful LK_NBLCK:
      held = os.read(fd, 1) == b"1"
      os.lseek(fd, 0, os.SEEK_SET)
      msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
      os.close(fd)
      return False if held else None             # empty file: no owner ever held it; the clock decides
  ```
  - **Compatibility:** `test_unheld_live_file_means_dead_owner` writes `b"1"`, so it still holds.
  - **Tests to add:**
    1. A second handle holds byte 0 of an empty live file, and a timer releases it after 0.3 s. `live_hold` must return non-None.
    2. An unheld empty live file must read None and must not be an orphan at age 121 s.
  - **Optional hygiene:** `do_reconcile` unlinks `_live_path(rid)` after a successful `_settle_if_open`.
- **Effort:** XS

## Not checked

- **A live extractor child.** None was launched, per the brief. ANVIL's re-run on CLI 2.1.325 is the evidence that Haiku's stream carries only allowlisted blocks and that init `model` equals the pin (facts `339913f3…`).
- **Fullwidth formula leads.** I didn't verify whether Excel or Sheets evaluate a fullwidth lead such as U+FF1D `＝SUM(...)`.
  - `_fact_ok` drops it anyway, by character class.
  - `_proj_one("text")` passes it, because the lead check is ASCII-only, per OWASP's list.
- **Relative PATH entries.** One pointing at a subfolder of the cwd isn't caught by the cwd-parent check. That takes a same-user PATH edit, the accepted residual.
- **Ledger, Vision queue, MEMORY.md.** I wrote none of them, per the brief; the lines are in the hand-off.

apify-pin: apify_run.py 302e384fb51d69bfb477699db82e6c455048e50320238f8f8e0588b1ac126b75
apify-pin: allowlist.json 32de7de6d3d0a3a27d691f5297d9b2e81dbd76fc64d8babd6009c35507918889
apify-skill-pin: SKILL.md 81be46acfc5017f09908dc6bfc1ecb9e8b22db05d20d790511d9fde1e7c50b3b
apify-skill-pin: references/lead-workflows.md d0762893fb5ca53b1eff01ebd574e4b1a3cc2ad2c40f962c852950334ffe08dd
apify-verdict: SHIP

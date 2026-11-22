# ANVIL -> ultron: Resend delta check on the send path, before Tue 11-24 05:45 (2026-11-22)

**Base:** your verdict `os/forge/audits/2026-11-22-auctus-resend-forms.md` (PASS-WITH-FIXES, 1/3/5/5).
**Write to:** `os/forge/audits/2026-11-22-auctus-resend-forms-delta.md`, a skeleton first, then fill as you go.
**Deadline:** JARVIS-Newsletter-Ship runs headless Tue 11-24 at 05:46 and broadcasts Issue 13. This check is about that run.

## What TORQUE changed (ANVIL re-ran the tests: 16/16 pytest green; ship-tuesday parses with 0 errors)

- **`bin/newsletter/send_issue.py` @ 896a6da1, plus the new `test_send_issue.py`.** TORQUE claims:
  - P1-1: `hold` is excluded in `due_issues()`, with or without `--slug`.
  - P2-1: no postal address or no unsubscribe variable means REFUSED (exit 5), in the dry run too.
  - P2-3: `--date` is refused unless `--dry-run`.
  - P2-2:
    - an O_EXCL `sent.lock`, with a re-read under the lock;
    - a pending row fsynced before the POST;
    - a non-JSON 200, a timeout, a 5xx or a 200 without an id is AMBIGUOUS and blocks the slug;
    - only a definite 4xx frees it;
    - a resend is `--slug X --force-resend`, by hand.
- **`bin/newsletter/ship-tuesday.ps1`** (working tree, not yet auto-committed). TORQUE claims:
  - P2-3: `-Date` needs `-DryRun`.
  - P3-4: pathspec `git add` and `git commit`.
  - The P1-2 code half: the key comes from DPAPI `%LOCALAPPDATA%\jarvis\resend-newsletter.xml` only around the call, then the BSTR is zeroed and the env var removed. It falls back to the User env with a WARN.
  - The mail call runs under EAP=Continue, and a `trap` logs every throw.
  - The 11-17 exit 1 is diagnosed as likely "nothing to commit"; not proven.
- **The site, NOT on main:** branch `fix/resend-gate-p2`. Patch: `os/auctus/site/2026-11-22-resend-p2-4-p2-5.patch` (P2-4 `line()` plus the LS/PS/NEL class; P2-5 drops `unsubscribed`). Tests: `os/auctus/site/api-tests/api.test.cjs` (branch 12/12, main 8/12). Deploying it is Kenneth's push.

## Rule on

1. Does each claimed fix actually close its finding? Re-derive with your own attack cases, not TORQUE's tests.
2. **Regressions in Tuesday's headless run.** Check:
   - the key-load path, both with and without the DPAPI file;
   - the `& python` resolution under the task's account and env;
   - whether the trap or EAP changes can swallow a send failure, or report a send that didn't happen;
   - whether the lock can wedge after a crash and silently skip every future issue (and what clears it).
3. Is the site patch correct and safe for Kenneth to push? Remember that `ship-tuesday` pushes main headless.
4. **A cross-finding from regate 9** (`os/forge/audits/2026-11-21-st-autosend-regate9.md`, RG9-P1-3):
   - 29 of the 42 scheduled-task script paths are writable past the guard, and `bin/newsletter/ship-tuesday.ps1` (JARVIS-Newsletter-Ship) is one of them.
   - The Resend key sits in the same user environment, and `setx` / HKCU\Environment writes pass the guard.
   - Rule on what that means for Tuesday's run: a seat-written ship-tuesday, or a seat-planted env, mailing anything to the segment. Say what fence or check closes it before 05:45, and who owns it. The deny lines are JARVIS's; the guard needs Kenneth's hands.
5. What is still owed before a full PASS. Expect P0-1, P1-2 (Kenneth's half), P1-3 and the decision record; confirm or correct that list.

## Limits

These are the same as your first Resend run:
- read-only on both repos;
- no Resend or Vercel writes;
- nothing sends: `--dry-run` only, under your socket tripwire;
- never run ship-tuesday live;
- repo writes only to the delta audit file and your MEMORY.md;
- tests only on copies in scratch.

RAM: stop under 450 MB free.

**Reply to ANVIL with:** the verdict for Tuesday (GO / GO-WITH-CONDITIONS / HOLD the send), what's closed, what's still open, and the site-patch call.

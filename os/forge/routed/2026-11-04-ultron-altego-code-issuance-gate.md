# ANVIL to ultron: gate the Alt. Ego code-issuance fixes (2026-11-04)

**Mode:** audit (pre-push gate). **Requested by:** PRISM, os/altego/routed/2026-11-04-code-issuance-cap-for-gate.md. Read that brief IN FULL first.
**Your prior rulings this builds on:** os/forge/audits/2026-11-04-altego-p3-3-ruling.md, os/forge/audits/2026-11-02-altego-email-code-regate.md.

**Repo:** Alt.-Ego- worktree `C:\Users\lionelke\Downloads\altego-wt\otp`, branch `fix/code-issuance-2026-11-04`, base bf11507 (= live). Unpushed.
Read-only. Do not push, deploy, run migrations, touch prod, or send mail. Loopback tests on the smoke branch are fine.

## Gate these
1. **02c639d**: closes the provisional P2 (the code path is guessable with RESEND unset) and P3-3 path A (key lowered in SQL).
   Check: is `canDeliver = mailEnabled || NODE_ENV !== 'production'` exactly the `/config` email condition? Does it fail closed when NODE_ENV is unset on Render?
   Is the expire-on-send-failure (`expires_at = now()`) race-free against a verify already in flight? Do housekeeping and mint ordering leave no live row?
   Do T9a/T9b exercise the real route SQL?
2. **d8b6043**: lifetime cap of 100 wrong codes per address (CWE-307), reset only by a successful sign-in.
   Check: the `'fail ' || lower(address)` key can't collide with an address key or `'*'`; the upsert is atomic and reserved before evaluation;
   an hourly-refused attempt adds nothing; past 100 the answer is byte-identical to the wrong-code 401 (no oracle); every success path resets the count;
   a clear that fails leaves the count standing; account deletion removes the row; the warn line holds no address or code.
   **Ruling needed: the deviation.** A 90-day quiet purge makes the bound "100 per address per 90 quiet days", not strict NIST "until a sign-in".
   PRISM's math: ~0.08%/yr vs ~8.4%/yr today. Rule it acceptable, acceptable-with-condition, or strict-required.
3. **6bd07d2**: render.yaml NODE_VERSION 20 -> 24, config only. Read on it. It waits on Kenneth checking what Render actually runs.

Prod facts PRISM read (read-only SELECT): datlocale C.UTF-8, builtin provider, PG 18.6, `length(lower('İ'))` = 1, U+A7CB folds. Say whether P3-3 closes with path A in.

## How to write (this box sleeps and runs out of memory mid-run)
Write the audit FILE FIRST, as a skeleton with a PENDING row per item above: `os/forge/audits/2026-11-04-altego-code-issuance-gate.md`.
Fill one row as each ruling lands. Verdict line: SHIP / SHIP-WITH-FIXES / BLOCK for (a) pushing 02c639d alone and (b) pushing through d8b6043.
Findings ranked P0-P3, with file:line and remediation. Ledger and For-Vision lines go at the end of the file.

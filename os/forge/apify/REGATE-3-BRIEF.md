# Ultron gate 4 (delta): Apify runner P3-G/H/I, 2026-11-15

**Prior gate:** `os/forge/audits/2026-11-15-apify-runner-gate3.md`. It was SHIP on runner `536018c6`, with 3 non-blocking P3s that you asked to land as one delta pass with a short re-gate.

**Scope: the diff only.** `git diff HEAD -- os/forge/apify/apify_run.py os/forge/apify/test_apify_run.py` if HEAD holds the gate-3 bytes; otherwise diff against your gate-3 reading. The skill is unchanged and still pinned by gate 3 (`install.py --verify-skill` exits 0).

## Bytes (sha256; stop if any differ)

| File | sha256 |
|---|---|
| `os/forge/apify/apify_run.py` | 302e384fb51d69bfb477699db82e6c455048e50320238f8f8e0588b1ac126b75 |
| `os/forge/apify/allowlist.json` | 32de7de6d3d0a3a27d691f5297d9b2e81dbd76fc64d8babd6009c35507918889 (unchanged) |
| `os/forge/apify/skill/apify-leads/SKILL.md` | 81be46acfc5017f09908dc6bfc1ecb9e8b22db05d20d790511d9fde1e7c50b3b (unchanged) |
| `os/forge/apify/skill/apify-leads/references/lead-workflows.md` | d0762893fb5ca53b1eff01ebd574e4b1a3cc2ad2c40f962c852950334ffe08dd (unchanged) |

Tests: `test_apify_run.py` (d814d3b6…) passes 76/76.

## What landed

- **P3-G (all four parts, including the S option):**
  1. Reconcile settles at the cap unless the run is terminal with usage.
  2. `_settle_if_open` re-checks the ledger under the lock. Reconcile also re-checks before `_cleanup`, so it never deletes storage for an owner that settled mid-work.
  3. **The liveness lock:**
     - `live_hold(rid)` takes an `msvcrt.locking(LK_NBLCK, 1)` lock on `state/live/<rid>` right after `reserve` and holds it through `settle`;
     - `owner_alive()` reads True (held), False (the file exists but nobody holds it, so the owner died) or None (no file);
     - `orphans()` skips True; treats False as dead after a 120 s grace; falls back to the clock at `wall_secs + 900` only for None.
  4. Q6 lines 17 and 34 are reworded per your text.
- **P3-H:**
  - `_claude_exe()` sets `NoDefaultCurrentDirectoryInExePath=1`, resolves the path, and refuses a non-`.exe` or an exe in the cwd;
  - a new `Isolation(ApiError)` maps to exit 6;
  - init problems, a second init, unknown events, non-text content blocks (allowlist `text` / `thinking` / `redacted_thinking`) and `num_turns != 1` all raise Isolation;
  - `do_extract` re-raises Isolation, so no later batch gets page text;
  - init `model` must equal the pin, and None or absent fails.
  - The live re-run on CLI 2.1.325 after the change: exit 0, the same facts as before (facts sha `339913f3…`), no refusal. So Haiku's stream carries only allowed blocks.
  - Not done: pinning `claude_code_version`. It would stop `extract` on every CLI auto-update; the init attestation plus the event and block allowlists already refuse on drift.
- **P3-I:**
  - `_fact_ok` gets per-slot shapes: names use `_NAME_CHARS` with at most 10 words; deal phrases use `_PHRASE_CHARS`; both refuse `=+-@` leads;
  - `_proj_one("text")` refuses a formula lead too.
  - Tests: formula, pipe, shell and URL shapes are dropped; "J.P. Morgan", "Delta Pumps LLC" and "$45M add-on/platform deal" survive.

## Questions

1. Is each of P3-G, H and I closed?
2. Is the liveness lock sound?
   - Windows byte-range lock semantics apply across handles in one process and across processes.
   - Check the 120 s grace for a reservation that hasn't taken its lock yet.
   - Check the stale live files left behind by a crash between `reserve` and `live_hold`.
3. Is anything new blocking?

## Output

Write `os/forge/audits/2026-11-15-apify-runner-gate4.md`, skeleton first, short.

On SHIP, end it with exactly these lines, outside any fence:

```
apify-pin: apify_run.py <sha256>
apify-pin: allowlist.json <sha256>
apify-skill-pin: SKILL.md <sha256>
apify-skill-pin: references/lead-workflows.md <sha256>
apify-verdict: SHIP
```

Otherwise write the verdict line and no pins.

**Limits:**
- Write only that file.
- No spending calls.
- You may run the unit tests.
- No real extractor child.

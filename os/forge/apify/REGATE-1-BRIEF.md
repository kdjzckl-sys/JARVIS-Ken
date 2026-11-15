# Ultron re-gate 1: Apify runner fixes + the bmw/bosch skill, 2026-11-15

- **Prior gate:** `os/forge/audits/2026-11-15-apify-runner.md`. Verdict SHIP-WITH-FIXES: 0 P0, 0 P1, 5 P2, 5 P3.
- **New scope:** Kenneth clarified the ask: "i meant the apify github repo into the agent". The repo is `apify/agent-skills` @ d72ebe9, an Apify agent skill to be loaded into bmw and bosch. A skill landing in an agent is gated like a plugin (CLAUDE.md §6).

## Bytes under audit (sha256 at dispatch; stop if any differ)

| File | sha256 |
|---|---|
| `os/forge/apify/apify_run.py` | cbe542a926378b6d123147826fdfb1eaf94338e8bebb8df2e07a3dfd82292c94 |
| `os/forge/apify/allowlist.json` | 32de7de6d3d0a3a27d691f5297d9b2e81dbd76fc64d8babd6009c35507918889 (also pinned inside the runner as ALLOWLIST_SHA256) |
| `os/forge/apify/skill/apify-leads/SKILL.md` | e407551ed9a9e900f348137a48cc76a508cdeda127dde1eec184cce5939739a8 |
| `os/forge/apify/skill/apify-leads/references/lead-workflows.md` | b1fa26b8a8a7343db19b038bf9ccd304306a21f2bcb48862c0d6e1009c1abd11 |

Also read, but not pinned:
- `install.py` (a4a6f29b…)
- `test_apify_run.py` (59/59)
- `README.md`
- `vendor/PROVENANCE.md`
- `vendor/agent-skills-d72ebe9/` (pristine upstream, 19 files, verify against `vendor/vendor-sha256.txt`)
- `os/forge/proposals/2026-11-15-apify-third-party-processor.md` (the Q6 draft for /decide)

## What changed since gate 1 (verify each; don't take this list on trust)

- **P2-1:**
  - `_url_ok`: ASCII before and after a fixpoint unquote, no userinfo or `@`, LDH host, denied host refused.
  - `_fold` strips Cf/Mn/Me/Cc.
  - contacts: `deny_substrings_extra` linktr.ee/linktree, and `maxDepth` capped at 1.
  - Output: items with a denied URL host are dropped and counted (`denied_items`).
  - The README states the residual.
  - Your four probe strings, a userinfo URL and a linktr.ee start are in the tests.
- **P2-2:** `token_fences()` runs in `check` AND before every `run`:
  - limits readable and above the cap → refuse;
  - `GET /v2/actors?my=1&limit=1`: 200 → not scoped, refuse; 401 → not configured; anything but 403 → refuse.
  - "accepted by Apify" is gone.
- **P2-3:** `buildId` must equal the pin, and `buildNumber` must match when present. Otherwise the run is aborted.
- **P2-4:** `ALLOWLIST_SHA256` is in the runner. `install.py` copies read-only, and reinstall works.
- **P2-5:**
  - `statusMessage` sits under `untrusted`, with `free_text_fields` listed.
  - Format characters are stripped from all item strings.
  - `fields.jsonl` is a code-extracted projection (url / host / email / phone / short text / num / bool kinds, each validated).
  - site-crawl text goes to `pages.md` in nonce fences with an untrusted header.
  - The consumer contract is in SKILL.md and the README.
- **P3-1:** settle takes the lock. A corrupt ledger line raises CapHit. The stale lock is broken by rename-then-unlink.
- **P3-2:**
  - $0 only on the documented refusal codes (400/401/402/403/404/405/413/415/429). 408 is documented as a run-start response and keeps the cap.
  - Cleanup runs in `finally` whenever there's a run id, after an abort if the run isn't terminal.
  - `--keep-remote` is removed.
- **P3-3:**
  - Every unsettled reservation counts, whatever its month.
  - Cost is the larger of `usageTotalUsd` and event × price; an unknown event or missing usage counts as the cap.
  - The cap test runs before the SUCCEEDED branch.
  - NOT done: keying the ledger on Apify's `monthlyUsageCycle`. `remote_spent` already comes from the cycle when it's readable. Rule on whether that's enough.
- **P3-4:**
  - A `pricingModel` change is drift.
  - `install.py` verifies the tmp copy against the audited hash before replacing.
  - Pin lines inside fenced blocks are ignored.
- **P3-5:** `--out` inside any git working tree is refused.

## Questions

1. Is each P2 closed? Re-run your gate-1 probes against `plan` and the tests.
2. **The skill** (`skill/apify-leads/`):
   - Does it keep every constraint the runner relies on?
   - Could an agent following it reach the Apify CLI, Store search, a token, LinkedIn, or `items.jsonl` free text as instructions?
   - Is anything in the vendored upstream text a hazard if an agent ever reads `vendor/` (for example the `apify login` and `APIFY_TOKEN` instructions)? Should `vendor/` carry a stronger "do not follow" marker, or live outside the agents' read path?
3. **Fence shape.** Is the `pages.md` nonce fence adequate for a Claude Code subagent that reads it as a tool result, or is something stronger needed before bmw reads it?
4. Is the token-fence probe logic sound? Exact scoped-token status codes are still unverified, because there's no token yet.
5. Anything new that should block.

## Output

Write `os/forge/audits/2026-11-15-apify-runner-gate2.md`, skeleton first. Rank findings P0-P3, each with Where / Failure scenario / Fix.

**SHIP only.** End the file with exactly these lines, outside any code fence:

```
apify-pin: apify_run.py <sha256>
apify-pin: allowlist.json <sha256>
apify-skill-pin: SKILL.md <sha256>
apify-skill-pin: references/lead-workflows.md <sha256>
apify-verdict: SHIP
```

**Otherwise:** write `apify-verdict: SHIP-WITH-FIXES` or `BLOCK`, with no pin lines.

**Limits:**
- Write only that audit file.
- No spending network calls. Public GETs are fine, and there's no token on the box.
- Read large files in chunks.

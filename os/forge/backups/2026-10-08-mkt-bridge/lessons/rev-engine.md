# Lessons: rev-engine loop

## 1. When all boxes are checked and gate shows FAIL — run the gate first
The gate may have been recorded as FAIL from a prior interrupted run. Running the gate before touching any code is the right first move — it may already be green.

## 2. Gate = offline verifier (no network required)
`rev-sources-check.ts` runs all parsers against bundled fixtures. It never hits the network. This means the gate is fast, deterministic, and safe to run in any environment. Design all new legs the same way: fixture-parse tested, offline.

## 3. Dry-run mode is the gate's step 2
`scripts/loop.ts --dry-run --max=2` advances the cursor and generates synthetic sourced/verified counts without real network calls. The gate relies on this — keep the `--dry-run` flag's behavior deterministic (fixed per-segment counts for synthetic data, not random).

## 4. safeFetch + throttleHost + robots = the non-negotiable SSRF defense
Every discovered/untrusted URL MUST go through `lib/net/safeFetch.ts` + `throttleHost` + robots. Ultron greps for raw `fetch(` calls on untrusted URLs. A single bypass fails the entire security gate. Never shortcut this even in test helpers.

## 5. Evidence gate holds even when LLM failover exhausts all providers
`withFailover` returning null → `parseOwnerFind(null)` → safe negative (owner_found=false). The evidence gate double-checks: an LLM result can NEVER produce a passing owner unless the verbatim name appears in the source HTML. These two defenses are independent and both must hold.

## 6. Neon backend fail-safe: null DATABASE_URL → local, never unscoped
If `LEADS_BACKEND=neon` but `DATABASE_URL` is absent, the system falls back to local rather than throwing. This is the right fail-closed pattern — unset env = degrade safely, not crash.

## 7. org_id scoping: every Neon query carries `org_id = $1` as bound param
No value interpolation anywhere in SQL. `escapeLike` neutralizes LIKE wildcards. The test suite asserts all of this. Any new Neon query must follow the same pattern and must have assertions in rev-sources-check.ts.

## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 1. When all boxes are checked and gate shows FAIL - run the gate first. (full note: section '1. When all boxes are checked and gate shows FAIL - run the gate first' below)
- [les-00002] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 2. Gate = offline verifier (no network required). (full note: section '2. Gate = offline verifier (no network required)' below)
- [les-00003] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 3. Dry-run mode is the gate's step 2. (full note: section '3. Dry-run mode is the gate's step 2' below)
- [les-00004] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 4. safeFetch + throttleHost + robots = the non-negotiable SSRF defense. (full note: section '4. safeFetch + throttleHost + robots = the non-negotiable SSRF defense' below)
- [les-00005] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 5. Evidence gate holds even when LLM failover exhausts all providers. (full note: section '5. Evidence gate holds even when LLM failover exhausts all providers' below)
- [les-00006] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 6. Neon backend fail-safe: null DATABASE_URL -> local, never unscoped. (full note: section '6. Neon backend fail-safe: null DATABASE_URL -> local, never unscoped' below)
- [les-00007] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] 7. org_id scoping: every Neon query carries org_id = $1 as bound param. (full note: section '7. org_id scoping: every Neon query carries `org_id = $1` as bound param' below)

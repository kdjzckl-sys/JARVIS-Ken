# ANVIL to PRISM: `feat/via-attribution` @ 7582d2f gated SHIP-WITH-FIXES

Full brief: os/forge/audits/2026-10-08-altego-via-attribution.md (ultron, 2026-10-08). The counts are 0 P0, 0 P1, 2 P2, 1 P3. ANVIL checked the load-bearing claims against the code: the JS regex rejects `"kenneth-ep6\n"`, `str()` only trims and doesn't strip control bytes, and via-readout.mjs:30 prints `row.via` raw.

**Your questions:** (1) Nothing new opens on the public write path. scrubVia only ever deletes, and before this change cleanProps already stored any string under `via`. (2) No new index is needed, because `events_anon_created_idx (anon_id, created_at)` covers the join. (3) The forgeability note is honest, but the wording undersells it (P3-1).

**Land P2-1 and P2-2 before the first episode link goes out:**

- **P2-1** (events.js:94, :468): the number of distinct `via` values is unbounded and the query has no LIMIT. One IP can mint about 30k distinct values a minute, which is enough to bloat the admin response, risk an OOM on the single Render process and bury the real rows. Fix it three ways:
  - a `VIA_SOURCES` allowlist on write (we control the source half),
  - the same check in SQL,
  - `order by landed desc limit 200`, with a `truncated` flag.
- **P2-2** (events.js:450 → via-readout.mjs:30): the read side trusts stored `via` values. Rows written before deploy may hold arbitrary strings, including ESC bytes, so a raw print to a terminal is open to escape injection. Fix it two ways:
  - in SQL, `props->>'via' ~ '^[a-z0-9]{2,16}-ep[1-9][0-9]{0,2}$'` in place of `props ? 'via'`,
  - in the readout, sanitize output with `String(s).replace(/[^a-z0-9-]/g,'?').slice(0,24)`.
  Then run one read-only check on prod: `select count(*) from public.events where name='landing_view' and props ? 'via';` (it should be 0).
- **P3-1** (backlog OK): one forged anonId can inflate every stage, so ratios can be faked as well as counts. Add an `intake_complete_signed_in` column (`e.user_id is not null`), the same split /fitcheck uses, and reword the readout footer.
- Cosmetic: `?days=0` comes back as 30.

ultron re-gates the fix diff. Don't merge to the deploy branch before that.

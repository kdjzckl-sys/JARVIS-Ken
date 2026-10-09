---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-08
scope: feat/via-attribution @ 7582d2f vs 4bc7c12 — index.html ?via= capture, server/routes/events.js scrubVia + GET /api/events/via, consumer os/altego/attribution/via-readout.mjs
p0_count: 0
p1_count: 0
p2_count: 2
p3_count: 1
vision_topics: 1
top_finding: /via returns one row per distinct attacker-written via with no LIMIT (~8e24 legal values) and never re-validates via in SQL, so legacy free-string rows can reach the readout and print raw control bytes to Kenneth's terminal
verdict: SHIP-WITH-FIXES
---

# Alt. Ego: ?via= attribution, pre-merge gate (2026-10-08)

**Verdict: SHIP-WITH-FIXES.** Nothing new is opened on the public write path; the change only narrows it. Both P2s sit on the admin read side, and each fix is a few lines. Land P2-1 and P2-2 before the first episode link goes out, because that is when the readout first gets used.

## Scope

In scope: `git diff 4bc7c12..7582d2f` in `C:/Users/lionelke/Downloads/altego-wt/via` (index.html:1032-1041, server/routes/events.js:90-101, 267, 437-477), the mount in server/server.js:200, `_admin-guard.js`, `server/migrations/neon/0002_events.sql`, and the readout `os/altego/attribution/via-readout.mjs`. Read-only. Nothing was run against Neon or production. Regex edge cases were checked locally in node.

Out of scope: the rest of the events router (already gated on 2026-10-04), the app-side intake events, and Render scaling.

## Threat model

1. **A bored or hostile visitor with curl.** `POST /api/events` is public. The rate limit is 600 req/min/IP × 50 events/batch, so one IP can write about 30k rows a minute. This person can shape anything the readout prints.
2. **A rival creator or a troll inflating or poisoning the episode scoreboard.** The goal is to make Kenneth read the wrong episode as the winner.
3. **Kenneth's own terminal.** The readout prints server data, which can be attacker-written, straight to stdout.

## Builder's three questions

**(1) Is anything new opened on the public write path compared with today's cleanProps? No.** Before this diff, cleanProps (events.js:205-222) already let any 200-char string under the key `via` into the props of any event. scrubVia (events.js:95-101) runs after cleanProps and fitCheckProps, and it can only delete. Keys are trimmed by `str(k,40)`, so `" via "` collapses to `via` before the check, which leaves no bypass by key spelling. A JS `$` with no `m` flag does not match before a trailing `\n`, so `kenneth-ep6\n` is rejected. Uppercase, `-ep0`, `-ep01`, `-ep1000` and control bytes are rejected too (verified). On the client, index.html:1036-1040 does a regex test and an object property set, with no DOM sink and no new third-party egress. The net effect on the write path is strictly tighter.

**(2) Does the self-join need an index on (name, anon_id, created_at)? No.** The `first_touch` CTE is a range scan on `events_name_created_idx (name, created_at desc)`, then a heap filter on `props ? 'via'`, then a sort. The join predicate `e.anon_id = ft.anon_id and e.created_at >= ft.t0` is exactly the shape of `events_anon_created_idx (anon_id, created_at)`. A nested loop with an index range per anon gets you there, and `e.name in (...)` is a cheap heap filter over one person's handful of rows. Adding `name` as the leading column would make it worse for this join, not better. If landing_view volume ever gets large, the useful index is a partial one, `on events (anon_id, created_at) where name='landing_view' and props ? 'via'`. Pre-beta, add nothing.

**(3) Is the forgeability limit honestly stated? Partly.** The comment (events.js:441-442) and the readout footer (via-readout.mjs:36) both say forgeable, which is right. The framing "small counts are directional" is wrong, though (P3-1): large counts and conversion ratios can be forged just as easily. Beyond inflation, two real issues come up, and both are confirmed below: unbounded cardinality (P2-1) and legacy unvalidated rows reaching the terminal (P2-2).

## Other checks

- **Route ordering / shadowing: clean.** `router.post('/')` and `router.get('/via')` differ in method. The router has no `/:param` route, and nothing else is mounted under `/api/events` (server.js:200). `adminOnly` fails closed (503 unset, 403 wrong) and compares in constant time over sha256. It runs before the DB check.
- **Interval cast: safe.** `($1 || ' days')::interval` binds `String(days)` as a parameter, and `days` is already an int. It is the same pattern `/funnel` and `/fitcheck` use in prod. There is no injection.
- **Days clamp: safe.** `parseInt` followed by a clamp to [1,365] works. `?days=-5` becomes 1 and `?days=1e9` becomes 1. `?days=a&days=b` arrives as an array, parseInt reads `"a,b"`, and the fallback is 30. One cosmetic quirk: `?days=0` gives 30, not 1, because `0 || 30` is 30. This is not a security issue.
- **Re-validate via in SQL as defense in depth: yes.** See P2-2. It costs one clause.

## Findings

### P2: fix before the first episode link ships

#### [P2-1] Unbounded distinct `via` values: the admin response and server memory are shaped by the attacker

- **Where:** `server/routes/events.js:94` (VIA_RE source part `[a-z0-9]{2,16}`), `:468-469` (`group by ft.via order by ft.via`, no LIMIT). The consumer is `via-readout.mjs:27-34`.
- **What:** The regex limits the shape but not the cardinality. There are about 8e24 legal source strings × 999 episodes. Each forged `landing_view` with a fresh `via` and a fresh `anonId` becomes one output row. `q()` loads the whole result into Node memory, and `res.json` serialises it in one piece.
- **Scenario:** One IP posts 50 unique-via landing_views per request at the cap, which is about 43M rows a day. The next time Kenneth runs the readout, Postgres sorts and groups the whole window, the single Render process builds a JSON array of millions of rows (memory spike, possible OOM taking down the whole API, LLM routes included), and the terminal floods so the real episodes scroll away. Even a few hundred junk rows bury the real 6 episodes.
- **Fix (S):** The source part is something Kenneth controls, so allowlist it on write and cap it on read.
  ```js
  // events.js, near VIA_RE
  const VIA_SOURCES = new Set((process.env.VIA_SOURCES || 'kenneth').split(',').map(s => s.trim()).filter(Boolean));
  // in scrubVia, after the regex test:
  if (props.via && !VIA_SOURCES.has(props.via.slice(0, props.via.lastIndexOf('-ep')))) delete props.via;
  ```
  ```sql
  -- /via query: bound the output regardless
  group by ft.via
  order by landed desc, ft.via
  limit 200
  ```
  Return `truncated: rows.length === 200` so the readout can say so. Mirror the allowlist in the SQL as well (see P2-2), so rows written before the allowlist existed are covered.
- **Effort:** S.

#### [P2-2] /via trusts stored `via` unvalidated: legacy rows can reach the readout and print raw control bytes to the terminal

- **Where:** `server/routes/events.js:450-453` (`props->>'via'` selected, filtered only by `props ? 'via'`). The sink is `via-readout.mjs:30` (`row.via.padEnd(16)` → `console.log`).
- **What:** scrubVia protects only rows written after deploy. Before 7582d2f, any caller could store `landing_view` with `props.via` set to any trimmed 200-char string, control characters included: `str()` trims but does not strip `\x1b`, and jsonb stores `\u001b`. The window reaches back 365 days. The readout parses the JSON and prints `via` raw. `\x1b` sequences survive the round trip, which allows screen clears, cursor moves that overwrite or forge rows, title changes, OSC 8 links, and an OSC 52 clipboard write on terminals that honour it.
- **Scenario:** Before merge, someone posts `{"name":"landing_view","anonId":"x","props":{"via":"\u001b[2J\u001b[Hkenneth-ep3    4210   900 ..."}}`. After deploy, Kenneth runs the readout, the screen is wiped, and a fabricated "winning episode" row is drawn in its place. He may then pick which content to double down on from a number that was forged. Likelihood is low, because the client never sent `via` before this change, so only a deliberate forger has these rows. Run the SELECT below once to find out.
- **Fix (XS, both sides):**
  ```sql
  -- events.js:453, replace `and props ? 'via'`
  and props->>'via' ~ '^[a-z0-9]{2,16}-ep[1-9][0-9]{0,2}$'
  ```
  ```js
  // via-readout.mjs, before printing
  const safe = s => String(s).replace(/[^a-z0-9-]/g, '?').slice(0, 24);
  // use safe(row.via) everywhere row.via is printed
  ```
  One-time check (read-only, run it yourself): `select count(*) from public.events where name='landing_view' and props ? 'via';`. Expect 0 before deploy.
- **Effort:** XS.

### P3: backlog

#### [P3-1] Forgeability is understated: conversion ratios are forgeable too, and no column survives forgery

- **Where:** `events.js:441-442`, `via-readout.mjs:36`.
- **What:** "Treat tiny counts as directional" suggests that large counts can be trusted. They can't. One curl loop writes `landing_view(via=X)`, `landing_cta_click`, `intake_start` and `intake_complete` under the same anonId, so landed, start/landed and done all inflate together, at any volume. The fitcheck route already found the answer to this (events.js:392-395): split out rows where `user_id is not null`, which needs a real verified account and costs the forger far more.
- **Fix (XS):**
  ```sql
  count(distinct e.anon_id) filter (where e.name = 'intake_complete' and e.user_id is not null)::int as intake_complete_signed_in
  ```
  Reword the footer to: "Every column is forgeable by anyone with curl at any volume; intake_complete_signed_in is the only column that needs a real account." Separately, and not as a security point: first touch is computed only inside the window, so a person whose real first touch fell before the window gets credited to a later via.
- **Effort:** XS.

## Not checked

- Live Neon data. I did not query whether pre-deploy rows with `via` exist; the read-only SELECT is in P2-2.
- That the app's intake events really share `altego.anonId` with the landing page (a correctness issue, not security).
- EXPLAIN on real volume. Question (2) is answered from index shape, not a plan.
- GitHub Dependabot, code-scanning and secret-scanning alerts. The diff adds no dependencies, and I made no `gh` calls.

## For Vision (knowledge-gap topics)

- Treating stored data as untrusted on the READ side: why validation at write time does not cover rows written before the validator existed, plus terminal escape-sequence injection (ANSI/OSC) when CLI tools print server data  [ultron alt-ego 2026-10-08 P2]

## Next pass

Re-gate the P2 fixes as a diff, along with the readout's `safe()` wrapper. When Render scales past one instance, revisit the in-process rate limiter, which then stops capping the forge volume behind P2-1.

## Security-ledger lines (parent: append to areas/learning/security-ledger.md)

- 2026-10-08 | alt-ego (feat/via-attribution @7582d2f) | unbounded attacker-chosen GROUP BY cardinality on admin readout (/api/events/via, no LIMIT, ~8e24 legal via values) | open | P2-1; fix: VIA_SOURCES allowlist on write + mirror in SQL + LIMIT 200 order by landed desc
- 2026-10-08 | alt-ego (feat/via-attribution @7582d2f) | read path trusts stored props.via; pre-deploy free-string rows (control bytes allowed by cleanProps) reach via-readout.mjs console.log = terminal escape injection | open | P2-2; fix: SQL regex re-validate + readout charset scrub
- 2026-10-08 | alt-ego (feat/via-attribution @7582d2f) | ?via= capture on public POST /api/events | false-positive | scrubVia only deletes, runs after cleanProps/fitCheckProps; key-trim, trailing-\n, case, ep0/ep01/ep1000 all rejected; write path strictly tighter than before

---

## Re-gate: a4cad53 (ANVIL, 2026-10-08) — verdict SHIP

Fix diff `7582d2f..a4cad53` (index.html, server/routes/events.js) plus `os/altego/attribution/via-readout.mjs`. ANVIL verified this pass itself, without a fresh ultron run. The fix stays inside the admin-only read path and the existing write-side scrub: adminOnly, auth, secrets and the insert are unchanged.

- **P2-1 CLOSED.** The `VIA_SOURCES` allowlist (`kenneth|altdotego|test`) caps distinct values at 3 x 999. The same pattern is the SQL predicate. The query uses `limit $3` (201), slices to 200 and sets `truncated`. The pattern is built from constants only, so the regex has no injection surface.
- **P2-2 CLOSED.** The SQL check `props->>'via' ~ $2` replaces `props ? 'via'`. Postgres ARE `$` without the `n` flag anchors at end of string, so a trailing `\n` fails there as well as in JS. The readout passes every value through `clean()` before printing and before the views lookup. In node, the anchors reject a trailing newline, ESC, uppercase, ep0, ep1000, a prefix or suffix on the source, and an unknown source.
- **P3-1 CLOSED.** The `intake_complete_signed_in` column was added and the footer now says ratios can be faked. `?days=0` clamps to 1.
- **New P3 (backlog):** the source list now lives in two places, `VIA_SOURCES` in events.js and the literal regex in index.html:1039. If a source is added on one side only, links for it fail silently: the client drops the value and the counts read 0. Add a comment in index.html that points to `VIA_SOURCES`, or serve the list from one place.
- **Still Kenneth's (read-only, prod):** `select count(*) from public.events where name='landing_view' and props ? 'via';`. The read side now filters, so a non-zero count is informational and no longer a blocker.

---
agent: vision
query: PostgREST `.or()` filter injection — unescaped search needle breaks the filter grammar; why %/_ escaping alone is insufficient; safe parameterization
date: 2026-07-03
mode: dossier
domain: secure-coding
top_finding: supabase-js `.or()` appends the filter string RAW into the query params; the client's URL-encoding is transport-transparent (PostgREST percent-decodes before grammar parsing), so the only real boundary is app-layer sanitization — escaping only %/_ leaves the grammar chars , . : ( ) live, and a comma injects a new OR condition.
applies_to: [auctus, general]
connects_to: [supabase, propsignal-ai, postgres-security-definer-search-path-postgrest, supabase-rls, input-validation-vs-output-encoding]
---

# PostgREST `.or()` filter injection

## Mode
Dossier — a deep file on one concrete vuln class, grounded in reading the actual `postgrest-js` source, both of Kenneth's affected codebases, an empirical URL-encoding test, and the two Ultron audits that raised and closed it (ledger 2026-06-30 P2 / 2026-07-01 fixed).

## Answer
supabase-js's `.or(filterString)` takes a string in PostgREST's own filter grammar and appends it **verbatim** to the request — `this.url.searchParams.append(key, '(' + filters + ')')` (postgrest-js `PostgrestFilterBuilder`, verified in 1.21.4 and unchanged in 2.106.2). It performs **zero sanitization** — postgrest-js's sibling `.filter()` even carries a docstring: *"`operator` and `value` are used as-is… You also need to make sure they are properly sanitized."* When you interpolate a user's search needle into `company.ilike.%${needle}%,dm_name.ilike.%${needle}%`, the needle sits inside PostgREST's grammar, where `,` separates conditions, `.` separates `column.operator.value`, and `()` group boolean logic. A needle of `acme,score.gte.0` becomes a **new injected OR condition**. Escaping only the LIKE wildcards `%`/`_` does nothing about this, because those are Postgres `LIKE`-pattern metacharacters — a different layer entirely from PostgREST's URL filter grammar. The correct fix is to neutralize the **grammar** characters (`, . : ( )`, plus `*` `"` `\`) at the app layer — which is exactly what leadgen-enterprise's shipped `sanitizeNeedle()` does, and it is complete. PropSignal has the same pattern with a weaker denylist that closes the logic-injection breakout but leaves the `_` wildcard open.

## How it works

**Two different escaping layers, commonly conflated:**

- **Layer A — PostgREST URL filter grammar.** Horizontal filters are query params like `?company=ilike.%acme%`. Boolean logic uses `?or=(cond1,cond2)`. Inside that string the reserved separators are `,` (between conditions), `.` (between `column`, `operator`, `value`), `:` (used in a few positions), and `()` (grouping / `in.(…)` value lists / negation). PostgREST's own guidance: values containing these reserved characters must be **double-quoted** (e.g. `col=in.("a,b","c")`) or percent-encoded to be read as literals.
- **Layer B — Postgres `LIKE`/`ILIKE` pattern.** Inside the *value* of an `ilike` filter, `%` matches any string and `_` matches any single character. To match a literal `%` or `_` you escape it with backslash (`\%`, `\_`) — Postgres's default `LIKE` escape char.

Escaping `%`/`_` fixes Layer B only. It does not touch Layer A. The `.or()` injection is a **Layer A** break, so `%`/`_` escaping is orthogonal to it — necessary for wildcard/DoS hygiene, insufficient for the injection.

**Why the client's URL-encoding is not a boundary.** I checked empirically: `URLSearchParams.append("or", "(company.ilike.%acme,score.gte.0%…)")` serializes the comma to `%2C`, parens to `%28/%29`, `:` to `%3A`, `%` to `%25` — but leaves `.`, `_`, `*`, `-` bare. That percent-encoding is **transport-transparent**: PostgREST percent-decodes the query string *before* it parses the filter grammar, so `%2C` arrives as a logical `,` and is interpreted as a condition separator. The attacker's reserved chars reach the grammar parser verbatim regardless of client encoding. Transport encoding is therefore never the defense — only semantic sanitization at the app is [postgrest-js source; empirical Node test 2026-07-03].

**The exploit path (leadgen, pre-fix, `supabaseStore.ts:35-42`):**
1. Needle escaped `%`/`_` only, interpolated into `.or("company.ilike.%${esc}%,dm_name.ilike.%${esc}%")`.
2. Attacker sends `search = acme,score.gte.0` (or `),status.eq.won,(` etc.).
3. Result string: `company.ilike.%acme,score.gte.0%,dm_name.ilike.…` → PostgREST reads `score.gte.0` as an **extra OR condition**, or the parens let the attacker restructure the boolean tree.
4. Impact: query-logic tampering (widen/narrow the result set beyond the intended two-column search) and a **DoS lever** — a crafted predicate can force an expensive sequential scan against the 50k-row `leads` table, bypassing the trigram GIN indexes the search was designed to hit. Because the fixed columns/operators are a prefix the attacker can't move, they cannot pivot to a *different table* — the injection is bounded to the `or` predicate on the current query — and post org-scoping fix it stays within the caller's tenant. It is a within-query logic-injection + DoS class bug, not a cross-tenant read.

**Why the comma is the primary breakout, and what else matters:** `,` (add condition) and `()` (restructure boolean tree / open an `in.(…)` list) are the two logic-injection primitives. `.` and `:` in *value position* — once `,` and `()` are gone — are literal characters (PostgREST has already consumed the fixed `column.operator.` prefix), so they are not standalone breakouts, but stripping them is correct defense-in-depth and required if you take the double-quote route (where a raw `"` or `\` would break out of the quotes instead).

## How this applies to Kenneth's stack

**leadgen-enterprise (SaaS Lead-Gen Enterprise / "LeadSignal") — the real hit.** This is not hypothetical; it's ledger 2026-06-30 P2 → 2026-07-01 fixed. The shipped fix, `sanitizeNeedle()` in `lib/leads/supabaseStore.ts:42-49`:

```
raw.trim()
  .replace(/[,.():*"\\]/g, " ")   // strip PostgREST grammar chars
  .replace(/[%_]/g, m => `\\${m}`) // escape LIKE wildcards
  .replace(/\s+/g, " ").trim()
```

**Verdict: complete for the injection class.** It strips every PostgREST grammar separator (`, . : ( )`) plus `*` (ilike/embed wildcard alias), `"` and `\` (would only matter under the quoting approach, stripped here as belt-and-suspenders), and escapes both `LIKE` wildcards. The ordering is correct: it strips `\` in the first pass *before* introducing `\` as an escape in the second, so no user backslash survives to corrupt the escape. After sanitization the needle can contain only non-reserved characters, so it can neither break out of the `ilike` value into filter grammar nor inject a wildcard. The only cost is search *fidelity* — a user searching `"3.5 acres"` loses the dot (`3 5 acres`) — a UX tradeoff, not a security gap. The 2026-07-01 live cert independently re-verified this line as fixed. **Nothing to do here except note the fidelity tradeoff** if precise-substring search ever becomes a product requirement (then switch to the double-quote-the-value approach, keeping the `"`/`\` strip).

Note the layered posture that makes even a *future* regression low-blast-radius: after the P0-1 fix the query runs through `serverClient()` (anon key + session JWT → RLS-scoped `authenticated` role) with an explicit `.eq("org_id")` belt, and 2026-07-01 proved tenant isolation live. So a re-introduced needle bug would tamper only within the caller's own org. That is the correct order of defenses: RLS is the tenant boundary; needle sanitization is the query-integrity boundary; they are independent.

**PropSignal — same class, weaker fix (recurs, per the task).** `web/app/(app)/crm/page.tsx:36-40` runs the identical pattern:
```
const safe = q.replace(/[%,()*]/g, " ").trim();
query = query.or(`name.ilike.%${safe}%,email.ilike.%${safe}%,phone.ilike.%${safe}%`);
```
This strips `% , ( ) *`. It **does** remove the two logic-injection primitives (`,` and `()`), so the OR-injection breakout is closed — PropSignal is not exploitable for the leadgen-class logic tamper. But it is a denylist-by-omission and leaves two residuals: (1) `_` is neither stripped nor escaped, so a caller can inject single-char `LIKE` wildcards (minor: broadens matching / mild scan cost, RLS-scoped to their own org per the page's `crm_contacts_select` comment); (2) `.` `:` `"` `\` pass through as value literals (not breakouts, given `,`/`()` are gone). **Recommended action: port leadgen's `sanitizeNeedle()` verbatim into PropSignal** — one shared helper, allowlist-grade completeness, closes the `_` wildcard, and removes the fragility of a hand-enumerated denylist that a future reviewer has to re-audit char-by-char. Low effort, and it kills the "same bug, two codebases, two different partial fixes" drift.

**Alt. Ego (Next.js + Supabase).** Not currently hit, but the identical footgun is one search box away. Any Astra/Higher-Self/Brotherhood surface that lets a user free-text search a Supabase table via `.or()`/`.filter()`/`.textSearch()` inherits this exactly. Bake the shared `sanitizeNeedle()` into the Alt. Ego data layer *before* the first search feature ships — this is the cheapest possible time to close it.

**General rule for the stack:** treat any `.or(...)`, `.filter(column, op, value)`, or raw `.textSearch(query)` string as a **SQL-injection-adjacent sink**. The supabase-js `.eq/.gte/.ilike(col, val)` *builder methods* are safe (they append `col=op.value` with the value in its own slot — no grammar to break), so prefer splitting an OR into explicit builder calls where possible; reach for the string form of `.or()` only when you must, and never interpolate raw user input into it.

## How this connects to the wiki
- Strengthens: `[[supabase]]` — adds a third recurring Supabase footgun alongside "service_role bypasses RLS"; this one is client-side query construction, not RLS config.
- Strengthens: `[[propsignal-ai]]` — documents an unlogged same-class instance in the CRM search path; the weaker `safe` denylist should be brought up to leadgen's bar.
- Strengthens: `[[postgres-security-definer-search-path-postgrest]]` (Vision, 2026-06-20) — that brief covered the PostgREST *server/RPC* trust surface; this covers the PostgREST *client filter-string* surface — same protocol, opposite end of the wire.
- Strengthens: `[[input-validation-vs-output-encoding]]` (Vision, 2026-06-06) — textbook example of "escape for the right layer": `%`/`_` escaping is correct output-encoding for the wrong (LIKE) layer while the real sink is the (PostgREST grammar) layer above it.
- New page worth writing: `[[postgrest-filter-injection]]` — a concept page generalizing the two-layer grammar/wildcard distinction and the "`.or()`/`.filter()`/`.textSearch()` are string sinks" rule, so Ultron can cite one page across future audits instead of re-deriving.

## Where we're uncertain
- **Docs not re-fetched this session.** postgrest.org and postgresql.org were both blocked by network policy (ECONNRESET / domain-not-verifiable) on 2026-07-03. The load-bearing mechanism (raw append, no client sanitization) is verified directly from `postgrest-js` **source** (the strongest primary) plus the empirical Node encoding test; the PostgREST reserved-char rule and Postgres `LIKE` backslash-escape semantics are cited from established spec behavior, not a re-read this session. Worth a confirming read next time the network allows.
- **`:` and `.` breakout claims.** I assess `.`/`:` as non-breakouts *once `,` and `()` are stripped* (value-position literals). This is reasoned from the grammar, not from a live PostgREST fuzz. `(inference)` — high confidence given the fixed `column.operator.` prefix, but a 10-minute live fuzz against the leadgen dev project (send `.`, `:`, nested `()` needles pre-sanitizer) would convert it to certainty and is the honest way to close it.
- **PropSignal RLS scope of the CRM search.** I took the page's own comment ("RLS `crm_contacts_select` scopes to the caller's org, no org_id filter sent") at face value; I did not re-verify PropSignal's CRM client isn't a service-role client. Given prior PropSignal audits flagged service-role bypass as a P0 elsewhere, confirm this specific page uses the RLS-bound client before relying on "injection stays in-org."
- **postgrest-js version drift.** Verified the raw-append behavior in 1.21.4 (leadgen) and confirmed the same in the 2.106.2 docstring (PropSignal); I did not diff every intermediate release, but the `.filter()` "sanitize it yourself" contract has been stable across the 1.x→2.x line.

## If Kenneth wants to push further
- **One-liner hardening: prefer builder methods over string `.or()`.** Where an OR is over the *same* value across columns, some cases can be expressed with a Postgres generated `search_text` column + a single `.ilike("search_text", ...)` (builder form, value-slotted, no grammar) — killing the string sink entirely and letting one GIN index serve the search. Worth a look for both leadgen and PropSignal.
- **Ask Ultron to grep the whole fleet for the sink.** `\.or\(|\.filter\(|\.textSearch\(` across leadgen, PropSignal, and Alt. Ego, each hit checked for raw interpolation — a 20-minute sweep that turns "we fixed two" into "we know the fleet's clean," and a good candidate for a standing pre-deploy check.

## Sources

Accessed 2026-07-03. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **postgrest-js source, `PostgrestFilterBuilder.js`.** `C:\Users\lionelke\Downloads\saas-lead-gen-enterprise\node_modules\@supabase\postgrest-js\dist\cjs\PostgrestFilterBuilder.js` (v1.21.4) — `.or()` = `searchParams.append(key, '(' + filters + ')')` with no sanitization; `.filter()` docstring: "used as-is… make sure they are properly sanitized." The load-bearing primary. Tier: primary.
2. **Empirical URL-encoding test (Node 2026-07-03).** `new URL(...).searchParams.append("or", …)` → comma serializes to `%2C`, parens to `%28/%29`, `:`→`%3A`, `%`→`%25`; `.` `_` `*` `-` left bare. Confirms transport encoding is not a boundary. Tier: primary (own reproduction).
3. **leadgen-enterprise `lib/leads/supabaseStore.ts`** (`sanitizeNeedle` at :42-49, `.or()` at :66) — the affected + fixed code. Tier: primary.
4. **PropSignal `web/app/(app)/crm/page.tsx`** (:36-40) — same-class instance, weaker denylist. Tier: primary.
5. **Ultron audit — leadgen-enterprise, 2026-06-30** (P2-1 raise). `JARVIS/wiki/raw/agents/ultron/2026-06-30-leadgen-enterprise.md`. Tier: primary (internal).
6. **Ultron audit — leadgen-enterprise PG-5, 2026-07-01** (P2-1 fixed / live cert). `JARVIS/wiki/raw/agents/ultron/2026-07-01-leadgen-enterprise-pg5.md`. Tier: primary (internal).
7. **PostgREST docs — Tables & Views / Horizontal Filtering, Logical Operators, reserved chars.** https://postgrest.org/en/stable/references/api/tables_views.html — `or=(cond,cond)` grammar; reserved chars `, . : ()` require double-quoting/encoding in values. NOT re-fetched this session (network block); cited from stable-branch spec knowledge. Tier: primary (un-re-verified 2026-07-03).
8. **PostgreSQL docs — Pattern Matching (`LIKE`/`ILIKE`).** https://www.postgresql.org/docs/current/functions-matching.html — `%`/`_` wildcard semantics; backslash default escape. NOT re-fetched (network block). Tier: primary (un-re-verified 2026-07-03).
9. **supabase-js reference — `.or()`, `.filter()`, `.textSearch()`.** https://supabase.com/docs/reference/javascript/or — documents the string-grammar form. Tier: primary (from knowledge; not re-fetched).
10. **OWASP — Injection / Query Parameterization Cheat Sheet.** General principle: never interpolate untrusted input into a query language; parameterize or allow-list. Tier: primary (guidance).

### Triangulation notes
- **"`.or()` passes the filter string raw; sanitization is the caller's job"**: triangulated across the postgrest-js source [1] (direct append), the library's own `.filter()` docstring [1], and the empirical encoding test [2] (transport encoding decoded server-side). All three converge — no contradiction; the client library is unambiguously not a sanitization boundary.
- **"Escaping `%`/`_` alone is insufficient"**: triangulated across the two-layer grammar/wildcard distinction (PostgREST filter grammar [7] vs Postgres `LIKE` [8]) and the concrete pre-fix leadgen code [3,5] — the escaped-only version was the exact state Ultron flagged P2. Converges cleanly: the escape targets Layer B, the injection is in Layer A.

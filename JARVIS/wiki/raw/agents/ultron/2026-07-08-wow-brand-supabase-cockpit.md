---
agent: ultron
mode: audit
surface: other
date: 2026-07-08
scope: WOW Brand guest-queue cockpit (bin/wow-cockpit.js + wow-cockpit.html + wow-supabase.js + install cron) and its Supabase backend (project chjcmezyezlwuoteaicx — wow_leads, wow_worklog) — RLS, grants, key posture, injection/SSRF/traversal, secrets hygiene
p0_count: 0
p1_count: 0
p2_count: 2
p3_count: 2
vision_topics: 1
top_finding: Column-scoped anon-write holds today, but the write boundary rests entirely on a column GRANT behind an always-true RLS policy — go service-key-only to collapse the internet-facing PostgREST surface
---

# WOW Brand guest-queue cockpit: security audit — 2026-07-08

## Verdict: GO-WITH-FIXES

Safe to run as an internal localhost tool today. No P0, no P1. The intended security design holds where it counts: the column-scoped anon write **is** enforced, anon cannot delete/insert/escalate, secrets are gitignored and not leaked, and there is no injection, SSRF, or path-traversal in the server. The two P2s are hardening — land them this month, and treat them as **mandatory before this cockpit is ever exposed past localhost** (the moment it leaves 127.0.0.1, the P2 key-posture finding becomes a P1).

## Scope

Audited: `bin/wow-cockpit.js`, `bin/wow-cockpit.html`, `bin/wow-supabase.js`, `bin/install-wow-cockpit-cron.ps1`; Supabase project `chjcmezyezlwuoteaicx` — `list_tables`, `get_advisors` (security), full `pg_policies` + `information_schema.column_privileges` + `role_table_grants` dump, trigger-function security context. Verified `.env.local` is gitignored (`git check-ignore` = hit) and only benign files are tracked under the area.

Not audited: the wow-merge.py sourcing pipeline that produces leads.csv; the contents/provenance of the scraped lead data; performance advisors; live remote PATCH probes against PostgREST (relied on schema/grant inspection + Kenneth's own 401 test).

Access used: Supabase MCP (read-only inspection queries), local file reads, git.

## Threat model

This is a single-operator internship tool on `127.0.0.1:3037`, low-value data (published business info + Kenneth's call notes). Realistic adversaries at this stage:

1. **Opportunistic PostgREST scanner / anyone who obtains the anon key.** The publishable (anon) key is *designed to be public* and the project's PostgREST endpoint is on the public internet regardless of the localhost cockpit. If that key is ever committed, logged, or shared, the whole DB is reachable directly — bypassing the cockpit entirely. Today the key is gitignored and only logged by *type*, so this is latent, not live.
2. **A malicious page in Kenneth's browser** trying to reach `localhost:3037` (CSRF / DNS-rebind) to flip statuses or read the queue.
3. **Poisoned sourced data** — a business's scraped IG handle / outreach text carrying an HTML payload that renders in the cockpit (stored XSS via the untrusted web-scraping pipeline).

Not in the threat model: nation-state, insider-with-service-key (service key isn't deployed).

## Findings

### P0 — fix before next deploy
None.

### P1 — fix this week
None.

### P2 — fix this month

#### [P2-1] Write/read boundary is one always-true RLS policy + a column GRANT; go service-key-only
- **Where:** Supabase `public.wow_leads` policy `wow_leads_update` (`USING (true) WITH CHECK (true)`, roles `{anon,authenticated}`); `wow_worklog` policies `wow_worklog_insert`/`wow_worklog_read` (true); anon SELECT on `wow_worklog` incl. the `note` (call-notes) column. Also `bin/wow-cockpit.js:43-44` (reads/writes both fall back to the publishable key).
- **What:** The column-scoped write **does hold today** — I confirmed via `column_privileges` that anon has `UPDATE` only on `(work, note)` and no table-level UPDATE; INSERT/DELETE have table grants but **no RLS policy**, so PostgREST default-denies them; the `work` column also carries a CHECK constraint (`new|contacted|booked|dead`). So anon *cannot* change business/phone/hook, cannot insert, cannot delete, cannot escalate (answers Q1: boundary enforced, Kenneth's 401-on-`business` test is correct and there is no other path). **But** the only thing stopping a full-row rewrite is the column GRANT — the RLS UPDATE policy itself is `true`. Widen that grant once (a future `GRANT UPDATE ON wow_leads TO anon`, or a Supabase default-privilege reset) and full-row anon write opens instantly with no second gate. Separately, anon SELECT on `wow_worklog` + `wow_leads.note` exposes **Kenneth's call notes** to anyone holding the (designed-public) anon key (answers Q2: it does leak the notes; acceptable only because the key isn't currently exposed and data is low-value).
- **Why it matters:** The cockpit runs **server-side** — the key never touches a browser — so there is zero reason to expose *any* anon read or write on the public PostgREST endpoint. Every anon privilege here is pure attack surface with no functional benefit.
- **Fix (answers Q4 — yes, harden to service-key-only):** Deploy the service key server-side (it's already the preferred key in the loader), then revoke anon entirely. **Order matters** — add the key first or the cockpit 500s on read:
  1. Put `SUPABASE_SERVICE_KEY=<service_role key>` in `areas/internships/wow-brand/.env.local` (already gitignored, server-only, never logged by value). The cockpit auto-switches: `READ_KEY`/`WRITE_KEY` prefer it, `CAN_WRITE` stays true.
  2. Then collapse the anon surface:
  ```sql
  -- anon/authenticated keep nothing; service_role bypasses RLS and does all work
  revoke all on public.wow_leads   from anon, authenticated;
  revoke all on public.wow_worklog from anon, authenticated;

  -- drop the now-unreachable permissive policies (also silences the 2 advisor WARNs)
  drop policy if exists wow_leads_read     on public.wow_leads;
  drop policy if exists wow_leads_update   on public.wow_leads;
  drop policy if exists wow_worklog_read   on public.wow_worklog;
  drop policy if exists wow_worklog_insert on public.wow_worklog;
  -- leave RLS ENABLED on both (deny-all for anon/authenticated is the goal)
  ```
  After this the anon key is inert against these tables — key exposure stops being a breach, and the call-notes leak (Q2) is closed. If Kenneth would rather **not** run a service key at all, the current posture is *tolerable* strictly while it stays localhost-only and the anon key stays unexposed — but that's the weaker option and it must not survive any move off 127.0.0.1.
- **Effort:** S

#### [P2-2] Stored XSS via unescaped `ig_handle` in the detail pane
- **Where:** `bin/wow-cockpit.html:254`
- **What:** Every rendered field is run through `esc()` except `ig`: `href="https://instagram.com/${ig}"` and `@${ig}` insert the handle raw into both an attribute and a text context (only a leading `@` is stripped). `ig_handle` originates from the automated web-scraping pipeline (untrusted web content → `wow_leads` → rendered), so a crafted handle like `"><img src=x onerror=...>` executes in Kenneth's browser against `localhost:3037`.
- **Why it matters:** Self-XSS on a single-user localhost tool is limited, but the payload runs in the cockpit origin — it can read the displayed queue + call notes and drive `POST /api/work`. Cheap to close; the source is genuinely untrusted (answers Q3: this is the one real injection sink — the server-side slug/PostgREST/file paths are all clean, see below).
- **Fix:**
  ```js
  ${ig?`<a class="cbtn" href="https://instagram.com/${encodeURIComponent(ig)}" target="_blank" rel="noopener"><span><small>Instagram</small><br>@${esc(ig)}</span></a>`:''}
  ```
- **Effort:** XS

### P3 — backlog

#### [P3-1] `wow_touch_updated_at` has a mutable search_path
- **Where:** advisor `function_search_path_mutable`; `public.wow_touch_updated_at()`.
- **What:** Function ships without a pinned `search_path`. I confirmed it is **SECURITY INVOKER** (`prosecdef=false`), so it runs as the updating role — no privilege-escalation path. Pure hygiene.
- **Fix:** `alter function public.wow_touch_updated_at() set search_path = '';`
- **Effort:** XS

#### [P3-2] No CSRF/Host check on `POST /api/work`; unbounded `note` free-text
- **Where:** `bin/wow-cockpit.js:96-112`, `65-115`.
- **What:** `/api/work` has no Origin/Host guard. In practice it's **already mitigated**: the server binds `127.0.0.1` only, requires `content-type: application/json` (forces a CORS preflight the server never answers → cross-origin write blocked), and `JSON.parse`-rejects any form-encoded body; GET responses carry no CORS headers so a rebind can't read them either. Separately, `note` is unbounded free-text passed straight to the DB (minor storage/DoS lever). Answers Q3 for the traversal/SSRF angle: `safeSlug` (`^[a-z0-9-]+$`) gates both the outreach file read (`path.join(AREA,'outreach',slug+'.md')` — no `.`/`/` possible) and the PostgREST filter (`encodeURIComponent`); `SB_URL` is env-derived, never request-derived — no traversal, no SSRF.
- **Fix (optional):** add a fail-closed Origin/Host check on `/api/work` if this ever moves past localhost; clamp `note` length server-side (e.g. 4 KB).
- **Effort:** S

## Not checked

- Provenance/content of the scraped lead data feeding `ig_handle`/`outreach_md` (the XSS source) — assumed untrusted, which is the safe assumption.
- Live remote PATCH/DELETE probes against PostgREST with the actual anon key — inferred from grant+policy inspection and Kenneth's confirmed 401 rather than firing writes at the live table.
- `wow-merge.py` sourcing pipeline and performance advisors — out of scope.

## For Vision (knowledge-gap topics)

The recurring mental-model gap here (also live in Alt. Ego, PropSignal, leadsignal): the Supabase anon/publishable key is internet-reachable and not a secret, so a server-side-only app should prefer the service key and revoke anon rather than lean on an always-true RLS policy scoped by column GRANT.

- Supabase authorization layering — how table GRANTs, column-level GRANTs, and RLS policies compose (default-deny vs always-true), why the anon/publishable key must be treated as public, and when a server-side-only tool should be service-key-only with anon revoked  [ultron other 2026-07-08 P2]

## Next pass

Re-audit if the cockpit is ever bound to anything but `127.0.0.1` or put behind a tunnel — the P2-1 key posture and P3-2 CSRF gap both jump a severity level the moment it's network-reachable. Also worth a quick pass on the `wow-merge.py` sourcing pipeline to bound what can land in `ig_handle`/`outreach_md`.

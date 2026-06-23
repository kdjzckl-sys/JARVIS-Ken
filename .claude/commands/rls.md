---
description: Dispatch Ultron to review Supabase RLS across every table — find tables with RLS off or policies that leak across users.
---

# /rls [project]

The whole-project RLS sweep. `/schema` writes one table's policy at creation; this catches everything that slipped past it — tables created elsewhere with RLS never enabled, policies that read fine alone but leak in aggregate, `service_role` reaching the browser, Storage buckets and Realtime channels that forget RLS still applies to them. Read-only: it audits, it doesn't migrate. Run it before Alt. Ego beta and any time real user data lands in a new table, because RLS is off by default on new tables and that default is a data breach waiting on a `select`.

## Read

- `areas/learning/security-ledger.md` — any open RLS findings for the project so they aren't re-flagged.
- The Supabase project: `list_tables` for the full table inventory and current RLS/policy state, and `get_advisors` for Supabase's own security advisories. Note the project ref (Alt. Ego = `oinualxjxvyyysxypdfj`, us-east-1) so the right project is in scope.
- The app's ownership model — how tables key tenancy (`user_id` / FK pattern) — because a correct policy enforces *that* boundary, and a policy that doesn't reference it is decorative.

## Steps

1. Resolve the project. If empty, default to Alt. Ego's Supabase project; confirm the ref before reading. Don't audit the wrong project.
2. Spawn the `ultron` subagent in **audit mode**, scoped to RLS only. Hand it the table inventory, the advisors output, and the ownership model.
3. Ultron walks **every table**: RLS enabled? A policy per operation (select/insert/update/delete)? Does each policy actually key on the ownership column, or is it `USING (true)` theater? Any table with user data and no policy is **P0**.
4. Ultron checks the perimeter RLS forgets: Storage bucket policies, Realtime subscription exposure (it respects RLS — verify it's not bypassed), and whether `service_role` could reach a client bundle anywhere.
5. Ultron ranks findings P0–P3 with the exact policy SQL to fix each — not "add a policy," the policy. If a sensible policy can't be written for a table, the table's shape is wrong — say so.
6. Write the brief to `JARVIS/wiki/raw/agents/ultron/YYYY-MM-DD-<project>-rls.md`, update the ledger, escalate any P0/P1. Report the count of tables with RLS off and the worst leak in one line.

## Rules

- Read-only. This audits; it does not apply migrations. A fix is a `/schema` change or a build-mode pass Kenneth approves — never silently `apply_migration` from a review.
- Every table gets checked. A sampled "looked at a few, seems fine" is not an RLS review.
- `USING (true)` on a user-data table is a finding, not a pass — flag permissive policies, not just missing ones.
- Don't take "RLS is set up" on faith — verify table-by-table against the actual policies.
- Never expose the `service_role` key in the brief or anywhere client-reachable.
- A clean sweep appends nothing to the ledger — report "all tables RLS-enforced" plainly, don't manufacture findings.

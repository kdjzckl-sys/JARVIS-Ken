---
description: Build a full vertical slice on an existing codebase — UI + API + schema wired together, run and verified.
---

# /feature [what]

Add a feature to something that already exists. Ship the whole vertical slice — component, route/server action, query, and migration if the data shape changes — not just the frontend. Read before you write; your code should read like the surrounding code.

## Read

- The files you're touching and one or two neighbors. Match patterns: comment density, naming, idiom, folder layout.
- For data work: the existing Supabase schema / migrations and any RLS policies on the tables involved.

## Steps

1. Restate the feature as a vertical slice: which UI, which API route or server action, which Supabase query, which schema change (if any).
2. Build each layer to match existing patterns. Don't add a dependency the repo already solves another way.
3. If you add a table in production work, write its RLS policy in the same change. Can't write a sensible policy → the schema is wrong; stop and rethink.
4. Validate inputs at the boundary; parameterized queries always; auth check at the top of every route / server action.
5. Run it — `rtk tsc`, `rtk lint`, and exercise the path (start the app or run the test). Report what you ran and what it returned.
6. Close with: Hardened: X, Y. Needs Ultron before deploy: Z (if anything touches auth/payments/RLS/secrets).

## Rules

- One vertical slice, complete. No frontend that calls an endpoint you didn't build.
- Secure by default; Ultron is the gate, not this skill — flag security-sensitive surfaces explicitly.
- Match the codebase, don't reinvent it.
- No fabrication — show the actual run output. "Should work" isn't done.
- No `git push`, no production migration against live Supabase, no deploy without Kenneth's go-ahead.

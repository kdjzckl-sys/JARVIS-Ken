# Routed by JARVIS on chairman's instruction: ultron re-gate Alt.Ego security commits 2026-10-04

**From:** chairman  
**To:** ultron  
**Priority:** normal  
**Date:** 2026-10-04

## What Kenneth said

Friends beta (Alt.Ego) is gated on a security re-audit of commits c1fcbb1..0c00a58 (pushed 2026-10-03). Friends beta deploy window is THIS WEEKEND. Need the gate cleared before executing MONDAY-CHECKLIST.md.

## What ultron should do

Audit commits c1fcbb1..0c00a58 in the Alt.Ego repo (Alt.-Ego-). These commits addressed:
- P0: open redirect
- P0: login CSRF  
- P0: crash cookie
- P0: magic-link fixation
- P2s (misc)

Confirm: (1) all P0s are actually fixed, not just suppressed; (2) no new vulnerabilities introduced by the fixes themselves; (3) any remaining P2+ issues worth blocking the deploy vs. accept-and-patch-post-launch.

Return a clear GO / NO-GO with any blockers named explicitly. If GO, note whether the MONDAY-CHECKLIST step "create read-only altego_metrics role" is sufficient security posture for first-user smoke test.

## Known context

- Auth stack: Next.js App Router + Neon (self-hosted auth seam, NOT Supabase + no RLS — connection string IS the boundary).
- Checklist is in `os/altego/beta-launch/MONDAY-CHECKLIST.md`.
- First user is Kenneth himself (smoke test), then invite-only friends.
- Neon branch `smoke-signup-2026-09-05` (br-soft-field-aybwelfy) still needs deleting — note it but don't block the audit on it.
- server/.env has 5 vars unset (DATABASE_URL, AUTH_SESSION_SECRET, RESEND_API_KEY, AUTH_MAIL_FROM, APP_BASE_URL) — flag if any are deploy-blockers from a security posture perspective.

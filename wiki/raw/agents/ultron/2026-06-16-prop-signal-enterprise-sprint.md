---
agent: ultron
mode: build
surface: streamlit
date: 2026-06-16
scope: PropSignal AI enterprise-ready build sprint — remediate open items from the 2026-05-22/28 and 06-06 audits; verify-then-fix, code over brief
p0_count: 2
p1_count: 3
p2_count: 4
p3_count: 0
vision_topics: 2
top_finding: GROQ + service_role keys still live & unrotated in secrets.toml (P0 — Kenneth's console)
---

# PropSignal AI: enterprise sprint (BUILD MODE) — 2026-06-16

Branch: `ultron/enterprise-sprint-2026-06-16` (commit `96a2370`). Code-first;
this brief is secondary. Re-verified every 10-day-old finding against live code
before touching anything — some assumptions had moved (workflow filenames
changed; migrations now run to 015; a live Supabase advisor surfaced a new
search_path regression).

## Fixed in code (committed)

- **P1-1** `_bootstrap_secrets()` allow-listed (`api/main.py`); service_role read
  lazily from `secrets.toml` inside the one privileged path (`api/supabase_client.py`).
- **P1-2** Streamlit `app.py` localhost guard + NOT-CLIENT-DEPLOYABLE header.
- **P1-3** plaintext password comment removed from `secrets.toml` (local file).
- **P2-1** `requirements.lock` written (pinned); `requirements.txt` kept loose.
- **P2-2** workflows pin `httpx`/`pandas`/`streamlit` (were unbounded).
- **P2-3** CORS fail-closed in production (`api/main.py`).
- **P2 (new)** `migrations/016` pins search_path on 013's two SECURITY DEFINER
  functions — surfaced by the LIVE Supabase advisor, not the static read.
- Hygiene: `*.log` gitignored + 6 tracked logs untracked (scanned clean).
- `DEPLOY.md` enterprise hand-off sheet.

## Needs Kenneth (cannot be done in code)

- **P0-1 / P0-2** rotate GROQ + service_role keys in their consoles, then
  propagate (checklist in the chat response + `DEPLOY.md` §3).
- **P2 (new)** apply `migrations/016` to the live DB — DDL change, not auto-applied.

## Verified still-strong (left untouched)

FastAPI JWKS auth + HS256 rejection + revocation round-trip; the service_role
contextvar fence; RLS pass-through via `make_user_client`; `_authorize_org_run`
cross-org gate; clean git history (GROQ key never committed). Code quality high.

## For Vision (knowledge-gap topics)

Two genuine recurring patterns, not one-off slips:

- Postgres SECURITY DEFINER functions and the `search_path` privilege-escalation class — why every definer function needs a pinned search_path, how the hijack works, and how to make "new function => pin search_path" structural (advisor in CI) rather than a remember-every-time discipline. Migration 013 repeated the exact miss 014 had just fixed.  [ultron streamlit 2026-06-16 P2]
- Supabase RPC exposure of SECURITY DEFINER functions to the `anon`/`authenticated` roles via PostgREST — when EXECUTE should be revoked, when a function should be SECURITY INVOKER, and the info-leak surface of allowlist-probe functions exposed to anon.  [ultron streamlit 2026-06-16 P2]

## Next pass

Re-pull `get_advisors` after migration 016 applies (confirm the two WARNs clear).
Verify the live deployment's env (CORS, ENVIRONMENT flag, cookie scope) matches
DEPLOY.md before the first paying customer — the design is sound; drift is the risk.

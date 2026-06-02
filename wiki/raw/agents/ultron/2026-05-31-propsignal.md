---
agent: ultron
mode: audit
surface: streamlit
date: 2026-05-31
scope: PropSignal AI (C:/Users/lionelke/Downloads/Prop-Signal-AI) — Streamlit dashboard (app.py, db.py, data.py), ingest pipeline, RentCast/Zillow connectors, FastAPI trigger layer (api/), CI workflows, secrets hygiene. Read-only static review; running process not inspected (no shell access).
p0_count: 2
p1_count: 3
p2_count: 3
p3_count: 2
top_finding: Live GROQ_API_KEY sits in .streamlit/secrets.toml and was previously committed to git history (scrubbed but NOT rotated per JARVIS memory) — treat as compromised, rotate now.
---

# PropSignal AI: security audit — 2026-05-31

## Scope

Static read of the PropSignal repo: the Streamlit app (`app.py`, `db.py`, `data.py`), the ingest pipeline (`ingest.py`), the exclusion-gate connectors (`connectors/rentcast.py`, `connectors/zillow_check.py`, `connectors/_config.py`), the FastAPI trigger layer (`api/main.py`, `api/jwt_verifier.py`, `api/rate_limit.py`), the agent LLM layer (`agent.py`), CI workflows, `.gitignore`, `.streamlit/secrets.toml`, and `streamlit.log`.

**Not done:** I could not run shell/git (`Bash` and `PowerShell` both denied this session), so git-history claims about the committed GROQ key rely on existing JARVIS memory, not a fresh `git log -S` this turn. I did not inspect the live process env or the Supabase RLS policies in the dashboard (only the migration-side assumptions in code). The Next.js `web/` tier was not audited beyond what `api/main.py` references.

## Functional state — what Kenneth sees at localhost:8501 right now

**Definitive: he sees the auth password gate, and after unlocking, the yellow "Supabase not configured" setup banner with zero leads.**

Chain of evidence:
- `db.py` reads Supabase creds ONLY via `_read_secret()` → `st.secrets` (lines 35-58). The only `os.environ` use in `db.py` is the `PROPSIGNAL_SECRET_PREVIEW` debug flag (line 85). **There is no `os.getenv` fallback for `SUPABASE_URL`/`SUPABASE_KEY`/`DEFAULT_ORG_ID`.** Env-var injection into the running process cannot supply them.
- `.streamlit/secrets.toml` has `SUPABASE_URL`/`SUPABASE_KEY` commented out (lines 12-13) and no `DEFAULT_ORG_ID` at all.
- `db.is_app_ready()` (lines 65-67) requires `_config()` non-None AND `org_id` set. With URL/KEY commented and org absent → `_config()` returns None → `is_app_ready()` False.
- `app.py:390` renders the banner when `not db.is_app_ready()`; `data.load_leads()` returns an empty DataFrame in that state (`data.py:52-54`); `storage_label()` returns "Not configured".

**Fix (exact):** edit `C:/Users/lionelke/Downloads/Prop-Signal-AI/.streamlit/secrets.toml` — uncomment and fill the two Supabase lines with the real service_role key from the Supabase dashboard, then create/seed an org and paste its UUID:

```toml
SUPABASE_URL = "https://ctfyjzubcfxqomfndkhc.supabase.co"
SUPABASE_KEY = "<service_role key from Supabase dashboard → Settings → API>"
DEFAULT_ORG_ID = "<uuid printed by the seed step below>"
```

To mint the org + get the UUID:
```
python -m scripts.seed_supabase --create-org "Demo"
```
Copy the printed `DEFAULT_ORG_ID` into secrets.toml, then restart the app (Streamlit hot-reloads secrets on save in most builds, but a restart is the reliable path).

Note: the project URL `ctfyjzubcfxqomfndkhc.supabase.co` is the commented-out value already in the file — confirm it's still the live project before pasting.

## Threat model

Who realistically attacks this at a solo-founder, pre-first-paying-client stage:

1. **The screenshare / demo leak.** Kenneth demos this to an Auctus prospect. The most likely "breach" is not an attacker — it's the app or a commit putting a live key (GROQ, eventually service_role) somewhere visible. The biggest exposure today is the GROQ key in a tracked-history file.
2. **The over-privileged Streamlit deployment.** PropSignal is a public-by-default Streamlit app behind one shared password. Once that password leaks (it's in a client SOW, a Slack message, a shared screen), anyone reaches a UI wired directly to a `service_role` key scoped only by a single hardcoded `DEFAULT_ORG_ID`. That's the realistic "competitor or curious user pulls all leads" path — and if PropSignal ever serves more than one client org from one deployment, the Streamlit side has no per-tenant isolation at all.
3. **Quota-drain / scrape bot.** Opportunistic bot finds the public Streamlit URL, brute-forces or guesses the shared password, fires agent searches to burn the Groq free tier or scrape lead PII (owner names + phones).

Note who is NOT a credible threat: nation-state, sophisticated chained exploits. Calibrate fixes accordingly.

## Findings

### P0 — fix before next deploy

#### [P0-1] Live GROQ_API_KEY in secrets.toml, previously committed to git history, not yet rotated
- **Where:** `.streamlit/secrets.toml:5` (`GROQ_API_KEY = "gsk_2abOmUNat9..."`). JARVIS memory (`project_autocommit_stop_hook.md`): "GROQ key scrubbed from history but still needs rotating in GROQ console."
- **What:** The key is gitignored *now* (`.gitignore:11`), so it isn't tracked at HEAD. But per memory it was committed earlier and only scrubbed from history. A scrub rewrites refs you control; it does not invalidate the credential, and any clone/fork/CI cache taken before the scrub still holds it.
- **Why it matters:** A scrubbed-but-unrotated key is a live credential an attacker may already have. Free-tier Groq today, but it's the same hygiene failure that bites when it's a service_role key tomorrow.
- **Fix:** Rotate in the Groq console (revoke `gsk_2abOmUNat9...`, issue a new key), paste the new value into `secrets.toml` only. Then verify the old key is truly gone from history: `git log -p -S "gsk_2abOmUNat9" --all` should return nothing. **I could not run this command this turn (shell denied) — confirm it yourself or re-dispatch me with Bash enabled.**
- **Effort:** XS

#### [P0-2] Streamlit app holds service_role + single hardcoded org = no tenant isolation on the dashboard
- **Where:** `db.py:101-112` (`_service_headers` puts `SUPABASE_KEY` as the bearer on every call) + `db.py:46-58` (`org_id` comes from the single `DEFAULT_ORG_ID` secret). Auth is one shared password (`app.py:27-91`).
- **What:** Every Streamlit DB call authenticates as `service_role` (RLS-bypassing) and is scoped to tenant rows ONLY by appending `org_id=eq.{DEFAULT_ORG_ID}` in code (e.g. `fetch_leads` line 132). The `_require_org_id` guard (lines 25-32) is a real, good fail-closed control against a *missing* org filter — but it does nothing against a *wrong/widened* one, because the boundary is application code holding a god key, not the database. Whoever clears the one shared password operates as service_role.
- **Why it matters:** If PropSignal ever runs one deployment for more than one client org, there is no DB-enforced wall between them — only the constant. And a single leaked password (SOW, screenshare, Slack) hands an outsider a service_role-backed UI. This is the structural counterpart to the genuinely good `api/` layer, which correctly pushes everything through per-user JWTs + RLS. The Streamlit path is the soft underbelly.
- **Fix:** Two tiers. (a) **Now / pre-deploy:** treat the Streamlit app as single-tenant-per-deployment and operator-only — never hand the shared password to a client, run one deployment per org, and document that constraint. (b) **Before multi-tenant:** the Streamlit dashboard should move to Supabase Auth + per-user JWT reads (the model `api/main.py` already implements correctly), so RLS — not a `DEFAULT_ORG_ID` constant — is the isolation boundary. `app.py:21` already flags this ("Replaced when Supabase Auth ships"). Don't ship multi-tenant on the current model.
- **Effort:** M (proper fix); XS (the interim operator-only constraint)

### P1 — fix this week

#### [P1-1] `skip_mls_check` lets an authorized caller bypass the pre-MLS exclusion gate entirely
- **Where:** `ingest.py:326` (`if not skip_mls_check:`) wraps the whole RentCast gate; surfaced as a request field in `api/main.py:515` (`DiscoveryRunRequest.skip_mls_check`) and `db.create_discovery_job(..., skip_mls_check)`.
- **What:** The RentCast exclusion gate (good news: it IS wired — see "Landmines" below) is conditional on `skip_mls_check` being false. An owner/admin can flip it and ingest on-market properties straight past the gate.
- **Why it matters:** The pre-MLS guarantee is the product's legal/contractual core (the whole point of retiring the Zillow scrape). A footgun flag that silently disables it can put listed properties into a deliverable that a client's broker license depends on being clean. It's authz-gated (owner/admin only), so not a P0 — but it's a one-field mistake away from a compliance incident.
- **Fix:** Don't remove it (legitimate for backfill of already-vetted feeds), but make it loud: stamp every lead ingested with `skip_mls_check=True` with a `mls_verified=false` column, surface a banner in the UI for any such lead, and log the bypass to `audit_events` with the actor. Consider gating it to owner-only (not admin) and requiring an explicit reason string.
- **Effort:** S

#### [P1-2] `unsafe_allow_html=True` used pervasively with f-string interpolation in app.py
- **Where:** `app.py` throughout (e.g. the storage/LLM status block lines 354-361, the banner 402-410, the diagnostics table 419-430).
- **What:** Streamlit markdown rendered with raw HTML. Today the interpolated values are app-controlled (counts, labels, secret *names*), so there's no live XSS. But `secret_diagnostics()` and the banner interpolate values into HTML, and the pattern invites trouble the moment any user/DB-sourced string (a lead address, an org name) gets dropped into one of these blocks.
- **Why it matters:** Stored XSS path waiting to open. The diagnostics expander is the riskiest because it's adjacent to secret-handling code.
- **Fix:** For the status/label blocks, prefer native `st.metric`/`st.caption` over `unsafe_allow_html`. Where raw HTML is genuinely needed for layout, never interpolate a value that could originate from the DB or a connector without escaping (`html.escape`). Audit each `unsafe_allow_html=True` site for whether its inputs are provably app-constant.
- **Effort:** S

#### [P1-3] Auth lockout is session-state-scoped, not server-side — trivially bypassed
- **Where:** `app.py:45-88`. The 5-attempt / 60s lockout lives in `st.session_state` (`_auth_attempts`, `_auth_lockout_until`).
- **What:** Session state is per-browser-session. An attacker brute-forcing the shared password just drops the session cookie (or hits the app fresh / scripts the WebSocket) and the counter resets. There is no server-side or IP-based throttle at the Streamlit layer.
- **Why it matters:** The shared password is the *only* gate on a service_role-backed app (see P0-2). A session-scoped lockout is security theater against an automated guesser.
- **Fix:** This is genuinely hard to do well inside vanilla Streamlit (no shared server store by default). Realistic options: (a) put the app behind the host's auth (Streamlit Community Cloud SSO / a reverse-proxy basic-auth / Cloudflare Access) so the password gate is defense-in-depth, not the perimeter; or (b) move to Supabase Auth (the P0-2 fix), which gives real server-side rate limiting. Use a high-entropy shared password in the meantime (the current hash is for "propsignal" per the comment on `secrets.toml:7` — change it).
- **Effort:** S (host auth) / M (Supabase Auth)

### P2 — fix this month

#### [P2-1] Default shared password is "propsignal"
- **Where:** `.streamlit/secrets.toml:7` comment: "Password is: propsignal". The committed `APP_PASSWORD_HASH` is the bcrypt of that word.
- **What:** A guessable, named-after-the-product password is the entire perimeter on a service_role app. The bcrypt usage itself is correct (`bcrypt.checkpw`, constant-time, `app.py:68`).
- **Why it matters:** Combined with P1-3 (no real lockout) and P0-2 (service_role behind it), a dictionary guess gets full lead-data access.
- **Fix:** Generate a 24+ char random password, bcrypt-hash it, replace `APP_PASSWORD_HASH`. Treat the password like a secret (don't put it in the SOW body).
- **Effort:** XS

#### [P2-2] Rate limiter and JWKS cache are single-process in-memory; fail-open on unknown limiter
- **Where:** `api/rate_limit.py:139` (module-memory buckets), `:188-193` (unknown limiter name → `return True, 0.0`, fail open); `api/jwt_verifier.py:86` (in-process JWKS cache).
- **What:** Both are correct and well-reasoned for the single-worker `uvicorn` MVP target (the code says so explicitly and documents the Redis migration). The only sharp edge: a typo'd limiter name fails *open* (`_take` returns allowed). `rate_limit_for` does fail loud at import for unknown names (`:250-255`), which mostly closes this — but `_take`'s own fallback is permissive.
- **Why it matters:** Low today (import-time guard catches typos). Becomes real if you scale to multiple workers (effective limit multiplies) — already documented.
- **Fix:** Make `_take`'s unknown-limiter branch fail closed (raise) instead of fail open, since `rate_limit_for` guarantees the name exists by the time `_take` runs. Defer the Redis swap until you have >1 worker.
- **Effort:** XS (fail-closed flip)

#### [P2-3] `streamlit.log` is in the repo working tree
- **Where:** `streamlit.log` at repo root. I grepped it for `gsk_`, `eyJ`, `service_role`, `SUPABASE_KEY`, `Bearer`, `RENTCAST_API_KEY` — **no secrets found** (the logging in `rentcast.py:230` and elsewhere correctly truncates and avoids keys).
- **What:** It's not currently leaking secrets, but it's an app log file living in the working tree. It does not appear in `.gitignore`.
- **Why it matters:** Logs accrete. A future stack trace or a debug line could capture a token, and if the log isn't ignored it rides into a commit. Low now, cheap to close.
- **Fix:** Add `streamlit.log` (and `*.log`) to `.gitignore`. Confirm it isn't already tracked (`git ls-files streamlit.log`) — I couldn't run this (shell denied); if it's tracked, `git rm --cached streamlit.log`.
- **Effort:** XS

### P3 — backlog

#### [P3-1] `requirements.txt` pinning not verified
- **Where:** `requirements.txt` (not read this pass).
- **What:** Streamlit-surface best practice is fully pinned deps (`==`, not `>=`/caret) so a transitive bump can't change behavior under you. Not verified this audit.
- **Fix:** Confirm pins; add Dependabot if the repo is on GitHub.
- **Effort:** S

#### [P3-2] `web/.env.local` read by the API process at boot
- **Where:** `api/main.py:84-105` (`_bootstrap_web_env`).
- **What:** The API reads `NEXT_PUBLIC_*` values out of `web/.env.local`. The code is careful and correct — it explicitly pulls ONLY the two public (anon, RLS-gated) values and comments that it must not pull service_role. No issue, just flagging the cross-tier file read as a coupling to watch.
- **Fix:** None required. If the API ever deploys separately from `web/`, give it its own config rather than reaching into the sibling dir.
- **Effort:** XS

## Landmines from project memory — status

- **RentCast exclusion gate "not yet wired":** STALE / now false. It IS wired. `ingest.py:29` imports `check_exclusion` from `connectors.rentcast`; `ingest.py:331` calls it in the loop with the correct three-state handling (`listed`→exclude, `unknown`→exclude+manual-verify, `not_listed`→eligible). The connector (`connectors/rentcast.py`) is a real implementation against the RentCast Sale Listings API with a fail-safe predicate (`_record_to_status:368`, unrecognized status → `listed`). The one real caveat is P1-1 (`skip_mls_check` bypass). Memory should be updated.
- **Zillow scrape "still live":** STALE / now false. `connectors/zillow_check.py` is fully decommissioned — public entry points `check_listing`/`check_batch` raise `ScrapeDecommissionedError` immediately (lines 112-117, 145-151). Grep across all `*.py` shows zero live importers of the scrape (only docstrings and self-references). The ToS/legal exposure is closed in the active code path. Memory should be updated.
- **GROQ key rotation:** STILL OPEN — see P0-1.

## What's genuinely strong (so the audit isn't all red)

The `api/` FastAPI layer is well-built and is the model the Streamlit side should follow. `api/jwt_verifier.py` does proper local JWKS verification (rejects HS256 to block secret-confusion forging with the anon key, enforces iss/aud/exp/sub-is-UUID, refreshes on kid-miss for rotation). `api/main.py:require_user` layers local verification + a `/auth/v1/user` revocation round-trip + RLS-scoped membership resolution under the caller's own JWT, and fails closed on every misconfig branch. `_authorize_org_run` correctly never trusts a client-supplied `org_id`. The per-user (not per-IP) rate limiter is the right call for a post-auth compute tier and the reasoning is documented. This part would pass review.

## Not checked

- Live `git log -S` for the GROQ key history (shell denied this turn) — P0-1's "scrubbed but in old clones" claim rests on JARVIS memory, confirm directly.
- Whether `streamlit.log` / `secrets.toml` are *tracked* in git right now (`git ls-files`) — shell denied.
- Supabase RLS policies as they actually exist in the project (only the code's assumptions about `dj_modify`, `memberships_select`, `current_org_id()` were visible, in comments).
- The Next.js `web/` tier (auth UI, server actions, `NEXT_PUBLIC_*` bundle exposure).
- `requirements.txt` pinning.
- Runtime process env of the live PID 10440.

## Next pass

1. Re-dispatch me **with Bash enabled** to run the three git verifications (GROQ key history, secrets.toml tracking, streamlit.log tracking) — those are the only open P0/P2 confirmations.
2. Audit the `web/` Next.js tier — it's the user-facing surface for the multi-tenant story and the place where the good `api/` auth model either pays off or gets undermined.
3. Pull live GitHub alerts (Dependabot / secret-scanning / code-scanning) on the repo to fold real findings into the next brief.

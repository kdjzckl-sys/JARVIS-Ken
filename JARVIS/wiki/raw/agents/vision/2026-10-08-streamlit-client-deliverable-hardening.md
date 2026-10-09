---
agent: vision
query: Securing Python/Streamlit client deliverables. Covers unauthenticated-by-default hosting, st.secrets and session-state leakage between users, unsafe deserialization (pickle/joblib), and a minimum hardening checklist for Auctus handoffs.
date: 2026-10-08
mode: concept
domain: secure-coding
top_finding: Streamlit fails open by design. In 1.57.0 the server binds to 0.0.0.0 with no auth, shows full stack traces to the browser, keeps `st.cache_*` global across every user, and caches through pickle. A Streamlit handoff is only safe if each of those defaults is overridden in code, and the most important override is the one OIDC doesn't make for you: an allowlist check on `st.user.email`.
applies_to: [auctus, jarvis]
connects_to: [propsignal-ai, auctus-systems-and-ops, 2026-05-22-ultron-prop-signal-client-readiness, supabase, jarvis, supabase-auth-model]
---

VERIFY: (1) Whether the PropSignal `.venv` starlette 1.1.0 that runs FastAPI :8000 falls inside the PYSEC-2026-248/-249/-2280/-2281 affected ranges. The ledger says the fix is >=1.3.1, but I did not open each OSV record. (2) Whether `st.login` with Google admits any Google account unless the app checks the email itself. Neither docs page says so, which is why this brief treats the allowlist as mandatory.

# Securing Python/Streamlit client deliverables

## Mode
Concept. Kenneth needs one mental model plus a checklist he can apply to every Auctus Python handoff. I read the installed Streamlit 1.57.0 source directly because the docs lag the code in at least two places that matter here.

## Answer
A default Streamlit app has no login. It listens on every network interface (`DEFAULT_SERVER_ADDRESS = "0.0.0.0"  # noqa: S104` in the installed 1.57.0 `starlette_server_config.py`) and sends full Python stack traces to the browser (`client.showErrorDetails` defaults to `"full"`). That is the same fail-open class as the auctus-portal findings: whoever can reach the URL is the owner. `st.session_state` is per-tab and not shared, but `st.cache_data` and `st.cache_resource` are global across all users by default. A cached function that takes no user key will serve one client's data to the next visitor. `st.cache_data`, enforced session state, and any `joblib.load`/`pickle.load` of a model run pickle, which executes arbitrary code on load, so a model file is executable code and not data. Minimum bar for a handoff: OIDC login plus an email allowlist, bind 127.0.0.1 behind a TLS proxy, `showErrorDetails="none"`, no user-scoped data in global caches, skops/ONNX instead of pickle for anything crossing a trust boundary, and pinned Streamlit >=1.54.

## How it works

**1. Unauthenticated by default (the hosting layer).**
- *Bind address.* If `server.address` is unset, `_get_server_address()` returns `config.get_option("server.address") or DEFAULT_SERVER_ADDRESS`, and that default is `"0.0.0.0"` (read from installed 1.57.0 source). Every interface on the box, including LAN, Tailscale and Wi-Fi, can reach port 8501 [7]. The config docs only describe the option as unset by default and don't say this [3].
- *No auth primitive in the server.* Streamlit has no built-in access control. `st.login()` (OIDC; needs Authlib >=1.3.2 via `streamlit[auth]`) handles **authentication, not authorization**. The docs say OIDC "supports authentication, but not authorization" [4]. Neither the concept page nor the `st.login` API reference describes an allowlist or domain restriction, and the official example only checks `st.user.is_logged_in` [4][5]. (inference, unverified against Google's OIDC client config) With a Google OAuth client set to "External", any Google account can complete login, so the app has to check `st.user.email` against an allowlist itself. Treat this as fail-open until proven otherwise.
- *Identity cookie.* It lasts 30 days, the docs say that "is not configurable", and it isn't tied to token expiry. You have to check expiry in `st.user` and call `st.logout()` yourself [4]. `cookie_secret` must be strong and random [5].
- *Community Cloud.* A public repo produces a public app that anyone with the URL can view. The free tier allows only one private app at a time [6]. A public GitHub repo for client work therefore puts the app on the internet.
- *Error surface.* `client.showErrorDetails` defaults to `"full"`, so the full stack trace goes to the browser. The setting accepts `"full" | "stacktrace" | "type" | "none"` [3]. This is how PropSignal's P0-3 leaked partner response bodies [12].
- *Defaults that do hold.* `server.enableCORS` and `server.enableXsrfProtection` are both on by default. Switching CORS off sends `Access-Control-Allow-Origin: *` [3]. `enableStaticServing` is off by default [3].

**2. Session state vs cache: where cross-user leakage actually lives.**
- `st.session_state` is created per browser tab or websocket session and lasts until the tab closes. It is not shared between users [2].
- **The docs say cached values "are available to all users of your app"** [1]. `cache_data` returns a copy per call, while `cache_resource` returns *the same object* to every session, which must be thread-safe [1]. The two leak patterns are:
  (a) `@st.cache_data def load_leads(): ...` called after a login check, with no argument naming the tenant or user. The first user's result is served to every later user.
  (b) Arguments prefixed with `_` are excluded from the cache key [1]. `def q(_conn, user_id)` is fine, but `def q(_user)` collapses every user onto one key.
- `scope="session"` exists in 1.57.0 even though the caching concept page doesn't mention it [1]. I read the source: `cache_data_api.py` and `cache_resource_api.py` key `_function_caches` by `session_id` when `scope != "global"` and clear that entry on disconnect, so it does isolate per session. It is opt-in, and the default is `"global"`.
- (inference) Module-level globals in the script or in imported modules live in the one server process and are shared by all sessions. The threading docs describe the threads but don't state this [8].

**3. st.secrets.**
- Lookup order: the project's `.streamlit/secrets.toml` overrides the global `%userprofile%\.streamlit\secrets.toml`. **Root-level keys are also exported as environment variables**, which means every subprocess inherits them. Keys inside TOML sections are not exported [9].
- The docs' own example `st.write`s a DB password [9]. Anything passed to an `st.*` element is sent to the browser. Secrets stay on the server only as long as no code renders them.

**4. Deserialization.**
- Python docs: pickle "is not secure… It is possible to construct malicious pickle data which will execute arbitrary code during unpickling." They suggest `hmac` signing for integrity. A restricted `find_class` is presented as hedged risk reduction, not as a fix [10].
- scikit-learn: "pickle (and joblib and cloudpickle by extension)… should only be used if the artifact… is coming from a trusted and verified source." For security-sensitive sources it recommends **skops.io** (`get_untrusted_types()` → review → `load(trusted=...)`) and calls **ONNX** the "most secure option", served sandboxed. Pickle-family formats also fail across scikit-learn versions [11].
- OWASP: never unpickle untrusted data, use `yaml.safe_load`, review `jsonpickle.decode`, sign what you deserialize [13].
- Streamlit's own pickle paths: `cache_data` "implicitly uses the pickle module" [1]. With `persist="disk"` it writes pickles under `.streamlit/cache` and loads them back with `pickle.loads(...)  # noqa: S301` (installed source). Anyone who can write to that folder gets code execution on the next cache hit. `runner.enforceSerializableSessionState` also uses pickle [2].

**5. Streamlit's own CVE history (all Moderate or lower, four of five involving paths or files; 3 of 5 Windows-only).**
- CVE-2022-35918 / GHSA-v4hr-4jpx-56gc: custom-component directory traversal, affects 0.63.0 to <1.11.1, CVSS 6.5 [14]. GHSA-8qw9-gf7w-42x5 later corrected that patch [15].
- CVE-2024-42474 / GHSA-rxff-vr5r-8cj5: Windows static-serving path traversal that leaks the user's NTLM hash, fixed in 1.37.0 [16].
- CVE-2026-33682 / GHSA-7p48-42j8-8846: unauthenticated SSRF from a single GET with a UNC path, makes the server open SMB on 445 and send NTLMv2, Windows only, fixed in **1.54.0** [17].
- GHSA-9c6g-qpgj-rvxw: XSS, disclosed 2023 [15].
- Since about 1.5x the server runs on **Starlette + Uvicorn**. Installed 1.57.0 `Requires: ... starlette, uvicorn, itsdangerous`, but the threading docs still say Tornado [8]. Starlette CVEs are therefore now Streamlit CVEs. That includes GHSA-wqp7-x3pw-xc5r (UNC-path SSRF/NTLM in `StaticFiles` on Windows, the same bug class as the Streamlit one) and the 2026 multipart and Range-header DoS series [18].

## How this applies to Kenneth's stack

**The ledger finding is confirmed and narrowed (checked 2026-10-08).** Python 3.14 user site has `streamlit 1.57.0` and `starlette 1.0.0`, and `pip show starlette` reports `Required-by: streamlit` with nothing else. `streamlit` reports `Required-by:` empty. Uninstalling both closes the P3 completely with no collateral: `py -3.14 -m pip uninstall streamlit starlette`, then re-run `pip show` to confirm. 1.57.0 is already past the 1.54.0 SSRF fix, so the only live exposure is the starlette PYSECs.

**New finding, not in the ledger (needs triage).** `C:\Users\lionelke\Downloads\Prop-Signal-AI\.venv` contains `streamlit-1.57.0`, `starlette-1.1.0` and `fastapi-0.136.3`. If FastAPI :8000 runs from that venv, the *production* API sits on starlette 1.1.0, below the ledger's >=1.3.1 fix line. That turns a P3 hygiene item into a question about a served surface. Starlette's multipart DoS (PYSEC-2026-1943, 8.7) and Host-header path poisoning (GHSA-86qp-5c8j-p5mr) hit FastAPI directly. Route this to Ultron / `/deps`: bump starlette through FastAPI's allowed range, then drop `streamlit` from the venv and `requirements*.txt` because the UI is Next.js now. (unverified) I didn't check which interpreter `run_api.py` / `start-local.ps1` actually launch.

**PropSignal is the precedent.** The 2026-05-22 Ultron audit [12] found P0-2, "anyone with the Streamlit URL has full owner access", and P0-3, stack traces leaking partner bodies. Those are mechanisms §1 and the `showErrorDetails` default above. The repo still loads every secret from `.streamlit/secrets.toml` (gitignored, verified with `git check-ignore`). Its keys include `SUPABASE_KEY` (service_role, per the audit) and an `APP_PASSWORD_HASH`. That file is now a fossil config path feeding a non-Streamlit stack (`api/main.py`, `db.py`, `connectors/_config.py`). It isn't a vulnerability, but it's a naming trap: anyone who later runs `streamlit run` from that folder will have every root-level key exported to `os.environ` [9].

**The auctus-portal parallel.** The portal kept repeating one shape of finding: layout-as-auth-gate (P0), a rate-limit key built from spoofable `X-Forwarded-For` (les-00007), and config that fails open under a `NODE_ENV` check. Streamlit has the same three shapes:
- *Layout-as-gate* ≈ `if not st.user.is_logged_in: st.login(); st.stop()` with no `st.user.email in ALLOWED` check. The page renders for any authenticated stranger.
- *Spoofable headers.* Behind a proxy, never trust `X-Forwarded-*` for identity or rate limits unless the proxy strips and overwrites them. Same rule as les-00007: fail to a constant bucket, never clamp toward the leftmost entry.
- *Fail-open config.* Every unset Streamlit key resolves to the permissive value. Write `.streamlit/config.toml` explicitly and assert on it at startup, per [[2026-09-08-fail-closed-configuration-design]].

**Minimum hardening checklist for any Auctus Python/Streamlit handoff (ship-gate; Ultron audits against it):**
1. **Pin** `streamlit>=1.54.0` (Windows SSRF) and a starlette at or above the current advisory fix in a lockfile. Run `pip-audit` in CI, per [[2026-07-15-dependency-supply-chain-lockfile-scanners]].
2. **Bind** `server.address = "127.0.0.1"` behind a TLS reverse proxy, or use a managed host. Never leave 0.0.0.0 on a client box. Set `server.headless = true` and `browser.gatherUsageStats = false`.
3. **Authn + authz.** Use `st.login` (OIDC) and then an explicit allowlist (`st.user.email` against a secrets list, compared after normalization). Reject on a missing or unverified email and fail closed. Restrict the IdP client to "Internal" or the client's tenant where possible. Handle the 30-day cookie yourself by checking token expiry.
4. **Errors.** `client.showErrorDetails = "none"` and `client.toolbarMode = "viewer"`. Log server-side with redaction, per [[2026-09-11-structured-logging-redaction-by-construction]].
5. **Caches.** Any cached function that touches per-user or per-tenant data either takes the tenant or user id as a non-underscored argument or uses `scope="session"`. No PII in `cache_resource`. No `persist="disk"` on a shared or writable host.
6. **Secrets.** Use the host's secret store, never a committed `secrets.toml`. Keep high-value keys inside a TOML section so they don't land in `os.environ`. Never pass a secret to an `st.*` element. Never ship a service_role key to a UI process, per [[2026-09-22-least-privilege-secret-loading-in-process]].
7. **Deserialization.** Models ship as skops (with reviewed `trusted=` types) or ONNX. If pickle or joblib is unavoidable, load only artifacts built in the client's own pipeline, with an HMAC or SHA-256 checked against a pinned manifest before `load`. Never put `file_uploader` → `pickle`/`joblib`/`yaml.load` in the app. Record the scikit-learn, numpy and Python versions alongside the model [11].
8. **Uploads.** Lower `server.maxUploadSize` from its 200 MB default. Parse uploads with safe readers only (`pd.read_csv`, `openpyxl` read-only), never `pd.read_pickle`.
9. **Visibility.** Community Cloud only from a private repo (the free tier allows one private app), or don't use it for client data at all.

## How this connects to the wiki
- Strengthens: [[propsignal-ai]] / [[2026-05-22-ultron-prop-signal-client-readiness]]. P0-2 and P0-3 are Streamlit defaults (0.0.0.0, no auth, `showErrorDetails="full"`), not one-off bugs, and they will recur in every Streamlit handoff unless overridden.
- Strengthens: [[auctus-systems-and-ops]]. The handoff checklist belongs in the Auctus deliverable standard.
- Strengthens: [[jarvis]]. That page lists 8501 (Streamlit) as an in-use port. If anything still listens there, it's on 0.0.0.0, which is Tailscale-reachable.
- Strengthens (prior raw briefs): [[2026-06-01-secrets-hygiene-end-to-end]], [[2026-07-15-dependency-supply-chain-lockfile-scanners]], [[2026-09-08-fail-closed-configuration-design]], [[2026-09-18-allowlist-vs-denylist-fail-direction]], [[2026-09-22-least-privilege-secret-loading-in-process]].
- Contradicts: the docs and practitioner folklore. "Session state is per-user, so Streamlit is per-user" is false for caches, and "Streamlit runs on Tornado" is false for 1.57.0, which runs on Starlette/Uvicorn.
- New page worth writing: `[[streamlit]]`, an entity hub covering the defaults table, CVE list and handoff checklist.
- New page worth writing: `[[unsafe-deserialization]]`, a concept page on pickle, joblib, yaml, skops and ONNX.

## Where we're uncertain
- **Google OIDC admits any account by default.** This is inferred from the docs' silence plus the authn/authz statement. I didn't test it against a live Google OAuth client. The allowlist is still mandatory either way.
- **Starlette PYSEC ranges.** I didn't open each PYSEC record. ">=1.3.1" comes from the ledger. OSV page 1 didn't show PYSEC-2026-161, which may be on a later page.
- **Which interpreter serves FastAPI :8000.** Not verified.
- **Module-global sharing across sessions** is inference from the single-process architecture. The docs don't state it.
- **The old docs password pattern** (`hmac.compare_digest` against `st.secrets["password"]`) is gone from the "authentication without SSO" page as of today, which now shows only OIDC. Older blog copies of that pattern have no primary backing.
- Every source-level claim (bind default, `scope="session"` keying, `persist="disk"` pickle) is pinned to installed **1.57.0**. The docs reference **1.65.0** [5]. Re-check on upgrade, per les-00003.

## If Kenneth wants to push further
- Dossier on CVE-2026-33682 + GHSA-wqp7-x3pw-xc5r: why Windows `realpath()` on a UNC path is an outbound-auth primitive. It's the same bug class in two frameworks, and his whole fleet runs on Windows.
- A lab PoC on his own box: a 20-line Streamlit app with a global `cache_data` behind `st.login`, two browser profiles, and a check of whether profile B sees A's data. Then flip to `scope="session"` and confirm it stops.

## Sources

Accessed 2026-10-08. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Streamlit docs: Caching overview.** https://docs.streamlit.io/develop/concepts/architecture/caching. Global cache shared across users, copy vs shared-object semantics, `_` params, pickle warning. Tier: primary.
2. **Streamlit docs: Session State.** https://docs.streamlit.io/develop/concepts/architecture/session-state. Per-tab session scope, `enforceSerializableSessionState` uses pickle. Tier: primary.
3. **Streamlit docs: config.toml reference.** https://docs.streamlit.io/develop/api-reference/configuration/config.toml. Defaults for address, CORS, XSRF, showErrorDetails, maxUploadSize, toolbarMode. Tier: primary.
4. **Streamlit docs: User authentication.** https://docs.streamlit.io/develop/concepts/connections/authentication. "Authentication, not authorization", fixed 30-day cookie. Tier: primary.
5. **Streamlit API: st.login (v1.65.0).** https://docs.streamlit.io/develop/api-reference/user/st.login. Authlib >=1.3.2, OIDC only, no allowlist feature. Tier: primary.
6. **Streamlit Community Cloud: Share your app.** https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app. Public repo → public app, one private app. Tier: primary.
7. **Streamlit 1.57.0 source (installed).** `streamlit/web/server/starlette/starlette_server_config.py` (`DEFAULT_SERVER_ADDRESS = "0.0.0.0"`), `starlette_server.py`, `runtime/caching/cache_data_api.py` (session-keyed caches; `pickle.loads` on disk persist). Tier: primary.
8. **Streamlit docs: Threading.** https://docs.streamlit.io/develop/concepts/design/multithreading. Server and script threads; still says Tornado. Tier: primary.
9. **Streamlit docs: Secrets management.** https://docs.streamlit.io/develop/concepts/connections/secrets-management. Precedence, root keys become env vars, gitignore. Tier: primary.
10. **Python docs: pickle.** https://docs.python.org/3/library/pickle.html. Arbitrary code on unpickle, hmac, hedged `find_class`. Tier: primary.
11. **scikit-learn: Model persistence.** https://scikit-learn.org/stable/model_persistence.html. pickle/joblib/cloudpickle risk, skops `trusted=`, ONNX most secure, version lock. Tier: primary.
12. **Ultron: PropSignal client readiness audit (2026-05-22).** [[2026-05-22-ultron-prop-signal-client-readiness]]. P0-2 no auth, P0-3 error leakage. Tier: primary (internal audit).
13. **OWASP Deserialization Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html. Python pickle, yaml.safe_load, jsonpickle, signing. Tier: primary.
14. **NVD: CVE-2022-35918.** https://nvd.nist.gov/vuln/detail/CVE-2022-35918 (plus GitLab advisory https://advisories.gitlab.com/pkg/pypi/streamlit/CVE-2022-35918/). Component traversal, <1.11.1, 6.5. Tier: primary.
15. **Streamlit GitHub security advisories list.** https://github.com/streamlit/streamlit/security. Five GHSAs. Tier: primary.
16. **GHSA-rxff-vr5r-8cj5 / CVE-2024-42474.** https://github.com/streamlit/streamlit/security/advisories/GHSA-rxff-vr5r-8cj5. Windows static traversal, fixed 1.37.0. Tier: primary.
17. **GHSA-7p48-42j8-8846 / CVE-2026-33682.** https://github.com/streamlit/streamlit/security/advisories/GHSA-7p48-42j8-8846. Windows UNC SSRF/NTLM, fixed 1.54.0, CVSS 4.7. Tier: primary.
18. **OSV: PyPI starlette.** https://osv.dev/list?q=starlette&ecosystem=PyPI. PYSEC-2026-248/-249/-2280/-2281, multipart and Range DoS, GHSA-wqp7-x3pw-xc5r. Tier: primary.
19. **Local verification (2026-10-08).** `py -3.14 -m pip show streamlit starlette` (1.57.0 / 1.0.0; starlette Required-by: streamlit only). PropSignal `.venv` dist-info: streamlit 1.57.0, starlette 1.1.0, fastapi 0.136.3. `git check-ignore` on `.streamlit/secrets.toml`. Tier: primary (direct observation).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-08-streamlit-client-deliverable-hardening.md

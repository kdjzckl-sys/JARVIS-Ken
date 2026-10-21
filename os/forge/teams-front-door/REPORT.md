# Teams front door: build report

**Build:** stark, 2026-10-21. **Written by:** ANVIL from stark's hand-back (the harness blocks subagent report files) plus ANVIL's own re-verification.
**State:** STAGED. jarvis-voice is unmodified, no listener is running, and no `tailscale serve`/`funnel` command has been run. The only contact with Microsoft was one unauthenticated GET of the Bot Framework OpenID document and key set.

## Fix pass, 2026-10-21 (after ultron's SHIP-WITH-FIXES)
**Build:** stark. **Audit:** `os/forge/audits/2026-10-21-teams-front-door.md`. The hashes in the table below are the **new** build and need ultron's re-verify before `apply.py --apply`.

- **P2-1 + P3-3, `src/teams_channel.py`.** `_CappedServer`: a BoundedSemaphore of 32, and an over-cap connection is shut down in the accept loop with no handler thread. A 15 s whole-request deadline (a Timer shuts the socket down) plus a 5 s per-read timeout. `allow_reuse_address = False` and SO_EXCLUSIVEADDRUSE on Windows. Stock `handle_error` (an unthrottled stderr traceback per connection) is replaced by a counted, throttled line. A restart rebinds the same port, tested after serving a request so a TIME_WAIT exists.
- **P2-2.** One `_throttle` helper: at most one line per 60 s per bucket, with the suppressed count. It covers auth rejects, auth exceptions, the cap, handler errors, every drop reason, ignored activity types and the serviceUrl-host error. 404s keep their 10 s window.
- **P2-3.** `build_from_env` pops both `JARVIS_TEAMS_APP_ID` and `JARVIS_TEAMS_APP_PASSWORD` from `os.environ`, also on the half-configured path. Nothing else reads them (main.py passes only the variable names). A child process is shown not to inherit the secret. Known limit: with `teams.enabled: false`, build_from_env never runs, so SETUP step 4 now says to keep the lines out of `.env` unless the channel is enabled.
- **P1-2 (code part).** `REFUSED_TENANT_IDS` holds the SHU tenant GUID, compared case- and brace-insensitively. It is the first check in `_refusal()`.
- **P1-1 (channel part).** `orchestrator.handle(..., channel="teams")`. The orchestrator was checked: every channel comparison is against `"voice"` (lines 458, 1190, 1302, 1319), and nothing keys on `"text"`. The capability floor itself is JARVIS's change and is not staged here.
- **P3-1.** A `RecursionError` from a deeply nested body is a 400. **P3-2.** No Server header at all (`send_response` is overridden), and stdlib error bodies are reduced to the status code.
- **Docs.** SETUP has the pre-funnel checklist; the SHU refusal and owned-tenant MFA; non-Teams Azure Bot channels deleted; secret expiry of 6 months or less; Get-FileHash in place of apply.py's self-report; the cockpit on tailnet-only `:8080`; the kill switch, never `funnel reset`; and corrected log claims (the orchestrator, not this channel, logs 120/80 chars of message text). DESIGN §2/§3/§7 corrected the same way.
- **Tests:** 63 existing tests plus 13 new = **76, OK, about 50 s**. 12 fix-revert mutants were all killed. On this box, M4a (no SO_EXCLUSIVEADDRUSE) is killed only by the getsockopt assertion: Windows already refuses a same-user SO_REUSEADDR steal once allow_reuse_address is False.
- **Not done here (still open):** P3-4 (serialize Teams jobs through one worker) and P3-7 (JWKS lock, no action for v1). `botframework_auth.py` is unchanged, so the RS256 gate isn't re-opened.

## Re-verified by ANVIL (first build)
- `python -I -B -m unittest discover -s tests` (jarvis-voice venv, 3.11): **63 tests OK, 23.9 s.**
- stark's mutation check: 12 mutants, each removing one security check (endorsement, lenient block compare, any alg, serviceUrl binding, exp, unlimited key refresh, host pin, secret screen, tenant, dedupe, 401 retry, read-before-size-check). All 12 failed the suite. ANVIL did NOT rerun the mutants.
- sha256 of the src and manifest files matches stark's list.
- **Bug found and fixed by ANVIL.** `apply.py` dry-run raised UnicodeEncodeError on a cp1252 console: the diff prints config.example.yaml's box-drawing comments, and Kenneth's PowerShell 5.1 is cp1252. `main()` now reconfigures stdout/stderr to utf-8 with errors=replace. After the fix, the dry-run on the real tree exits 0 and all 9 hunks match once. `git status jarvis-voice` is clean.

## Files and hashes (fix-pass build, 2026-10-21; ultron re-verify pins these)
| File | sha256 |
|---|---|
| MANIFEST.sha256 | a176fb98eb37aef024a7761091426a454d3c3724f504544a509440444d009b98 |
| apply.py (unchanged) | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 |
| src/botframework_auth.py (unchanged) | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 |
| src/teams_channel.py | 45297ac94e8964fad06ed6821997a6b8adafc1cc1ba03400c5fd573cd64db96a |
| patches/main.py.hunks (unchanged) | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac |
| patches/config.py.hunks (unchanged) | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 |
| patches/config.example.yaml.hunks (unchanged) | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c |
| teams-app/manifest.json (unchanged) | d1e47c64f40a770c54aaf8d38d3588ae7ccfcf2d8fb8f6b0aaf2ca88fbc31c41 |
| tests/test_teams_channel.py | e0e963f8ef5e16b10dfebee3c0626a6445231bd08336eba7473cd629f815ff69 |

The first build's pins (MANIFEST d7f2802a…4bfc, teams_channel.py 32bf3b55…88f2) are superseded. Don't apply them.

MANIFEST.sha256 covers the two src files and three hunk files. apply.py isn't in it, so pin it separately.

## Where the build corrected DESIGN.md (accepted by ANVIL)
1. **§5 egress.** Run literally, every reply would be withheld: `egress_guard.scan()` blocks identity terms ("jarvis", "auctus"), PII and user paths. Only `secret.*` findings withhold. If the guard can't run, the reply is still withheld, because a credential sent to Teams would already sit in M365 retention.
2. **§4 sanitizer.** mail_sanitizer doesn't fit: it misses the bidi isolates U+2066-2069, U+200E/F and U+061C, it auto-decodes base64/QP, and importing it pulls in email_channel. The replacement drops every Cc/Cf/Cs/Co/Cn character. **The bidi gap is a live finding for the hermes-mail choke point, which is outside forge's walls. It goes to JARVIS.**
3. **Hashes and git autocrlf.** A folder-scoped `.gitattributes` (`* -text`) keeps the pinned hashes stable across checkouts.
4. **Redirect leak.** urllib's stock redirect handler re-sends `Authorization` to the redirect target. The default fetcher refuses redirects.
5. **Funnel --set-path.** Whether it strips the mount prefix is unverified. The listener path is config, and SETUP step 8 lines the two up over the tailnet before anything goes public.

## Other deliberate choices
- 401 for authentication failures; 403 for a valid token that isn't bound to this request.
- The channel refuses to start on an empty allowlist or a missing tenant, app id or password. This is stricter than SMS, as DESIGN asked.
- An attachment-only message gets a fixed "text only" reply. GET on the path returns a bare "ok". (First build: the claim "Server header is scrubbed" was false; it sent `Server: teams-front-door`. Fixed in the fix pass: no Server header is sent.)
- The drop log names a rejected sender's aadObjectId (an identifier, not content).
- v1 only replies: no proactive or broadcast messages.
- Manifest schema 1.17. The latest version wasn't confirmed. Whether Developer Portal bot management still creates bots after the 2025-07 change is also unconfirmed.

## Open questions for ultron
1. Option A (stdlib RS256 verify-only) or pinned PyJWT plus cryptography?
2. `secret.entropy` false positives: a 40-char git SHA was withheld, and UUIDs match the same pattern. Should they get a carve-out?
3. Connections aren't capped before the JWT check: ThreadingHTTPServer runs a thread per connection, and the 10 s timeout applies per read. This listener faces the internet.
4. Windows SO_REUSEADDR (inherited from the other channels) lets a co-resident process bind the same port.
5. Every reply spends about 2 s on the egress scan.
6. Stale signing keys are kept for up to 72 h when refresh fails.
7. Inherited, not new: the Groq intent-classifier egress, and replies retained in Kenneth's tenant.

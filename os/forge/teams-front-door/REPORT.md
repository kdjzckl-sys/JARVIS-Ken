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

## SHU fix pass, 2026-10-21 (after ultron's SHIP-WITH-FIXES on the SHU override)
**Build:** stark. **Audit:** `os/forge/audits/2026-10-21-remote-floor-and-shu.md` (P2-3/F6, P2-4/F7, SHU control #1, the kill conditions). **State:** STAGED. jarvis-voice is unmodified (`git status jarvis-voice` clean), nothing is applied, and nothing touched `.env`, the network, tailscale or Funnel. The hashes below need ultron's short re-verify before `apply.py --apply`.

- **F6, `remote_floor_present()`.** On top of the old checks it now requires:
  - `_REMOTE_BUILTIN_TOOLS == "Read,Grep,Glob,WebSearch"`;
  - a tuple/list/set `_REMOTE_DENY` holding Bash, WebFetch, PowerShell and SendMessage (a string would turn `in` into a substring test);
  - a non-empty `_REMOTE_CAPTURE_PATH`;
  - a non-empty `_REMOTE_READONLY_TOOLS` on `<package>.app_bridge`, taken from sys.modules or imported. A missing package or module fails closed.

  It checks markers, not behaviour. The boot self-test is ANVIL's probe and isn't built here. **As of this pass, ANVIL's staged `app_bridge.py.hunks` does not define `_REMOTE_READONLY_TOOLS` yet, so the interlock refuses to build the channel until it does.** That is by design.
- **F7, refused tenant only.** `_override_active` is true only when the tenant is on the refused list and the exact-GUID opt-in matched. On that path, `screen_reply_refused_tenant()` works in this order:
  1. Fold the text: NFKC, drop zero-width and bidi characters, fold dashes, as in `guard.mjs normalize()`.
  2. Mask `pii.email` to `[email]`, `pii.phone.intl` and `pii.phone.nanp` to `[phone]`, and `pii.address` to `[address]`.
  3. Cap at 1,200 chars with a cut note.
  4. Re-scan locally. A surviving SSN or card withholds as a class; any other surviving pii.* withholds.
  5. Run the egress guard on the **masked** text. It withholds on `secret.*`, `pii.ssn`, `pii.card` and `host.*`, and on any pii.* its extra views still find (url-decoded, deconfused, base64). It also withholds when the guard is degraded, raises, or is **switched off**. That last one is stricter than the owned path, on purpose.

  identity.* stays off. The Python regexes are byte-equal to the guard.mjs patterns, and a test pins them against that file. The owned-tenant path is unchanged: 4,000-char cap, secret-only withhold, guard-off sends.
- **TOTP step-up (control #1).** Stdlib RFC 6238: HMAC-SHA1, 30 s step, 6 digits, ±1 step, constant-time compare, key of at least 16 bytes. The seed comes from `JARVIS_TEAMS_TOTP_SEED`, which `build_from_env` pops on every path along with the other three variables.
  - **Policy.** In a locked window, a message must start with 6 digits and whitespace. The code is stripped before `handle()`. A code with nothing after it gets "Unlocked for 4 h." Anything else gets exactly `Locked.`, with no typing indicator and no `handle()` call.
  - **Single use.** Only a counter strictly above the last spent one is accepted. The spent counter is written atomically to `%LOCALAPPDATA%/jarvis/teams/totp-state.json` (overridable via `totp_state_path`) **before** the window opens, so replays from eDiscovery and across a restart both fail.
  - **Fail closed.** An unreadable or malformed state file, or a failed write, means Locked; the counter is never reset. The unlock window is in memory only, so a restart re-locks.
  - **Lockout.** Locked refusals are counted per ET day and persisted. ET comes from the US DST rule, with no tzdata dependency. The 4th logs ERROR `TOTP lockout threshold`, which is the kill-condition signal.
  - **Added beyond the brief: the hard lock.** From the 10th refusal on, no code is accepted until the next ET day. Without it, the 20/min rate cap allows about 28,800 guesses a day, roughly an 8.6% daily brute-force chance at 3 valid codes per million.
  - Neither the code nor the message text is ever logged.
  - **Start-up refusals.** The channel won't start with the override on and no seed. On any tenant it also won't start with a seed that isn't base32 or is shorter than 16 bytes. On an owned tenant, TOTP is on only when a seed is set.
- **`totp_enroll.py` (new, not installed, not in MANIFEST).** `secrets.token_bytes(20)` to base32. It prints the grouped key, the `otpauth://` URI, the `.env` line and the current code, and writes nothing. A test snapshots the build folder and the cwd, then greps every file for the seed.
- **SETUP-SHU.md.**
  - four `.env` lines, the seed included;
  - enrolment step 3a;
  - TOTP state and recovery;
  - a first test covering Locked and replay;
  - the funnel check: "the cockpit port must never appear under `funnel status`; if it does, P0";
  - the audit's full kill-condition list, including more than 3 Locked in a day.
- **Tests: 140, OK, ~57-65 s** (jarvis-voice venv, from a subshell). The count was 80 before this pass. One test was replaced: the old F6 detection test used a fake module with no package, which the stricter check now rightly rejects. 61 tests are new, across TestRemoteFloorF6, TestRefusedTenantScreen, TestTotpPrimitives (RFC 6238 vectors, ET date), TestTotpGate, TestShuAndTotpOverHttp and TestTotpEnroll. Two existing SHU fixtures now pass a seed, because the override requires one.
- **Mutation check: 29/29 killed.** The unmutated baseline is green. Each mutant was run on a temp copy of `src/` via `TEAMS_FRONT_DOOR_SRC`, against the security subset of the suite.
  - **F6:** builtin-tools check, PowerShell/SendMessage requirement, deny-type check, capture path, app_bridge check.
  - **F7:** mask, fold, local re-scan, guard withhold classes, guard pii.* survivor, 1,200 cap, guard-off sends, policy not applied on override, policy applied on owned.
  - **TOTP:** ±2 skew, no skew, replay check, counter persistence, strip, Locked reaching `handle()`, window expiry, code anywhere (search vs match), SHU-without-seed refusal, invalid-seed refusal, seed not popped, threshold ERROR, hard lock, corrupt state treated as fresh, unpersisted unlock.
- **Equivalent mutants (not run):** removing the `no_code` or `bad_code` branch still ends in Locked through the next branch; only the outcome label changes.

### Files and hashes (SHU fix-pass build; ultron re-verify pins these)
| File | sha256 |
|---|---|
| MANIFEST.sha256 | b385fa1cbaccb51194553dc11031e8d080748ee59ea19519c318e9fe1ea1538a |
| src/teams_channel.py | cc4dcce7b275904b60cba94b869216357db0e7b049a35294f506b28d94d84ac0 |
| src/botframework_auth.py (unchanged) | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 |
| apply.py (unchanged) | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 |
| patches/main.py.hunks (unchanged) | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac |
| patches/config.py.hunks (unchanged) | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 |
| patches/config.example.yaml.hunks (unchanged) | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c |
| totp_enroll.py (new, not in MANIFEST) | 136155f7465758cb15e7c986d5b8468ee51ef6b503d4805b704c83c526271f8d |
| tests/test_teams_channel.py | 40ff08ebfa19680c097cc70029f663e9b90850cee47e6676b8c86e2c39f0c78f |
| SETUP-SHU.md | 266b8ca953404eb2ff5299682284a78f6e121ac56099f9087b6189e843291d1e |

The previous pins (MANIFEST ed23c045…, teams_channel.py 6d26dfd5…) are superseded, so don't apply them. No hunk changed: main.py already calls `build_from_env` with the variable names, and the seed is read inside it.

### Open, for ultron's re-verify
1. On SHU, a switched-off guard withholds replies. That is stricter than the brief; confirm or overrule.
2. The 10/day hard lock is an addition. An attacker who holds the identity can use it to deny Kenneth service for the rest of the ET day, but that attacker has already tripped the kill condition at 4.
3. `JARVIS_TEAMS_TOTP_SEED` is popped only when `teams.enabled: true`. This is the same known limit as the bot secret, and SETUP-SHU says to keep the lines out of `.env` otherwise.
4. The approval relay's `approve <hash8> <totp>` is not built here. It should reuse the `TotpGate` single-use counter, so that approval codes and unlock codes share one replay floor.

# Teams front door: build report

**Build:** stark, 2026-10-21. **Written by:** ANVIL from stark's hand-back (the harness blocks subagent report files) plus ANVIL's own re-verification.
**State:** STAGED. jarvis-voice is unmodified, no listener is running, and no `tailscale serve`/`funnel` command has been run. The only contact with Microsoft was one unauthenticated GET of the Bot Framework OpenID document and key set.

## Re-verified by ANVIL
- `python -I -B -m unittest discover -s tests` (jarvis-voice venv, 3.11): **63 tests OK, 23.9 s.**
- stark's mutation check: 12 mutants, each removing one security check (endorsement, lenient block compare, any alg, serviceUrl binding, exp, unlimited key refresh, host pin, secret screen, tenant, dedupe, 401 retry, read-before-size-check). All 12 failed the suite. ANVIL did NOT rerun the mutants.
- sha256 of the src and manifest files matches stark's list.
- **Bug found and fixed by ANVIL.** `apply.py` dry-run raised UnicodeEncodeError on a cp1252 console: the diff prints config.example.yaml's box-drawing comments, and Kenneth's PowerShell 5.1 is cp1252. `main()` now reconfigures stdout/stderr to utf-8 with errors=replace. After the fix, the dry-run on the real tree exits 0 and all 9 hunks match once. `git status jarvis-voice` is clean.

## Files and hashes (pin these)
| File | sha256 |
|---|---|
| MANIFEST.sha256 | d7f2802abbe56a7768e0f2b06d1adcae309413cdaf6ecfed23d0412d089c4bfc |
| apply.py (after ANVIL's fix) | f3dd5483d8958dfb0cd10be3cb7ee84b2499230424d6822d791d428583ede0e1 |
| src/botframework_auth.py | ca948c9b167f2d01d20ebd40b2a3acc723910d8938f34c457d52248da40a4d13 |
| src/teams_channel.py | 32bf3b559aa73d6377c79b2d2d18cd15b8634f44c7ce3dcfe8140028123888f2 |
| patches/main.py.hunks | 17e7ea0e6afe28a5202374dec4a29f0df6174cfa8d6657ae667dd2a921dd04ac |
| patches/config.py.hunks | 0be5992b74281519a1c37671a4d1a3433f383cd0efcc0f26c07a835c0e661e52 |
| patches/config.example.yaml.hunks | 25bef17304ca1bd89e1890162256fc1c0508698245c9a9236fd8ff3fa23aac4c |
| teams-app/manifest.json | d1e47c64f40a770c54aaf8d38d3588ae7ccfcf2d8fb8f6b0aaf2ca88fbc31c41 |
| tests/test_teams_channel.py | e9c464c88e763bac81bbce9f69df9bd0ce0edc97986a85de215255dabbca89f2 |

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
- An attachment-only message gets a fixed "text only" reply. GET on the path returns a bare "ok", and the Server header is scrubbed.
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

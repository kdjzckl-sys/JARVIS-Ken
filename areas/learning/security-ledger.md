# Security ledger — shared Ultron ↔ Vision memory

> Append-only within each section. Ultron reads this before every audit (to skip
> already-settled findings) and appends after (confirmed vulns, fixes that held,
> ruled-out false positives). Vision reads this when applying a topic to Kenneth's
> stack, to bias toward recurring weak spots over abstract theory.
>
> Format per entry: `- YYYY-MM-DD | <surface> | <class> | <status> | <one-line note>`
> Status: open | fixed | wontfix | false-positive | watch
>
> Wire 3 of the Ultron↔Vision grounded-findings wire.

## Confirmed vuln classes (Ultron found, fix shipped)

> Ultron appends here after a P0/P1 is confirmed and remediated.
> Vision reads this to anchor "how this applies to Kenneth's stack" sections.

<!-- entries land here -->

## Open risks (identified, not yet remediated)

> Ultron appends here for P1/P2 findings that need a future pass.
> Ultron reads this before each new audit — skip re-flagging anything already tracked.

- 2026-06-18 | jarvis | SSRF / confused-deputy (LLM browser → localhost control plane :8001/:8300/:3001) | open | playwright MCP dormant; needs --blocked-origins localhost + --isolated before any scheduled use
- 2026-06-18 | jarvis | session reuse / persistent browser profile leak | open | never point a real-login user-data-dir at untrusted-URL jobs; use --isolated
- 2026-06-18 | jarvis | MCP npx supply-chain (transitive tree unpinned despite version pin) | open | pre-install + lockfile-hash-pin instead of `npx -y` for scheduled invocations
- 2026-06-19 | other (open-gen-ai) | repo-substitution / typosquat (3 copycat Higgsfield forks + name clash w/ wired Higgsfield MCP) | open | clone only Anil-matcha/Open-Generative-AI @ v2.0.0, verify HEAD; never a DM'd link
- 2026-06-19 | other (open-gen-ai) | submodule trust inheritance (Vibe-Workflow pulls from SamurAIGPT org) + opaque native sd.cpp binary | open | check 3 submodule + 3 workspace package.json for install hooks on clone; prefer source build over .exe; safetensors only
- 2026-06-22 | jarvis | runtime-served (non-pinnable) skill instructions — agent-browser SKILL.md is a stub that fetches real instructions from a compiled binary at runtime | open | NO-GO this pass; SHA pin doesn't cover the payload. Revisit only via capture `skills get core --full` → audit text → pin binary SHA256
- 2026-06-22 | jarvis | unverified native-binary download (agent-browser postinstall, no checksum/signature, TLS-only) | open | don't `npm i -g`; skill-copy path doesn't trigger postinstall — keep it that way. Same class as MCP npx supply-chain (2026-06-18)
- 2026-06-22 | jarvis | SessionStart auto-injection hook (superpowers) elevates one skill's text to top-priority context every session | watch | content in-repo + benign; re-pin SHA on every superpowers upgrade — don't float past a reviewed hook
- 2026-06-22 | jarvis | HTTP text channel auth fails OPEN — bearer token unset in both .env, _authorized() returns True on empty token; enabling ships shell/vault surface behind loopback-bind alone | open | P0; NO-GO until token set in both .env AND channel refuses to start tokenless. http.enabled currently false (safe at rest)
- 2026-06-22 | jarvis | HTTP channel shell-no-confirm is accidental (on_confirm never wired) not designed; wiring voice confirm or confirm_before_run:false opens unconfirmed allowlisted shell to the phone | open | P1; pin _shell to voice-only channel regardless of confirm wiring. Same plumbing risk for sms/email channels — audit those next
- 2026-06-22 | jarvis | /api/handle (no-login proxy holding token server-side) has no Origin/CSRF/preflight defense — hostile page on phone can fire side-effects (dispatch/vault-write) without reading reply | open | P1; enforce allowlisted Origin + forced-preflight custom header
- 2026-06-22 | jarvis | tailnet=auth-boundary for a shell-capable surface is honor-system (Funnel-off + node-sharing both manual, single mistake = total compromise, no cockpit-level command auth behind it) | open | P1; add Tailscale ACL tag and/or a passphrase gate on the command path only (view can stay open)
- 2026-06-24 | propsignal | hardcoded committed credential (demo@propsignal.ai / known owner-role password in scripts/seed_test_user.py, burned into git history) | open | P1; delete the auth user from any project it ran against, move pw to required env, gate to dev-only. History rotation = account deletion, not file edit
- 2026-06-24 | propsignal | RLS is sole tenant boundary for toggle/deleteSavedSearch (.eq(id) only, no org filter, not routed through _authorize_org_run) — migration 006 dj_modify policy IS correct but unverified-live | open | P2; verify rowsecurity=true + dj_modify present on prod DB AND add belt .eq(org_id). The two discovery writes that bypass the FastAPI authz gate
- 2026-06-24 | propsignal | per-user rate limiter is single-process in-memory; effective limit = limit×worker_count if deploy scales past 1 uvicorn worker (partner-API budget protection silently weakens) | open | P2; pin --workers 1 + document as security constraint; Redis bucket store when scaling
- 2026-06-24 | propsignal | member_role(uuid) still on authenticated EXECUTE RPC surface (advisor lint 0029) — no policy/frontend ref, only called internally by definer log_audit; migration 017 left it KEPT out of caution | open | P3; safe to add REVOKE EXECUTE ... FROM authenticated to 017 (idempotent; likely already a no-op since 008 revoked PUBLIC and nothing GRANTs it to authenticated). Verify prod proacl. Not a gate blocker

## Ruled-out false positives

> Ultron appends here for findings it initially raised and then confirmed are not
> exploitable in this specific context. Prevents the same non-issue surfacing every audit.

- 2026-06-22 | jarvis (marketingskills) | exfil/auto-send in skill bodies | false-positive | curl recipes hit only public APIs (Reddit/HN/Bluesky/Google News RSS); every "don't auto-post" line keeps a human in the loop; CLIs read keys from env only, no hardcoded secrets, no phone-home
- 2026-06-22 | jarvis (superpowers) | session-start hook exfil/file-access | false-positive | hook only cats its own in-repo SKILL.md and injects as context; no network, no access outside plugin dir. sync-to-codex rm -rf is maintainer-only, scoped to temp dirs, not in install path
- 2026-06-22 | jarvis (http channel) | SSRF via proxied URL | false-positive | CHANNEL_URL is a server-env constant, never request-derived; only client-controlled field is {text} → JSON body, not URL. No redirect of proxy target possible
- 2026-06-22 | jarvis (http channel) | token leak to browser bundle / timing attack on token compare | false-positive | token read server-side in route.ts only (no NEXT_PUBLIC, verified no bundle ref); hmac.compare_digest is constant-time; token never logged (only boolean set/none)

## Vision-informed watches (patterns worth an Ultron pass)

> Vision appends here (via inbox.md → Wire 2) when a brief names a live surface
> and describes an active attack class. Ultron reads this at audit-start to pick
> the most pressing topic for a mini-audit if Kenneth hasn't specified one.

<!-- entries land here -->

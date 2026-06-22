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

## Ruled-out false positives

> Ultron appends here for findings it initially raised and then confirmed are not
> exploitable in this specific context. Prevents the same non-issue surfacing every audit.

- 2026-06-22 | jarvis (marketingskills) | exfil/auto-send in skill bodies | false-positive | curl recipes hit only public APIs (Reddit/HN/Bluesky/Google News RSS); every "don't auto-post" line keeps a human in the loop; CLIs read keys from env only, no hardcoded secrets, no phone-home
- 2026-06-22 | jarvis (superpowers) | session-start hook exfil/file-access | false-positive | hook only cats its own in-repo SKILL.md and injects as context; no network, no access outside plugin dir. sync-to-codex rm -rf is maintainer-only, scoped to temp dirs, not in install path

## Vision-informed watches (patterns worth an Ultron pass)

> Vision appends here (via inbox.md → Wire 2) when a brief names a live surface
> and describes an active attack class. Ultron reads this at audit-start to pick
> the most pressing topic for a mini-audit if Kenneth hasn't specified one.

<!-- entries land here -->

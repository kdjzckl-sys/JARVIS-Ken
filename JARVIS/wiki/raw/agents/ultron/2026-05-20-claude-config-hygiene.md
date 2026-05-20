---
agent: ultron
mode: audit
surface: jarvis
date: 2026-05-20
scope: .claude/settings.json + .claude/settings.local.json + .claude/hooks/, plus secrets-in-tracked-files scan across the whole repo and git history
p0_count: 0
p1_count: 1
p2_count: 3
p3_count: 1
top_finding: settings.local.json wildcards "Bash(npm run *)" — any script in any package.json can run with one approval
---

# JARVIS — security audit, .claude config + secrets hygiene — 2026-05-20

[audit mode]

## Scope

In scope:
- `.claude/settings.json` (permissions, hooks)
- `.claude/settings.local.json` (machine-local permissions)
- `.claude/hooks/compass-protect.ps1` (only hook in repo)
- Tracked-file scan for committed secrets (`sk-`, `SUPABASE_SERVICE_ROLE_KEY=`, `ANTHROPIC_API_KEY=`, `service_role`, etc.)
- Git history scan for the same patterns across all branches
- `.gitignore` coverage at root + per-subproject (`jarvis-ui/`, `web/`, `jarvis-voice/`, `jarvis-ui-legacy/`)

Out of scope (next pass):
- The jarvis-ui WebSocket bus on port 8300 (step 9) — needs its own focused audit
- Supabase RLS policies for the `web/` app (requires dashboard access)
- Hook safety of any settings.json files at the user-global `~/.claude/` level
- The Node bootstrap script `bootstrap-google-oauth.mjs` (OAuth flow)

## Threat model

Realistic adversaries at this stage:
1. **Opportunistic git scanner** — bots that scrape public-and-leaked repos for `sk-*` patterns. Cost of a hit: $1k+ in OpenAI/Anthropic spend before the key is revoked, plus account flags.
2. **A malicious or compromised npm dependency** — a transitive dep ships a postinstall or run-script that wants to exfiltrate. Wildcard `npm run *` permission means one approval covers it.
3. **Future collaborator on the JARVIS repo** — someone Kenneth grants pull access to. They inherit any committed secret and any overly broad permission.
4. **Future Kenneth in a tired flow state** — auto-approving prompts because the permission was already set last month. Broad permissions compound by becoming invisible.

Not in scope at this stage: nation-state APTs, targeted insider threats, supply-chain attacks on Node itself.

## Findings

### P0 — fix before next deploy

None.

### P1 — fix this week

#### [P1-1] `Bash(npm run *)` in settings.local.json is a wildcard over arbitrary scripts
- **Where:** `.claude/settings.local.json:13`
- **What:** The permission `Bash(npm run *)` matches any `npm run <script>` invocation. `npm run` executes whatever string is defined under that script name in the active `package.json` — and the repo contains multiple subprojects (`web/`, `jarvis-ui/`, `jarvis-ui-legacy/`, `jarvis-voice/prompt-optimizer/`) each with their own scripts. A future dependency that injects a `prepare` or `postinstall` hook into a sibling package's lifecycle, or a typo-squatted dep, or a teammate adding a new `package.json` with a destructive script, all get covered by one wildcard.
- **Why it matters:** Threat #2 above. The point of the permission system is to mark intent — `npm run dev` is a different action than `npm run db:reset:prod`. The wildcard collapses that distinction.
- **Fix:** Replace the single wildcard with the specific scripts actually in use. Example:
  ```json
  "Bash(npm run dev)",
  "Bash(npm run build)",
  "Bash(npm run lint)",
  "Bash(npm run test)",
  "Bash(npm run start)"
  ```
  Add new entries as new scripts come into rotation. Never re-introduce the `*`.
- **Effort:** XS (5 minutes — list what you actually run, add those entries, delete the wildcard)

### P2 — fix this month

#### [P2-1] `Bash(curl -s http://localhost:*)` matches every port, not just the ones JARVIS uses
- **Where:** `.claude/settings.json:6-7`
- **What:** Two curl wildcards cover all localhost ports. Known JARVIS ports: 8501 (Streamlit), 3001 (cockpit), 3030 (Google OAuth redirect), 8300 (WebSocket bus). Anything else listening on localhost — a debug tool, a leftover dev process, a random service — is also auto-curlable.
- **Why it matters:** Local-only attack surface, but a future "fetch this localhost URL" flow could be abused if Kenneth doesn't notice the port. Not exploitable today; tightens up principle of least privilege.
- **Fix:** Enumerate the ports:
  ```json
  "Bash(curl -s http://localhost:8501*)",
  "Bash(curl -s http://localhost:3001*)",
  "Bash(curl -s http://localhost:3030*)",
  "Bash(curl -s http://localhost:8300*)",
  "Bash(curl -sL http://localhost:8501*)",
  "Bash(curl -sL http://localhost:3001*)",
  "Bash(curl -sL http://localhost:3030*)",
  "Bash(curl -sL http://localhost:8300*)"
  ```
- **Effort:** XS

#### [P2-2] `compass-protect.ps1` fails open on crash
- **Where:** `.claude/hooks/compass-protect.ps1:36-40`
- **What:** The hook's `catch` block exits 0 (allows the edit) and emits a warning if the hook itself crashes. For a file the CLAUDE.md calls "sacred," this is the wrong default — a malformed JSON payload or a Resolve-Path failure becomes a silent bypass.
- **Why it matters:** Threat #4. If an upgrade to Claude Code subtly changes the hook payload shape, the protection silently disappears and compass.md becomes writable from anywhere. You'd only find out by reading the warning text, which you won't.
- **Tradeoff:** Failing closed locks you out of compass.md edits via `/compass refresh` whenever the hook breaks, which is annoying mid-flow. The right design is: fail closed, but make the error message tell you exactly which two-line change to comment out to bypass intentionally.
- **Fix:** Change `exit 0` in the catch block to `exit 2` and emit `Write-Error "compass-protect hook crashed: <message>. To bypass intentionally, comment out the PreToolUse hook in .claude/settings.json:62-71."` Keep the existing exit-0 for non-compass paths and for the `/compass refresh` env var — only the crash path changes.
- **Effort:** XS

#### [P2-3] Hook bypass is env-var-controlled — trustworthy on this machine, brittle as a model
- **Where:** `.claude/hooks/compass-protect.ps1:32`
- **What:** The "allow `/compass refresh`" check is `$env:CLAUDE_SLASH_COMMAND -eq "compass"`. The harness sets this env var when the slash command is active. Any process that can pre-set this env var before invoking Claude Code can bypass the protection.
- **Why it matters:** On a single-user laptop with no untrusted local processes, this is fine. The risk is the *pattern* — environment variables are weak access tokens. If Kenneth later grants any local agent (an MCP server, a hosted tool) write access to env, this becomes bypassable.
- **Fix:** No change today. Document the assumption inline at line 32: `# Trust assumption: CLAUDE_SLASH_COMMAND is set by the harness, not by arbitrary local processes. If that ever changes, replace with a harness-signed token.` This is an awareness fix, not a code fix.
- **Effort:** XS

### P3 — backlog

#### [P3-1] Root `.gitignore` doesn't cover `.env` patterns
- **Where:** `.gitignore` (root)
- **What:** Root gitignore only covers Obsidian + OS noise. The subprojects (`jarvis-ui/.gitignore`, `web/.gitignore`, `jarvis-voice/.gitignore`) each cover their own `.env*` patterns, which is why nothing has leaked. But a new subproject created without its own `.gitignore` would not be covered.
- **Why it matters:** Belt-and-suspenders. Today's coverage relies on remembering to add a `.gitignore` to every new project. Future-you in a tired flow state ships a new sub-directory without one.
- **Fix:** Append to root `.gitignore`:
  ```
  # Env files anywhere in the tree — belt-and-suspenders to subproject ignores
  **/.env
  **/.env.local
  **/.env.*.local
  ```
  Keep the existing per-subproject ignores; they're more specific and still authoritative.
- **Effort:** XS

## Not checked

- **Supabase RLS policies for the `web/` app.** Confirmed in `web/src/lib/supabase/admin.ts` that the service-role client is properly server-only (lazy init, `server-only` import, env-based key). But the RLS policies themselves live in the Supabase dashboard / migration files I didn't audit this pass. A separate Alt. Ego + web RLS audit is the natural next pass.
- **The jarvis-ui WebSocket bus on port 8300** (committed in step 9). Inter-process WebSocket on a known port is an exposure if it ever leaves localhost or if any auth check is missing. Worth its own focused audit before the UI lands in front of anyone but Kenneth.
- **User-global `~/.claude/settings.json`** — out of repo scope but matters: any permission set there applies to every project Kenneth opens. Worth a separate housekeeping pass.
- **OAuth flow in `jarvis-ui/apps/web/scripts/bootstrap-google-oauth.mjs`** — the script that mints a refresh token. Standard flow, but I'd want to verify it uses PKCE and writes the token only to `.env.local` (gitignored), not somewhere else.

## Next pass

1. Tighten `npm run *` to specific scripts today (P1-1). Five-minute fix.
2. After step P1-1 + P2-1 + P2-2 ships, audit the jarvis-ui WebSocket bus and the Supabase RLS policies as two separate runs — both touch the surfaces with real user data.
3. Sweep `~/.claude/settings.json` (user-global, outside repo) for permission drift — same wildcards-vs-specific lens.

## Sources

- `.claude/settings.json` (read 2026-05-20)
- `.claude/settings.local.json` (read 2026-05-20)
- `.claude/hooks/compass-protect.ps1` (read 2026-05-20)
- `web/src/lib/supabase/admin.ts` (read 2026-05-20)
- `git log --all -p -S "<pattern>"` for `sk-`, `SUPABASE_SERVICE_ROLE_KEY=`, `ANTHROPIC_API_KEY=` across all branches (run 2026-05-20 — no committed secrets found)
- Per-subproject `.gitignore` files: `jarvis-ui/`, `web/`, `jarvis-voice/`, `jarvis-ui-legacy/`

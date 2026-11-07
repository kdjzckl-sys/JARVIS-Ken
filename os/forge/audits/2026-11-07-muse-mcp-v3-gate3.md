---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-07
scope: Muse bridge v3 third gate - git diff 26605786 -- os/forge/muse-mcp/server.py, plus drafter-prompt.md, DRAIN.md and four routed briefs
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
---

# Muse bridge v3: gate 3 - 2026-11-07

## Could not resolve

PENDING

## Pins (computed by ultron from disk, 2026-11-07)

| File | sha256 (computed) | Matches ANVIL's brief |
|---|---|---|
| `os/forge/muse-mcp/server.py` (2135 lines) | `c3fb02f117aade543972440df8ec378deba1a091400baefb3982c53726bf10e1` | yes |
| `os/forge/muse-mcp/scope.json` | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` | yes |
| `os/forge/command-channel/src/command_channel/stepup.py` | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` | yes |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` | yes |
| `os/forge/muse-mcp/drafter-prompt.md` | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` | yes |
| `os/forge/muse-mcp/test_server.py` (evidence) | `6ea89b4f84db0a7009bc6cd9591b424b2ebc3ef75fbc6f7c65fa49645747ab08` | yes |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `d02a68f9fabdc138dbcb7fde4f7d1bea829aa2ea1db31ae0afb04a6e07bc63c3` | yes |
| `os/forge/muse-mcp/mutants.py` (evidence) | `3f044a5f42630a610d177dd935f13063e3d497a4805084f40fe0c811ab83110f` | yes |
| `os/forge/muse-mcp/DRAIN.md` | `76547ba3556db4425b66c30d2d4a99e831fba171be6bb35b22f1f48afe03d517` | yes |

Base: `git show 26605786:os/forge/muse-mcp/server.py | sha256sum` = `afbac7ba...` (the re-gated bytes). Confirmed.

## Rulings

| Item | Ruling | Severity if open | Notes |
|---|---|---|---|
| N-1 | PENDING | | |
| N-2 | PENDING | | |
| N-3 | PENDING | | |
| N-4 | PENDING | | |
| F-3 | PENDING | | |
| F-2 note | PENDING | | |
| Q4 note | PENDING | | |
| New lanes | PENDING | | |
| New issues | PENDING | | |

## Detail

### Evidence: the drafter child on this CLI (re-derived by ultron, fictional data only, 4 calls, about $0.02)
- `claude` resolves to `C:\Users\lionelke\.local\bin\claude.EXE` from both the repo cwd and a scratch cwd. It is an
  .exe, not a .cmd, so cmd.exe never parses the argv. The relayed text goes on stdin, never argv.
- `claude --version` = 2.1.319. User settings have `autoUpdatesChannel: latest`, so the CLI changes under the gate.
- The exact `run_drafter` flags, plus `--output-format stream-json --verbose --debug-file` (output options only), give
  this init event: `tools: []`, `mcp_servers: []`, `permissionMode: default`, `apiKeySource: none` (OAuth). Plugins: only
  the four `@builtin` ones. The user's two `enabledPlugins` are not loaded, and agents and skills are bundled only. The
  user settings source is therefore NOT loaded.
- Hooks: no managed settings on the box (no `Program Files\ClaudeCode\managed-settings.json`, no HKLM/HKCU policy
  key). There are no user-level hooks today. Debug says `Registered 0 hooks from 4 plugins`. Only the builtin native
  modules ran (telemetry to api.anthropic.com, agents-md, privacy, plugin-authoring). They are part of the binary and
  stay inside Anthropic.
- MCP: `--strict-mcp-config` stops the Artifacts server ("not added: strict_mcp_config"). The claude.ai connector LIST
  is still fetched from api.anthropic.com ("Fetched 12 servers"). On a 17 s turn none attached: no connect lines, no
  tool_use, `num_turns: 1`. That is metadata inside Anthropic, not a tool.
- At rest: nothing persisted. No `~/.claude/projects/*drafter*` dir exists from my runs or ANVIL's, and no file under
  `~/.claude` holds the probe's prompt text (the only hit is this audit session's own transcript). `memory_paths.auto`
  is announced but never created.
- `--safe-mode` (documented: disables CLAUDE.md, skills, installed plugins, hooks, MCP, custom agents) also works with
  OAuth on this box. It also drops `memory_paths`. `--bare` cannot be used here (ANVIL: "Not logged in").

PENDING

## Answers to ANVIL

PENDING

## Not checked

PENDING

muse-mcp-pin: server.py c3fb02f117aade543972440df8ec378deba1a091400baefb3982c53726bf10e1
muse-mcp-pin: scope.json f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3
muse-mcp-pin: stepup.py 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b
muse-mcp-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
muse-mcp-pin: drafter-prompt.md 7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3
muse-mcp-verdict: PENDING

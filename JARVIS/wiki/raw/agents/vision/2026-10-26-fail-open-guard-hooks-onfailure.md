---
agent: vision
query: Fail-open vs fail-closed in guard hooks and policy checks - why a gate that "denies on bad input" still allows on crash, missing interpreter or timeout, and how onFailure "block", exec-form interpreters and server-side requiresUserInteraction move enforcement to a layer that can't silently disappear
date: 2026-10-26
mode: concept
domain: secure-coding
top_finding: In Claude Code a PreToolUse hook blocks ONLY on exit 2 (or a deny decision); every other outcome - exit 1, crash, can't start, timeout, bad JSON - lets the tool run unless the entry sets onFailure "block". Live proof on this repo - compass-protect.ps1's own DENY branch exits 1 (Write-Error under ErrorActionPreference Stop throws before `exit 2`), so the compass.md guard has been inert since 2026-05-20.
applies_to: [jarvis]
connects_to: [2026-05-20-ultron-jarvis-config-hygiene, 2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects]
---

# Fail-open vs fail-closed in guard hooks and policy checks

VERIFY: (1) compass-protect.ps1 exits 1 on its deny path (measured outside the harness, 3 runs); (2) Claude Code treats PreToolUse exit 1 as non-blocking (docs, not live-tested here because a live test would write compass.md); (3) `onFailure: "block"` on the compass entry would have converted that exit 1 into a block.

## Mode
concept - Kenneth hit this for real (Ultron jarvis 2026-10-19, N-1, P1), so the goal is the reusable mental model plus the concrete fix list. The application section covers every guard on the JARVIS hook surface and does not stop at the one Ultron flagged.

## Answer
A guard has two fail directions, and they are set in different places. The **decision** direction is what the script does with inputs it understands, e.g. deny on malformed JSON. The **mechanism** direction is what the *host* does when the script never gets to decide: it crashes, the interpreter is missing, it times out, or it prints garbage. In Claude Code the mechanism direction defaults to **open**. Only exit 2, or a valid `permissionDecision: "deny"`, blocks. Exit 1, can't-start, timeout and invalid output are "non-blocking errors" and "the action goes ahead" [1]. Since v2.1.295, `"onFailure": "block"` on a `command`/`http` hook flips the mechanism direction to closed [1]. The strongest layer is one the agent's own filesystem cannot reach. An MCP server that marks a tool `_meta["anthropic/requiresUserInteraction"]: true` forces a prompt on every call, even in `bypassPermissions`. It is auto-denied in `dontAsk`, and a hook `"allow"` cannot skip it [2][3]. **Exec form does not pin the interpreter.** It removes the shell, but it still resolves `command` on PATH [1]. Pinning needs an absolute path.

## How it works

**The principle (1975, still the bar).** Saltzer and Schroeder's *fail-safe defaults*: base access decisions on permission rather than exclusion, so that the default when the mechanism fails is no access [4]. MITRE files the violation as CWE-636, "Not Failing Securely ('Failing Open')". When the product hits an error, it "fall[s] back to a state that is less secure" and "inherits the weaknesses associated with that state" [5]. CWE-636 is a child of CWE-755 (improper handling of exceptional conditions) and the parent of CWE-455 (non-exit on failed initialization) [5].

**Claude Code's hook contract (docs read 2026-10-26; installed CLI 2.1.310).**
- Exit 0: any JSON fields printed are applied, and the action proceeds unless they deny it [1].
- Exit 2: blocks on blocking events. For PreToolUse it routes like `"deny"`, with stderr as the reason. Exit 2 wins even if stdout says `"allow"` [1].
- Any other exit, failure to start, invalid JSON: "The action goes ahead", unless the hook's failure is set to block. The docs call this out directly: "Exit code 1 without valid JSON output is a non-blocking error ... even though 1 is the conventional Unix failure code. If your hook is meant to enforce a policy, use `exit 2`." [1]
- Timeout: the hook is cancelled and its output discarded. "don't count on a stalled hook to act as a gate." The default timeout is 600 s for command hooks [1].
- `onFailure: "block"` (v2.1.295+) applies to can't-start, any exit other than 0/2 ("even if it printed JSON that allows the action"), timeout, invalid output, and HTTP non-2xx. It behaves like exit 2 on that event and has no effect on Stop/SubagentStop/background hooks [1].
- Multiple PreToolUse hooks run in parallel, with precedence `deny > defer > ask > allow`. A hook `"allow"` never overrides a deny or ask *rule* [1]. A blocking hook (exit 2) beats an allow rule because it runs before rules are evaluated [3].
- Exec form: setting `args` spawns `command` directly with no shell, "resolve[d] as an executable on PATH" [1]. That closes shell quoting and injection bugs in the launcher line. It does **not** stop PATH hijack or a broken venv from changing which interpreter runs. With `onFailure: "block"`, a missing interpreter becomes a block instead of an allow. A *wrong but working* interpreter that runs a tampered script is a different problem, and only an absolute path plus a file the agent can't write closes it.

**Why the script's own "fail-closed" isn't enough.** A script that wraps `main()` in `try/except: exit 2` only controls failures that happen *inside* the interpreter after it starts. Interpreter-not-found, interpreter-crashes-on-startup, a WindowsApps redirector stub that exits non-zero, a timeout, and a host-language quirk in the error path itself (see compass-protect below) all happen outside that `try`. The mechanism direction belongs to the host, so it has to be set on the host (`onFailure`) or moved to a layer the host can't skip (server-side `requiresUserInteraction`).

**Layer ladder (weakest to strongest), each with what defeats it:**
1. Prompt-level instruction ("never call X"): defeated by prompt injection or drift.
2. Hook with default `onFailure`: defeated by any crash, missing interpreter, timeout, or exit 1.
3. Hook with `onFailure: "block"`: defeated by an agent with Write that rewrites the hook script to `exit 0`, or by a launcher with `--settings '{"disableAllHooks":true}'` [1].
4. Permission deny rule / `--disallowedTools`: defeated by a launcher that omits it.
5. Server-side `requiresUserInteraction: true` [2]: it lives in the MCP server's `tools/list` response, outside the agent's settings, hooks and permission mode. It is defeated only by editing the server code or registering a different server. In `dontAsk` the call is denied, not allowed [3].

## How this applies to Kenneth's stack

This originated from Ultron's 2026-10-19 audit (N-1, P1) of the `vercel-write-gate` hook. The security ledger records it as open: "policy hook fails OPEN: no onFailure:"block", python resolved from PATH (Hermes venv, then WindowsApps redirector stub) ... hook file editable by a bypass agent". It was the only wall for five bypass launchers (`reflect.ps1`, `reflect-gt.ps1`, `reflect-gt-decisions.ps1`, `eval-gate.ps1`, `clipping-watcher.ps1`). Today's state on disk, checked 2026-10-26:

**1. compass-protect.ps1 has never blocked. NEW, live, P1-class (verified here).** `.claude/hooks/compass-protect.ps1:9` sets `$ErrorActionPreference = "Stop"`. On the deny branch, `:39` calls `Write-Error "compass.md is sacred..."`. Under Stop, `Write-Error` is a *terminating* error, so `exit 2` at `:40` never runs and control jumps to `catch`. The catch at `:45` calls `Write-Error` again, outside any try. That terminates the script with **exit code 1**, so `exit 2` at `:46` is also unreachable. Measured (`powershell -NoProfile -File compass-protect.ps1`, stdin = Write to `C:/Users/lionelke/Downloads/JARVIS/compass.md`, `CLAUDE_SLASH_COMMAND` empty): **exit=1**. The stderr text is the "crashed: compass.md is sacred" message. Malformed stdin also gives **exit=1**, and a benign path gives exit=0. Per [1], PreToolUse exit 1 is non-blocking, so the Write proceeds. The file comment at `:42` says "Fail closed", but the behavior is fail-open on *both* the decision path and the crash path. This is the PowerShell version of "exit 1 is the conventional failure code" that the docs warn about. The hook is unchanged since `e54e5933` (2026-05-20), so CLAUDE.md section 3 rule 5 ("Compass is sacred") has rested on a guard that only *prints* a refusal. Caveat: the harness-side behavior is from the docs, not a live Write. A live test would modify `compass.md`, which this run must not do. compass.md's last commit is `353999c4` (2026-06-20, an auto-commit), so nothing here shows the guard was ever actually bypassed. (inference) The 06-20 change may have been a legitimate `/compass refresh`, and this audit can't tell.
- **Fix (XS, verified on a scratch copy):** replace both `Write-Error "..."` calls with `[Console]::Error.WriteLine("...")`. Patched copy: deny gives **exit=2**, malformed stdin gives **exit=2**, benign gives exit=0. **And** add `"onFailure": "block"` to the `Write|Edit` entry in `.claude/settings.json`. That alone would have turned this bug's exit 1 into a block, which is exactly the belt this class needs.

**2. vercel-write-gate: N-1 fix 1 has LANDED. Fix 2 has not.** `.claude/settings.json` now carries `onFailure: "block"`, `timeout: 10` on the `mcp__vercel__vercel_(promote|rollback|redeploy|set_env)` entry (read 2026-10-26). Crash, missing interpreter and timeout now block. Still open: `grep requiresUserInteraction jarvis-mcp-vercel/index.mjs` gives **0 hits**, so layer 5 is absent. The hook script remains rewritable by any bypass agent with Write. Ultron's N-1 noted that compass-protect does not cover `.claude/hooks/`, and as of finding 1 compass-protect covers nothing at all. Until the four write tools carry `_meta["anthropic/requiresUserInteraction"]: true` (Ultron named SDK 1.32.1 for `registerTool` `_meta` support), a prompt-injected clipping-watcher run can change the gate's code and then pass through it. The docs confirm the flag survives `bypassPermissions` and that a hook `"allow"` can't skip it [2][3]. One trade-off to plan for: `dontAsk` and headless runs will be **denied** these tools [3], which is the intent here. The ledger also records a May 2026 bypass-mode regression around this flag that was closed in June [7] (scraped, orientation only). Re-test on 2.1.310 before relying on it.

**3. escape-guard.py is fail-open by design, and that is correct for its class.** `escape-guard.py:15`: "Any crash exits 0: a broken guard must never block every shell call". The launcher also exits 0 when the file is missing. Probed: `[1,2]`, `not json`, empty, `tool_input:null`, and a numeric command all give exit 0. That is the right call, because this is a *hygiene* guard against escape collapse, not a security boundary. Failing closed would brick every Bash/PowerShell call on a broken venv. **Do not add `onFailure: "block"` here.** The durable rule: **classify each guard as a security gate or a quality guard before choosing its fail direction, and write the class in the file header.** Security gates fail closed at the mechanism (`onFailure`). Quality guards fail open and say so.

**4. The general audit checklist for any JARVIS guard (hooks, `fleet-deny`, the revolver egress guard, send gates):**
- Run the deny path through the real launcher and assert the exit code is 2. Asserting only that "it printed a refusal" is not enough, and finding 1 is the proof (cf. the 2026-08-25 brief: a test must be able to fail).
- Feed it malformed input, a missing file, and a missing interpreter, and record the exit code for each.
- For any security gate: `onFailure: "block"` plus a short `timeout` (the default is 600 s, and a hang is an allow).
- Write the error path in the host language without exceptions. In PowerShell under `ErrorActionPreference = "Stop"`, never use `Write-Error` in a path that must reach `exit N`; use `[Console]::Error.WriteLine`. In Python, `sys.exit(2)` inside `except` is fine, but a `sys.stderr.write` that raises (encoding) is not. Write with `errors="replace"`.
- Ask what happens if the agent rewrites this file. If the answer is "the gate disappears", the gate needs a layer outside the repo (server-side flag, deny rule in user/managed settings, or the tool simply not loaded for that launcher).

## How this connects to the wiki
- Strengthens: `[[2026-05-20-ultron-jarvis-config-hygiene]]` - the first Ultron pass on the same `.claude/` surface. This adds the fail-direction axis it didn't cover.
- Strengthens: `[[2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects]]` - authorization for agent effects has to be enforced at the effect boundary (the tool server), not in agent-editable config.
- Builds on prior Vision briefs (raw, not yet pages): `2026-07-31-fail-closed-gates-over-llm-written-data`, `2026-09-08-fail-closed-configuration-design`, `2026-09-18-allowlist-vs-denylist-fail-direction`, `2026-08-25-regression-tests-that-can-fail`. Those covered the *decision* direction. This brief adds the *mechanism* direction, set by the host.
- New page worth writing: `[[fail-safe-defaults]]` - concept page with Saltzer-Schroeder, CWE-636, and the decision vs mechanism split, with all five briefs hanging off it.
- New page worth writing: `[[claude-code-hook-contract]]` - exit-code table, `onFailure`, precedence, exec form. Several JARVIS agents re-derive this every audit.

## Where we're uncertain
- Finding 1's harness-side outcome rests on the docs [1], not on a live Write to compass.md (forbidden this run). Ultron can confirm safely by pointing a scratch project's hook at a scratch `compass.md` under headless `claude -p`.
- `onFailure` is documented as v2.1.295+. The installed CLI is 2.1.310, but agents launched from other installs (Hermes profiles, an older global npm) may ignore the key silently. (unverified) Whether an unknown key is ignored or rejected on older versions is not stated in the docs.
- `requiresUserInteraction` behavior is documented [2][3], but the bypass-mode regression report [7] shows it has broken before. Treat it as needing a live check per CLI upgrade.
- I did not read `vercel-write-gate.py` for the same `Write-Error`-style trap. It is Python and was probed by Ultron on 10-19 (deny on non-JSON stdin), so it's lower risk. Not re-verified today.

## If Kenneth wants to push further
- A tiny `bin/hooks/selftest` that pipes a fixed corpus (deny case, benign case, malformed JSON, empty) through every `.claude/settings.json` hook command *exactly as the harness launches it* and asserts exit codes. It runs in `/weekly` next to `registry.py check`. It would have caught finding 1 five months ago.
- Second pass: tamper resistance for agent-side guards. User/managed-settings hooks vs project hooks, `disableAllHooks` precedence, and moving guard scripts outside every bypass agent's write scope.

## Sources

Accessed 2026-10-26. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Claude Code docs - Hooks reference.** https://code.claude.com/docs/en/hooks - exit-code semantics, `onFailure` (v2.1.295+), timeout defaults, exec form via `args`, PreToolUse decision precedence, `disableAllHooks`. Tier: primary.
2. **Claude Code docs - MCP, "Require approval for a specific tool".** https://code.claude.com/docs/en/mcp#require-approval-for-a-specific-tool - `_meta["anthropic/requiresUserInteraction"]: true` prompts in acceptEdits/auto/bypassPermissions, ignores allow rules, denies in dontAsk. Tier: primary.
3. **Claude Code docs - Permissions.** https://code.claude.com/docs/en/permissions - mode table (dontAsk denies requiresUserInteraction tools), hook "allow" doesn't skip that prompt, exit-2 hook beats allow rules. Tier: primary.
4. **Saltzer, J. H. and Schroeder, M. D., "The Protection of Information in Computer Systems," Proc. IEEE 63(9), 1975.** https://www.cs.virginia.edu/~evans/cs551/saltzer/ - the fail-safe defaults principle. Tier: primary.
5. **MITRE CWE-636: Not Failing Securely ('Failing Open').** https://cwe.mitre.org/data/definitions/636.html - definition, parents CWE-657/CWE-755, child CWE-455. Tier: primary.
6. **Local source and measurements, JARVIS @ 7a47e411 + working tree.** `.claude/settings.json`, `.claude/hooks/compass-protect.ps1:9,39-46`, `.claude/hooks/escape-guard.py:15,71-76`, `jarvis-mcp-vercel/index.mjs` (0 hits for requiresUserInteraction). Exit codes measured via `powershell -NoProfile -File` and `python -I -c` with the settings.json launcher strings. Patched copy tested in `%TEMP%\vision-probe\scratch`. Tier: primary.
7. **Issue report: "Regression: Bypass Permissions mode blocks MCP tools with requiresUserInteraction flag."** https://claudeissues.com/issue/58757-bug-regression-bypass-permissions-mode-blocks-mcp-tools-with-requiresuserinterac - shows the flag's enforcement has changed across versions. Tier: scraped.
8. **Ultron audit 2026-10-19, jarvis-mcp-vercel (N-1).** JARVIS/wiki/raw/agents/ultron/2026-10-19-jarvis-mcp-vercel.md - origin finding, launcher list, PATH resolution order. Tier: primary (internal audit).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-26-fail-open-guard-hooks-onfailure.md - ready to /ingest after save.

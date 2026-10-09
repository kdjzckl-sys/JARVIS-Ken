---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-08
scope: jarvis-mcp-vercel placeholder patch (envValue/isPlaceholder in lib/shape.mjs, env reads + boot stderr line in index.mjs, 4 new selftests). Patch as regenerated (CRLF churn removed).
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 0
top_finding: Clean. The only issue is P3: the "exactly '1'" comment on writesLive no longer describes the trim, and the trim itself is acceptable.
verdict: SHIP
---

# jarvis-mcp-vercel placeholder patch: MCP gate, 2026-10-08

## Verdict: SHIP

No P0, P1 or P2 findings. One P3 comment fix, which can go in with the patch or after it.

## Scope

In scope: `os/forge/proposals/2026-10-08-vercel-mcp-placeholder/jarvis-mcp-vercel.patch` (the regenerated version) and the `patched/` copies. I diffed `patched/lib/shape.mjs` against the live file with CR stripped. The only difference is the 22 added lines (envValue and isPlaceholder). Nothing else in the file changed, so the redactor, writeGate, seg and redactEnvList are all byte-identical to the live code. `index.mjs` differs only in the env-read block and the `writesLive` line.

Not touched: `jarvis-mcp-vercel/` and `.mcp.json`. I read them and edited neither.

Selftest: running `node selftest.mjs` in `patched/` gave **40 passed, 0 failed**. This matches ANVIL's result.

## Threat model

1. The operator misconfigures the server: an env var left unset, a stray space, or a placeholder that was never expanded. This is the realistic case, and it is the one that caused the 403 outage.
2. A prompt-injected session tries to get writes to go live or get the token printed. Env is fixed at boot and the model cannot set it, so the only paths are values the server prints or returns.

## Checks

**(1) VERCEL_ALLOW_WRITE fails closed. Pass.**
`writeGate(envValue(x))` returns either `""` or the trimmed raw value, and writeGate still requires `=== "1"`. I probed these inputs and every one evaluates to false:
- the placeholders `${VERCEL_ALLOW_WRITE}`, `${VERCEL_ALLOW_WRITE:-1}`, `${1}` and `%VERCEL_ALLOW_WRITE%`
- `$1` and `%1%`, which don't match the placeholder regexes, pass through unchanged, and are not "1"
- `01`, `1.0`, `true`, `yes`, `"1"`, `'1'` and `1 # on`

The only values that newly turn writes on are ones whose non-whitespace content is exactly `1`: `" 1 "`, `"1\n"`, BOM+`1` and NBSP+`1`.

**My ruling on the trim: acceptable, do not revert.** Every newly accepted value is an unambiguous "on". No value that meant "off" or "unset" can now turn writes on. The env is operator-set at boot, so the model has no way to supply one. The trim also fixes a real false-off on this Windows box: `set VERCEL_ALLOW_WRITE=1 && ...` in cmd stores `"1 "`. Reverting to raw `writeGate(process.env.VERCEL_ALLOW_WRITE)` would also bring back a literal `${VERCEL_ALLOW_WRITE}` as an input to the gate. That is still false, but it means two read paths for one var. The selftest now pins the trim behavior (`writeGate(envValue(" 1 ")) === true`), so it is deliberate rather than accidental.

**(2) Token leak. Pass.**
- **The new stderr line:** it interpolates only `UNEXPANDED`, which is the constant `ENV_KEYS` filtered by `isPlaceholder`. Names only; no value can reach the string.
- **Other places the token surfaces:** `whoami` prints `set`/`MISSING`, and the `!TOKEN` warning is constant text.
- **The redactor:** it is now built from the trimmed token, which is the same string sent in `Authorization: Bearer ${TOKEN}`, so the redacted string and the sent string are identical. If the raw value carried whitespace, the trimmed token is a substring of it, so any upstream echo of either form is still caught. Verified: `makeRedactor(envValue("  tok123  "))` turns `"x  tok123  y tok123"` into `"x  [REDACTED]  y [REDACTED]"`.
- **A token that reads as a placeholder:** TOKEN becomes `""`, so no request is sent and the identity redactor never handles a credential.

**(3) Honored values wrongly dropped. Pass.**
A value is dropped only if, after trim, it is entirely `${...}`, `$IDENT` or `%IDENT%`. Real values can't take that shape:
- Vercel tokens are alphanumeric.
- Team ids are `team_...` and project ids are `prj_...` or a project name.
- Team slugs and project names allow only `[a-z0-9-]`, with no `$`, `%` or braces.

A value with a placeholder inside it, such as `my-${weird}-slug`, is kept, and a test covers this. Trimming can't corrupt an id, because none of these formats allow leading or trailing whitespace.

**(4) ReDoS / regex. Pass.**
There are three regexes. Each is anchored and has a single quantifier over a negated or simple class, with no nesting and no alternation. They run once each at boot on operator-controlled env, never on model input. Adversarial 5 MB inputs for all three patterns finished in 69 ms total.

## Findings

### P3: backlog

#### [P3-1] The "exactly '1'" comment no longer describes what the gate does
- **Where:** `index.mjs` comment above `writesLive` ("Writes only leave dry-run when VERCEL_ALLOW_WRITE is exactly \"1\"").
- **What:** The value is now trimmed first. The comment misstates the security gate, and that is how the next editor gets it wrong.
- **Fix:** `/** Writes leave dry-run only when VERCEL_ALLOW_WRITE is "1" (surrounding whitespace ignored; placeholders read as unset). */`
- **Effort:** XS

## Not checked

- **Live calls against Vercel with a real token:** I did not make any. Whether dropping the slug placeholder actually ends the 403 is a functional question. It is ANVIL's `probe.mjs` run, not this gate.
- **The `.mcp.json` placeholder pass-through:** the root cause in Claude Code is still there. Any other self-hosted MCP that reads `${VAR}` env raw has the same bug. This patch fixes one server only.
- **The account-level token scope:** I did not re-audit it. It is still tracked at ledger line 130, which covers the remote Vercel MCP, and the same conditions apply to the token used here.

## For Vision (knowledge-gap topics)

None. This was a one-off integration mismatch, not a missing mental model.

## Next pass

Grep the other local MCP servers in `.mcp.json` for raw `process.env.X ?? ""` reads of `${...}`-passed vars. Any server whose code treats a truthy value as configured has the same latent failure.

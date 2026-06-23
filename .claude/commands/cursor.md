---
description: Hand a scoped task to Cursor — write/refresh the repo's .cursor/rules from its conventions, assemble the context pack, then gate the resulting diff through code-review + Ultron.
---

# /cursor [task]

Bridge a build task to Cursor, the other build surface. Cursor builds fast but off-rails by default — this skill puts it on rails: derive a `.cursor/rules` file from the repo's real conventions and the security defaults Ultron enforces, assemble the exact context pack and acceptance the task needs, produce the Cursor-ready prompt, then — once Cursor has built — gate the diff through `/code-review` and Ultron's `/audit`. Cursor is the hands; the rules file and the audit are the guardrails.

## Read

- The target repo — conventions across each layer (component patterns, route/auth pattern, error shape, styling, folder layout), the test/build commands, and any existing `.cursor/rules` or `.cursorrules`.
- `acceptance.md` / `PLAN.md` if the task came from `/spec`.
- The stack defaults + the secure-by-default rules Ultron holds (auth on every route, parameterized queries, RLS by default, no secrets in client bundle, validate at the boundary).

## Steps

1. Scope the task tightly — one feature or slice. Vague scope is where Cursor goes off-rails.
2. Write or refresh `.cursor/rules/<name>.mdc` (or `.cursorrules` if that's the repo's convention) capturing: the stack, the layer conventions Cursor must match, the security defaults (non-negotiable), and "no secrets in tracked files / `NEXT_PUBLIC_*`."
3. Assemble the context pack — the files Cursor should open, the acceptance conditions, the conventions, and the explicit "out of scope" list.
4. Produce the Cursor-ready prompt: the task, the acceptance, the rules reference, and the gate it must pass (`rtk tsc` / lint / test). Hand it to Kenneth to run in Cursor (this skill preps and gates; Cursor does the editing in its own session).
5. After Cursor builds, review the diff here: run `/code-review` for correctness, then route every security-sensitive surface to Ultron `/audit`. Report green status + Ultron's verdict. Nothing Cursor produced ships unaudited.

## Rules

- The rules file and the audit are the guardrails — don't skip writing `.cursor/rules` "because it's a small task." Off-rails small tasks are how secrets leak and auth gets skipped.
- Cursor is a build surface, not a security authority — Ultron `/audit` gates its output exactly like Claude Code's.
- Keep `.cursor/rules` in sync with the repo's real conventions; a stale rules file teaches Cursor the wrong patterns.
- No secrets into the context pack or the rules file — reference env var names, never values.
- This skill preps + gates; it does not drive Cursor's editor. For building directly in this session, use `/build`. For autonomous many-iteration builds, `/build-loop`.

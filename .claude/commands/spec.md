---
description: Turn a rough idea into a buildable contract — PLAN.md checklist + acceptance.md definition-of-done — that /build, /build-loop, and Cursor all execute against.
---

# /spec [idea or feature]

Before you build, write the contract. Turn a rough idea into the two files every build surface reads: `acceptance.md` (the definition of done — what "finished and correct" means, as checkable conditions) and `PLAN.md` (the ordered checklist of `- [ ] task` lines). A sharp spec is what lets `/build-loop` run unattended and Cursor stay on-rails — the harness gates on exactly what this file says. A loose spec ships a loose product faster.

## Read

- The target repo — its stack, test/build commands, and conventions, so the acceptance gate uses commands that actually exist (`npm run typecheck`, the real test runner, etc.).
- `bin/loops/templates/acceptance.template.md` — the canonical acceptance shape; start from it.
- Any `decisions/` that constrain the build.

## Steps

1. Pin down scope: what's in, what's explicitly out, prototype vs production. State assumptions; flag what you're unsure of rather than inventing requirements.
2. Write `acceptance.md` in the target repo (from the template): the definition of done as concrete, checkable conditions — including the gate commands (typecheck/lint/test/build) that must exit 0, and any behavior that must be demonstrable.
3. Write `PLAN.md` in the target repo: an ordered checklist of `- [ ] task` lines, each a single shippable increment, security-sensitive items tagged so they route to Ultron.
4. Name the gate explicitly — the exact commands `/build-loop`'s harness will run. If you can't write the gate without lying about what "done" means, say so: that work wants Kenneth in the loop, not an autonomous loop.
5. Report the slice count, the gate, and the handoff: "Run `/build` for a guided build, `/build-loop` for autonomous, or `/cursor` to hand it to Cursor."

## Rules

- The spec is a contract, not prose — every acceptance line must be checkable, not aspirational.
- No fabricated requirements. If the idea is underspecified, ask one or two sharp questions, don't invent flows.
- Gate commands must be real commands in the target repo — verify they exist before writing them into acceptance.
- Don't write `PLAN.md`/`acceptance.md` into the JARVIS repo root for product work — they belong in the target product repo.
- Security-sensitive plan items get tagged for Ultron; the spec never declares a security surface "done" on its own.

---
description: Stand up a new project, feature, or route from zero — smallest correct skeleton, wired and running.
---

# /scaffold [what]

Stand up new code from nothing — a project, a feature, a route, a page. The goal is the smallest correct skeleton that actually runs, matched to the stack and conventions in play. Not a wall of boilerplate; the clean bones you build on.

## Read

- The repo you're scaffolding into — at least one sibling file (naming, import style, folder layout, how routes/components are organized). For a fresh repo, the stack defaults below.
- `feedback_vibecoding_stack` rules if this is a prototype.

## Decide the world first

- **Prototype / demo / pitch:** React + TypeScript + Tailwind, Framer Motion light, **one responsive dark-theme page**. No backend, no auth, no multiple pages, no invented flows. Frontend-only waitlist form if asked. Make it work in one attempt. **Don't over-engineer.**
- **Production (Alt. Ego, PropSignal, client deliverable):** Next.js (App Router) + Supabase. Correctness and architecture first. Wire the full vertical slice — page → API/server action → query → schema.

If unsure which, ask one question: "throwaway demo or ships to users?"

## Steps

1. Confirm the world (prototype vs production) and the surface — what page/route/feature, what data, what it must do.
2. Lay the smallest correct skeleton. Match repo conventions; don't impose a new framework, ORM, or state lib without saying why.
3. For production, wire it end to end — a scaffold that renders with no data path is half-done; say so if you stop there on purpose.
4. Install what's needed, start the dev server / run the build, confirm it comes up. Don't hand back code you never ran.
5. Summarize what you shipped and the next concrete step.

## Rules

- Ship complete and running — no `// TODO`, no stubbed functions left for Kenneth.
- Flag any auth / payments / RLS / secrets surface for an Ultron pass before deploy.
- No secrets in tracked files. `NEXT_PUBLIC_*` is in the client bundle — keep sensitive values server-side.
- Don't `git push` or deploy. Local, working, committed by the auto-commit hook is the finish line.

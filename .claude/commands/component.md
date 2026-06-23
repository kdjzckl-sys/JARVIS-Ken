---
description: Build a React + Tailwind component that matches the repo's conventions — typed, responsive, dark by default.
---

# /component [what]

Build one React component, in TypeScript, styled with Tailwind, matching the conventions of the repo it lands in. Premium/minimal aesthetic, dark theme by default. Framer Motion only where motion earns its place — not on everything.

## Read

- An existing component in the same repo — match prop typing, file/folder convention, styling approach (Tailwind classes vs. any abstraction in use), and whether it's a server or client component.
- `feedback_content_visual_defaults` for the visual language (premium, cinematic, minimal, dark).

## Steps

1. Confirm: what the component renders, its props, its states (loading / empty / error / interactive), and whether it needs client interactivity (`"use client"`) or stays a server component.
2. Build it — typed props (no `any`), accessible markup (labels, roles, keyboard), responsive Tailwind. Dark theme.
3. Wire real states, not just the happy path — loading, empty, and error if it fetches anything.
4. Add it to a page or a story/example so it actually renders, and run `rtk tsc` + the dev server to confirm it mounts clean.

## Rules

- Match the repo's component patterns — don't introduce a new styling system or state lib.
- Faceless content defaults (no selfies / talking-head imagery) for Alt. Ego-facing surfaces.
- Keep client components lean — push data fetching to the server boundary where the framework allows.
- For prototypes: one page, no backend, don't over-engineer. For production: typed, accessible, real states.

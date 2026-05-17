# Projects

Discrete projects with a start, a definition of done, and an end. If it doesn't have a finish line, it's an **area** (see `areas/`), not a project.

## Conventions

- One file per project: `projects/<slug>.md`.
- Copy `_template.md` as a starting point.
- Status field at the top: `active | paused | shipped | killed`.
- Every project belongs to a parent area — name it in the file. When the project ships, archive the file (move to `projects/_archive/` or prepend `[shipped]` to the slug — Kenneth picks his convention as the archive grows).

## Why projects are separate from areas

Areas are forever (Training, School, Family). Projects end (Alt. Ego beta launch, summer 2026; "build the M&A deal-sourcing tracker"). Mixing them muddies the picture of what's actually active.

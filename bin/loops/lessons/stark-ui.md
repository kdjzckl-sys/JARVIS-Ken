# Lessons - stark (UI libraries)

Written by bin/loops/reflect.ps1 (operational lane, NO taste rubric) from vision's UI
dossiers in JARVIS/wiki/raw/agents/vision/. Curated only by bin/loops/curate.ps1.
Newest first, capped at 12.

PROVENANCE, stated because it changes what these are worth: every lesson below is
RESEARCH-DERIVED, not outcome-measured. stark is an inline pair-coding agent - it writes
no brief and has no performance.jsonl - so it has no ground truth of its own. These are
distilled from a vision dossier that was itself judged on research quality, which means
they carry the craft of a well-sourced brief and NONE of the authority of a shipped
surface that worked. No lesson here may ever be tagged [GT] until a real build outcome
resolves it. If one contradicts what a real build proves, the build wins.

<!-- reflect-artifact: 2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md|43283|20260817152604 -->
## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-18 [2026-08-18] The owned-artifact-size test: when evaluating a copy-in library, measure the actual owned code (this artifact found the shadcn dialog wrapper is ~140 lines of prop-forwarding) - if it's small enough to hand-write, the dependency's supply-chain surface (unvalidated `target` path write, `npm install` without `--ignore-scripts`) isn't worth paying for, so take the underlying primitive as a real dependency and write the thin wrapper by hand instead of pulling in the CLI.

# Lens: reliability — builds, tests and operability

**Owns:** SLIs and SLOs and where they're measured, health checks and what they're blind to, build and test gates and whether each can actually fail, torn artifacts from partial runs, detection time, rollback, logging and the single source of truth for "is it working", dependency pinning and reproducibility, flaky tests.
**Not yours:** the root cause inside the code (the other lenses find it; you ask why nothing caught it). Security gates are ultron's `/predeploy`.

## Canon (paraphrase and name the source)
- Google, *Site Reliability Engineering*: SLIs → SLOs → error budgets; eliminate toil. The **four golden signals**: latency, traffic, errors, saturation.
- Forsgren, Humble & Kim, *Accelerate* (DORA): deploy frequency, lead time, change-fail rate, time to restore.
- **A gate that can't fail is decoration.** Prove a green can go red before trusting it (the `ui-libraries` skill principle).
- **Partial failure**: every multi-step job needs a defined state after a crash at each step. Torn artifacts are the usual cause of "it worked yesterday".
- **Observability**: structured logs and one authoritative health signal. Two dashboards that disagree is a bug.
- **Reproducible builds**: lockfiles, pinned versions and model ids. An alias that shifts is a silent change.
- **Flaky tests**: quarantine and fix. A retry-until-green hides a real race.

## On this box (dated; re-verify before you cite any of it as evidence)
- False greens seen here: a stale `tsconfig.tsbuildinfo` made `tsc` exit 0 on code that doesn't typecheck. Per-file lint passed while `eslint .` OOMed at the default heap (exit 134). An OOM-killed `tsc` prints nothing and reads as clean, so judge by exit code.
- The cockpit watchdog probes `/api/status`. It's blind to build-asset skew (static 400s) and to a cold-paged 20–45 s response that still returns 200.
- StatusBus error badges lie in both directions; `runtime/agent-usage.log` is truth.
- A model pin is perishable: NVIDIA EOL'd an id eight seats used, and it was found four days later. `bin/modellab/pin-check.ps1` runs weekly.
- `/predeploy` hard-gates the production stack checklist (memory "production stack checklist").
- The auto-commit Stop hook commits the working tree between turns. Incremental edits to scripts have been clobbered mid-sequence.

## Questions, in order
1. What is the SLI for this surface, what's its SLO, and where is it measured today (if anywhere)?
2. For every gate on the path (types, lint, tests, health probe, `/predeploy`): can it fail? Name the input that turns it red. If none exists, it's a P1.
3. Crash at each step: what's left on disk, and does the next run detect and repair it or trust it?
4. Detection: if this broke at 02:00, when would anyone know, and from which signal?
5. Rollback: what's the path back, and how long does it take on this box?
6. The single test or probe that would have caught this. Name it concretely.

## Light measurements you may run
Read CI/gate scripts, health probes, launcher scripts and logs (tail). `git log -n 20 -- <path>`. Check that an artifact exists and is fresh (`Get-Item` mtime). Never run a build, a test suite or lint.

---
description: Stark audits and upgrades dependencies — CVE remediation, breaking-change migration, lockfile hygiene — in one controlled pass. Pairs with Ultron /sweep, which finds the CVEs.
---

# /deps [repo]

Stale dependencies are how a repo rots quietly — until a CVE lands or a major version breaks the build under deadline. Point this at a repo and Stark does the upgrade deliberately: patches the safe ones, migrates the majors with the changelog open, and proves the tree stays green. `/sweep` (Ultron) finds the vulnerabilities; this skill fixes them and does the version work.

## Read

- `package.json` and the lockfile; the `/sweep` output if it's been run.
- Changelogs / migration guides for any major-version bumps in play.

## Steps

1. Dispatch `stark` (`[build]`/`[fix]`) with the repo and any known-vulnerable or blocking dep.
2. Stark inventories outdated + vulnerable (`npm audit` / the `/sweep` findings) and splits them: safe patches/minors vs. majors with breaking changes.
3. Stark applies the patches/minors, then migrates each major deliberately — reads the migration guide, fixes the call sites, doesn't blind-bump.
4. After each risky change: typecheck + test + build. A red result stops that bump until it's resolved. No half-upgraded tree left behind.
5. Stark reports the before/after audit and the green build.

## Rules

- Never blind-bump a major — read the migration guide, fix the breakage, prove green.
- Commit the lockfile; a floating dependency tree is a non-reproducible one.
- Severity comes from Ultron `/sweep` — this skill remediates, sweep triages. Don't self-rate a CVE.
- One pass = verified green. Never leave the tree half-upgraded across a session.
- No fabrication — show the audit before/after and the passing build, not "should be fine now."

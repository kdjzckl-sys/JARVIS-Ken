---
agent: vision
query: Postgres backup, point-in-time recovery, and restore drills: RPO/RTO as numbers, Neon branching/PITR vs pg_dump, and why an untested restore is not a backup
date: 2026-10-09
mode: concept
domain: system-design
top_finding: A backup only counts once a restore from it has been run and checked. On Neon, how far back PITR can usefully reach equals the history window minus how long it takes to notice the problem. That history lives in the same account an agent can delete. A full restore also rolls back deletions and revocations. So Kenneth needs two timed, asserted drills: in-account (branch-from-past) and off-account (pg_dump guarded against shrinking).
applies_to: [auctus, alt-ego, jarvis]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops, supabase, propsignal-ai, containment-verification, spec-code-drift]
---

VERIFY: (1) Kenneth's actual Neon plan and `history_retention_seconds` for the Auctus portal and Alt. Ego projects. Not checked in this pass. If either is on Free, PITR reaches back 6 hours at most. (2) Whether the Neon MCP `update_project` verb exposes `history_retention_seconds` (setting it to 0 disables instant restore). (3) Whether a project recovered within Neon's 7-day deletion window keeps its branch history. Neon's docs don't say.

# Postgres backup, PITR, and restore drills

## Mode
Concept. This is a technique Kenneth needs to own and run on a schedule, not a single question. It is shaped as mechanics, then common mistakes, then a drill he can actually run.

## Answer
RPO (Recovery Point Objective) is how much data you can afford to lose. RTO (Recovery Time Objective) is how long you can afford to be down. Both are only real once a restore has been timed. GitLab had five backup mechanisms in 2017, none of them worked, and they recovered from a 6-hour-old snapshot that existed by luck [11].

Neon's instant restore is managed PITR over retained WAL (the Postgres write-ahead log of every change), and it is very good inside its window. That window is 6h on Free, up to 7 days on Launch and up to 30 days on Scale [3][5]. The window, the snapshots and the project are all controlled by one account, and the Neon MCP puts the delete verbs for all three in an LLM's tool surface. That makes Neon PITR your primary recovery path, not an independent one.

The independent copy is a logical `pg_dump` stored outside the Neon account. Its rotation must refuse to replace the last good dump with one that has shrunk, because a backup taken after a silent erasure faithfully preserves the erasure. The drill that makes either copy count: restore to the side, run an assertion manifest derived from the code (tables, columns, row-count bounds, a canary row), run an app smoke test, and record the time.

## How it works

**The numbers.** NIST SP 800-34 Rev. 1 defines RPO as "the point in time to which data must be recovered after an outage" [9]. It defines RTO as the overall length of time a system's components can be in the recovery phase before that starts to hurt the organization's mission [10]. Both are targets you choose. Actual RPO and RTO are measured in a drill, and a gap between target and measured is a finding.

**How far back PITR can actually reach (inference, built from [3][4][5]).** For silent corruption, the binding number isn't backup frequency. It's detection latency. PITR can restore to any timestamp inside the window, and Neon says down to the millisecond [4]. But you can only use it if you notice the damage before the window rolls past it. So usable reach = history window − detection latency. A silent erasure on a Friday night, found Monday morning, is outside a 6h Free window and unrecoverable by PITR.

**Postgres primitives (PG 18.6 docs).** PITR is a base backup plus an unbroken sequence of archived WAL, replayed to a recovery target: a time, a named restore point or a transaction ID. Only time and named restore points are practical [1]. Key points from the docs:
- `archive_command` must "return zero exit status if and only if it succeeds". Postgres recycles a WAL segment on exit 0, so an archiver that reports false success silently destroys your recovery chain [1].
- Each completed recovery starts a new timeline [1].
- WAL doesn't capture `postgresql.conf`, `pg_hba.conf` or `pg_ident.conf` [1]. This is the Postgres version of "the backup's scope silently excludes what matters".
- The docs' own step 10 of recovery is "Inspect the contents of the database to ensure you have recovered to the desired state" [1]. Assertion is part of the procedure, not an extra.

**pg_dump (logical).** Takes a consistent snapshot, blocks neither readers nor writers, covers a single database, and doesn't dump roles. Roles and other cluster-wide objects need `pg_dumpall` [2]. It "cannot dump from PostgreSQL servers newer than its own major version" [2]. That's GitLab's exact failure: pg_dump 9.2 against a 9.6 server produced an empty S3 bucket [11]. Custom (`-Fc`) and directory formats support selective and parallel restores via `pg_restore` [2].

Two lines in the PG 18 docs matter here. First, "except in simple cases, pg_dump is generally not the right choice for taking regular backups of production databases" [2]. Kenneth's databases are the simple case, and the reason to use it here is independence, not primary recovery. Second, restoring a dump "causes the destination to execute arbitrary code of the source superusers' choice" [2]. A dump is executable input, so check its integrity before you restore it.

**Neon specifics (vendor docs, accessed 2026-10-09; no last-updated stamps on any page).**

*History window* [3][5]
- Free: 6h default and max, "capped at 1 GB of history". The docs don't say what happens when you exceed 1 GB.
- Launch: 1-day default, 7-day max.
- Scale: 1-day default, 30-day max.
- History is stored as WAL, billed at $0.20/GB-month, and only on root branches.
- The setting is project-wide. You set it with `history_retention_seconds` via API PATCH. Setting it to 0 disables instant restore and Time Travel [5].

*Instant restore* [4]
- Works on root branches only.
- It's a full overwrite, not a merge: changes after the restore point are excluded.
- It creates a `{branch}_old_{timestamp}` backup branch, which can't be deleted. That makes the restore reversible.
- The connection string stays the same.
- Time Travel Assist runs read-only queries at a past point so you can pick the target before restoring.
- It restores the `neon_auth` schema and doesn't touch Object Storage or Functions.

*Snapshots* [3][6]
- Free: 1 manual snapshot and no schedules.
- Paid: 100 manual snapshots, plus schedules.
- Scheduled snapshots keep 35 days by default and at most. Manual snapshots never expire unless you set an expiration.
- "Deleted snapshots cannot be recovered."

*Project deletion* [7]
- A deleted project can be recovered within 7 days, via CLI/API only (`neon projects recover`).
- Branches, endpoints, snapshots and connection strings come back. Data API roles and the GitHub/Vercel/monitoring integrations don't.
- Whether branch history survives recovery isn't stated (unverified).

**Supabase (PropSignal) [8].**
- Daily backups: Pro 7 days, Team 14, Enterprise up to 30. For Free, the docs only say to export yourself with `supabase db dump`.
- PITR is a paid add-on (7, 14 or 28 days, about $100, $200 or $400 a month) with a stated worst-case RPO of 2 minutes. Turning it on stops daily backups.
- "Database backups do not include objects you store via the Storage API."
- Deleting a project permanently removes "any backups stored in S3".
- A restore takes the project offline for a time that grows with database size.

**GitLab 2017 [11].**
- A data-directory wipe meant for the secondary ran on the primary, and about 300 GB was gone.
- Every protection failed:
  - The pg_dump job used the wrong client version and left an empty S3 bucket.
  - Its failure emails were rejected by DMARC.
  - Azure disk snapshots weren't enabled on the database servers.
  - Replication was failover, not disaster recovery, and the secondary had just been wiped.
  - WAL archiving wasn't in use.
- They restored from an LVM snapshot built for staging and taken about 6h earlier, and roughly 18h went to copying data over slow disks.
- Root cause, in their words: backups weren't tested regularly "because no one owned it." Their corrective actions were automated restore testing and a named owner for data durability.

**What makes a backup real (synthesis).**
1. **Scope:** it covers what you'd actually need.
2. **Independence:** it doesn't share a failure domain with the thing it protects. Same account, same disk, same credentials and same agent tool surface all count as shared.
3. **Verified:** restored and asserted, not just written.
4. **Guarded retention:** rotation can't replace good with corrupted.
5. **An owner and an alert path someone actually reads.**

**Common mistakes:**
- **Checking only the exit code.** GitLab's dump "ran". Assert dump size, `pg_restore --list` and per-table counts.
- **Rolling back in place to undo one bad table.** A full overwrite throws away every legitimate write after T in every other table. Restore to the side and repair forward instead.
- **Restoring without re-applying what happened after T.** That includes deletions, revocations and webhook side effects (see the application section).
- **Backing up the database named "production" instead of the one the app actually writes to.**
- **A "read-only" backup job running as the owner role.**

## How this applies to Kenneth's stack

**Targets to adopt, then measure.** The targets below are proposals. The mechanism facts are cited above.

| Surface / failure | Mechanism | RPO target | RTO target | Watch |
|---|---|---|---|---|
| Auctus portal: bad write or silent erasure caught inside the window | Neon branch-from-past, then repair forward (instant restore only if the whole DB is bad) | ≈0 (pick T just before the bad write) | ≤60 min | On Free, 6h of reach covers no weekend. Launch at 7 days is the minimum that fits a portal checked a few days a week (inference). |
| Auctus portal: erasure caught after the window, Neon account lost, or snapshots deleted | Nightly off-account `pg_dump -Fc` with shrink guard | ≤24h | ≤4h (new project + `pg_restore` + Vercel env swap + redeploy) | Restoring to a new project changes the connection string. An in-place Neon restore doesn't [4]. |
| Auctus portal: project deleted by a human or agent | Neon 7-day deletion recovery [7], then the off-account dump | ≈0 if within 7 days (history retention after recovery unverified) | ≤1h | CLI/API only. Someone has to notice inside 7 days. |
| Alt. Ego (pre-beta, never had a user) | Migrations in git plus a nightly schema-only dump | n/a today | Rebuild from migrations | At beta, adopt the portal row plus a deletion ledger (below). |
| PropSignal (Supabase) | Paid tier: daily backups or PITR. Free tier: `supabase db dump` only [8] | Plan-dependent (unverified which plan) | Restore downtime grows with size [8] | Storage objects are never in the backup [8]. |
| JARVIS tracked files (`deals.json`, etc.) | Git history via the auto-commit Stop hook, plus the remote | Per-turn while the hook is alive. Unbounded when a stale `.git/index.lock` kills it silently. | Minutes (`git show <sha>:path`) | Git keeps history, so an erasure commit is reversible. But only if someone notices and the hook was running. |
| JARVIS gitignored (`.env`, `runtime/agents/*`) | None. The keys' only second copy is `%LOCALAPPDATA%\hermes` on the same disk | Unbounded for anything irreplaceable | — | The 07-28 wipe proved this. A same-disk copy isn't independent of the box (C: filled up in the WSL SIGBUS episode). |

**The five ledger findings, mapped to the mechanics:**

1. **Repo-restore wipe = a scope failure.** The restore was correct for the scope it had, and the scope silently excluded everything gitignored. It's the same shape as WAL not covering `pg_hba.conf` [1] and Supabase backups not covering Storage objects [8]. The fix is an inventory, not a better restore: classify every ignored file as rebuildable (venvs, `.next`), re-issuable (API keys: rotate from the provider) or irreplaceable (runtime state, anything no other system holds). Only the third class needs a backup path, and it needs one off the box.
2. **`/network` valid-JSON-wrong-shape erasure = a retention-guard failure.** If the round trip writes back an empty store, the next backup captures it and rotation evicts the last good copy. On the database side, the nightly dump job compares per-table row counts with the previous dump. A table going from >0 to 0 fails hard. A drop of more than 20% holds rotation (keeps the previous dump) and alerts. On the file side, the assertion is shape-aware (count of parsed records ≥ 0.8 × the previous commit), not `JSON.parse` succeeding. This is the restore-side version of [[2026-08-07-atomic-writes-lost-update-toctou-file-state]].
3. **`portal_events` absent on prod = PITR can't fix drift, it reproduces it.** No restore point contains a table that was never created there. A drill whose only check is "it connects" passes on that database. A drill that runs an assertion manifest generated from the code's table set fails on day one. That makes the drill a scheduled drift check as well, extending [[2026-08-27-schema-code-drift-startup-assertions]]. Also assert that the endpoint in the app's production `DATABASE_URL` belongs to the project you're backing up. If the app was writing somewhere other than the project named for production, the backups of "production" were protecting the wrong database (inference; the ledger doesn't say which happened).
4. **Neon MCP control-plane power = an independence failure.** Observed in this session on 2026-10-09, the Neon MCP announces "Write mode active. Destructive tools are exposed" and lists `delete_project`, `delete_snapshot`, `delete_branch`, `reset_from_parent`, `restore_snapshot`, `update_project` and `set_snapshot_schedule`. I observed the tool surface only and invoked none of them. Snapshot deletion is permanent [6]. Project deletion gives 7 days, but only through CLI/API, and only if someone notices [7]. If `update_project` accepts `history_retention_seconds: 0`, one call disables PITR for the whole project [5] (unverified for the MCP verb). Whether shrinking the window discards history that already exists is also unverified. Per [[containment-verification]], a recovery guarantee has to be independent of the actor it guards against. So the off-account dump is required, not optional. Scope the MCP's OAuth grant to dev projects only. The Neon instructions say a connection can be scoped to one project.
5. **Owner-role metrics and the deletion promise = a restore resurrects things.** Neon history keeps a deleted user's rows for the full window. Manual snapshots keep them indefinitely unless you set an expiration [6]. A full restore to T brings back every user deleted after T, and a deletion ledger stored in the same database gets rolled back with it (inference, from "full overwrite" [4]). So keep the ledger of deleted user IDs outside the database's timeline, next to the backups, and replay it before reopening traffic after any restore. The UK ICO's position is that backups must be "put beyond use" until overwritten on a schedule [12]. The ICO page doesn't cover restores. A California rule (CCPA regs, 11 CCR §7022) reportedly lets deletion from backups wait until the backup is restored or used, at which point deletion applies (LLM-only, needs primary source). Either way, `privacy.html` has to state backup retention. Run the dump job as a dedicated SELECT-only role, never the owner role. On Neon, Console/API-created roles may get elevated membership by default (unverified, check Neon's roles docs), so create the role in SQL with explicit grants.

**A restore also rolls back revocations (inference from [4]).** After an Alt. Ego or portal restore to T:
- Session and magic-link tokens revoked after T are valid again, and rotated credentials stored in the database revert. Bump a global session epoch or rotate the session signing secret after every restore.
- For the portal, Stripe webhook events processed after T disappear from the database, and Stripe won't resend events it already got an acknowledgement for. Reconcile from the Stripe API for everything after T before declaring recovery. Stripe's event retention period wasn't verified in this pass. See [[2026-09-24-webhook-exactly-once-claim-vs-lease-ack-semantics]].

**Drill A: in-account PITR (monthly, about 20 min, never touches prod).**
1. Read the project's `history_retention_seconds` and plan. That number is your PITR ceiling. Write it down.
2. Create a branch from a past timestamp T, for example now minus (window − 1h). Use the Console's create-branch-from-past-data option or the API's `parent_timestamp`. (I'm recalling the field name, not quoting it; confirm against the Neon API reference before scripting.) This is read-only with respect to prod. Instant restore is the destructive path, so don't drill with it.
3. Run the assertion manifest against the branch. Generate it from the code's schema (tables including `portal_events`, columns, foreign keys), not from the database. Add row-count bounds versus prod and a known canary row.
4. Point a local build at the branch's direct connection string and run the startup schema assertions plus one login, one read and one write.
5. Record: time to create the branch, time to verified (measured RTO), and newest row timestamp versus T (measured RPO). Delete the drill branch.

**Drill B: off-account (nightly dump, quarterly restore, about 45 min).**
1. Nightly: `pg_dump -Fc --no-owner` as the SELECT-only role, over the direct (unpooled) connection. Check `SELECT version()` first: the local pg_dump major version must be ≥ the server's major version [2]. Pooled connections can break pg_dump (inference; see [[2026-09-14-postgres-connection-management-serverless-pooling]]).
2. Encrypt the dump, record its SHA-256 in a separate place, and store it off the box under credentials no agent holds. Never inside the repo: anything not gitignored gets committed by the auto-commit Stop hook, which would put client PII (Class A data) into git history. Where Class A data may live at rest is a decision for Kenneth (`/decide`).
3. Success means all of: exit 0, size above a floor, `pg_restore --list` parses, and the shrink guard passes. Alert via `inbox.md` / the daily note, which chairman reads every morning. Not email; DMARC is what killed GitLab's alerts [11]. Stale dump age past 26h is itself an alert.
4. Quarterly: verify the hash, then `pg_restore` into a fresh Neon project or a local Postgres of the same major version. Run the Drill A manifest and smoke test, replay the deletion ledger, and time all of it. That number is your RTO for losing the Neon account.

**Drill C: JARVIS files (quarterly, 15 min).**
1. Run `git status --ignored --porcelain` and classify every ignored path as rebuildable, re-issuable or irreplaceable. Anything irreplaceable gets an off-box copy, and secrets get a password manager as the record of truth.
2. For each JSON store, check out `HEAD~N` and run the shape validator. Then check that the auto-commit hook's last-commit age is under a threshold while there are uncommitted edits. A stale `index.lock` is the silent failure.

**Owner.** GitLab's root cause was that nobody owned backups. ANVIL (forge) is the natural owner for durability and drills, with ultron gating (inference; JARVIS and Kenneth assign it).

## How this connects to the wiki
- Strengthens: `[[containment-verification]]`. A recovery guarantee that an agent with control-plane access can delete isn't contained. The backup is the containment and has to sit outside the agent's reach.
- Strengthens: `[[spec-code-drift]]`. An assertion manifest generated from code, run against a restore, is a scheduled drift detector. The `portal_events` gap is the instance.
- Strengthens: `[[jarvis]]`. The repo-restore wipe and the auto-commit hook are a backup system with a scope hole and a silent-failure mode.
- Strengthens: `[[auctus-systems-and-ops]]`. A live portal with Stripe needs a recovery number before client #N asks for one.
- Strengthens: `[[alt-ego]]`. Retention and deletion promises have to account for PITR history and manual snapshots before beta.
- Strengthens: `[[supabase]]` / `[[propsignal-ai]]`. Storage objects are outside every Supabase backup, and project deletion destroys its backups [8].
- Extends: `[[2026-08-07-atomic-writes-lost-update-toctou-file-state]]` (write-side erasure → restore-side shrink guard), `[[2026-08-27-schema-code-drift-startup-assertions]]` (the same assertions double as restore verification), `[[2026-09-28-forward-migration-defaults-absent-permission-deny]]` (a dump restored under post-migration code fails if each backup doesn't record the migration version), `[[2026-09-14-postgres-connection-management-serverless-pooling]]` (dumps over a direct connection).
- New page worth writing: `[[neon]]`. No entity page exists, yet two live products run on it. It should hold the plan, window, snapshot schedule and MCP scope per project.
- New page worth writing: `[[restore-drill]]`. Concept: scope, independence, verified, guarded retention, owner. RPO/RTO as measured numbers.

## Where we're uncertain
- Kenneth's Neon plan and history window per project weren't checked. Every RPO above depends on them.
- Neon's docs are undated. Plan limits were read on 2026-10-09 and can change. Re-read them before relying on them.
- Undocumented:
  - What happens when the Free plan's 1 GB history cap is hit.
  - Whether recovering a deleted project restores its branch history.
  - Whether shrinking `history_retention_seconds` discards existing history immediately.
  - Whether the MCP's `update_project` exposes that field.
- Neon's create-branch field names (`parent_timestamp`) are from memory, not fetched.
- The California deletion-on-restore rule (11 CCR §7022) isn't sourced (LLM-only). The ICO guidance [12] is UK law. Which privacy regime binds Alt. Ego is a legal question I didn't settle. The binding promise today is Kenneth's own `privacy.html`.
- Stripe's event retention window for post-restore reconciliation wasn't verified.
- NIST SP 800-34's full text (Maximum Tolerable Downtime, BIA method) wasn't read, only the glossary definitions.
- The RPO/RTO targets in the table are proposals. Measured numbers replace them after the first drill.

## If Kenneth wants to push further
- Run Drill A once on the Auctus portal this week and report the measured RTO and RPO and the plan's window. That turns this brief from targets into numbers. (Read-only: branch creation doesn't touch prod.)
- A follow-up dossier on Neon's storage architecture (pageserver/safekeeper, copy-on-write branches) to explain why its restore is instant and what that means for blast radius. Pair it with an ultron audit of the Neon MCP's OAuth scope.

## Sources

Accessed 2026-10-09. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **PostgreSQL 18.6 docs, Continuous Archiving and PITR.** https://www.postgresql.org/docs/current/continuous-archiving.html (base backup + WAL, the archive_command exit-0 contract, recovery targets, timelines, config files excluded, "inspect the contents"). Tier: primary.
2. **PostgreSQL 18.6 docs, pg_dump.** https://www.postgresql.org/docs/current/app-pgdump.html (consistent and non-blocking, single database, no roles, version rule, the "not the right choice for regular backups" caveat, the arbitrary-code-on-restore warning). Tier: primary.
3. **Neon docs, Plans.** https://neon.com/docs/introduction/plans (history window and snapshot limits per plan, $0.20/GB-month WAL, $0.09/GB-month snapshots). Tier: primary (vendor docs, undated).
4. **Neon docs, Instant restore.** https://neon.com/docs/introduction/branch-restore (root-only, full overwrite, `_old_` backup branch, stable connection string, Time Travel Assist, `neon_auth` included). Tier: primary.
5. **Neon docs, History window.** https://neon.com/docs/introduction/history-window (defaults and maximums, project-wide scope, `history_retention_seconds`, 0 disables restore). Tier: primary.
6. **Neon docs, Backup & restore (snapshots).** https://neon.com/docs/guides/backup-restore (snapshot limits, 35-day scheduled retention, manual snapshots never expire, deleted snapshots unrecoverable). Tier: primary.
7. **Neon docs, Manage projects (deletion recovery).** https://neon.com/docs/manage/projects (7-day recovery, CLI/API only, what is and isn't restored). Tier: primary.
8. **Supabase docs, Database backups.** https://supabase.com/docs/guides/platform/backups (daily retention per plan, PITR 2-minute worst-case RPO, Storage excluded, deletion destroys backups, restore downtime). Tier: primary.
9. **NIST CSRC glossary, Recovery Point Objective** (citing SP 800-34 Rev. 1). https://csrc.nist.gov/glossary/term/recovery_point_objective. Tier: primary.
10. **NIST CSRC glossary, Recovery Time Objective** (citing SP 800-34 Rev. 1). https://csrc.nist.gov/glossary/term/recovery_time_objective. Tier: primary.
11. **GitLab, Postmortem of database outage of January 31 (2017).** https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ (five failed mechanisms, 6h-old snapshot, ~18h downtime, "no one owned it"). Tier: primary (first-party postmortem).
12. **UK ICO, Right to erasure.** https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/ (backups put "beyond use" until overwritten; restores not addressed). Tier: primary (regulator guidance, UK).
13. **Neon changelog, 2025-12-19** (announced project recovery). https://neon.com/docs/changelog/2025-12-19. Seen in search results, not opened. Tier: primary, unread.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-09-postgres-backup-pitr-restore-drills.md — ready to /ingest after save.

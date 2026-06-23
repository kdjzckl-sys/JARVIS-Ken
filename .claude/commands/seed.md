---
description: Stark writes seed/fixture data and a one-command dev bootstrap — realistic local data, idempotent, never touching production.
---

# /seed [what]

A repo you can't run locally with realistic data is a repo you build blind. Point this at a dataset (users, sample records, a populated demo state) and Stark writes an idempotent seed script plus the dev bootstrap so a fresh checkout goes from clone to running-with-data in one command. Local and branch environments only — seeds never run against production.

## Read

- The schema being seeded and its FKs (seed order has to respect them).
- Any existing seed/fixture script or `package.json` scripts for local setup.

## Steps

1. Dispatch `stark` (`[build]`) with what needs seeding and how much (a few realistic rows beats a thousand fake ones).
2. Stark writes an **idempotent** seed (re-running doesn't duplicate — upsert or truncate-then-insert on local), respecting FK order, with data realistic enough to exercise the UI's states (empty, one, many, edge values).
3. Stark wires the bootstrap — a single script/command (env setup → migrate → seed → run) documented so Kenneth or Cursor can stand the repo up cold.
4. Stark runs it on local/branch, confirms the app comes up populated.

## Rules

- Local + branch only. A seed script must refuse to run against the production Supabase ref — guard it explicitly.
- Idempotent — running it twice leaves the same state, never duplicates.
- Realistic, not voluminous — enough to exercise real states, no PII of real people.
- No secrets in seed data or the bootstrap script — env var names only.
- No fabrication — show the app running against the seeded data.

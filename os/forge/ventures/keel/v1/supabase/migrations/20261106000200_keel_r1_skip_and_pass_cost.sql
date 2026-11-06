-- Keel v1.1, ultron 11-06 re-gate R-1 plus the model cost pass. A NEW file: applied migrations are
-- tracked by name and never edited (N-7). Written as a file only: nothing here applies it to a
-- Supabase project. No new table, no new policy: both tables already have RLS on and own-row policies.

-- ---------------------------------------------------------------------------- R-1 bounded catch-up
-- When a pass gives up on a backlog it can't list (lib/connectors/google.ts readInbox), it records
-- how far back it gave up and when, so the console can say so. Epoch milliseconds, like gmail_cursor_ms.
alter table keel.google_connections
  add column skipped_before_ms bigint check (skipped_before_ms is null or skipped_before_ms >= 0),
  add column skipped_at timestamptz;
-- keel_user's UPDATE on this table is column-scoped (20261029000100): grant exactly the two new ones.
grant update (skipped_before_ms, skipped_at) on keel.google_connections to keel_user;

-- ---------------------------------------------------------------------------- per-pass model cost
-- cost_usd per pass already exists; the token split lets the weekly receipt report cost per pass and
-- show what prompt caching saved. Counts only, no content. keel_user already holds table-level
-- select/insert/update on worker_runs, under the worker_runs_own_all policy.
alter table keel.worker_runs
  add column input_tokens       bigint not null default 0 check (input_tokens >= 0),
  add column output_tokens      bigint not null default 0 check (output_tokens >= 0),
  add column cache_read_tokens  bigint not null default 0 check (cache_read_tokens >= 0),
  add column cache_write_tokens bigint not null default 0 check (cache_write_tokens >= 0);

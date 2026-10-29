-- Keel v1 core schema (phase 1).
-- Target: Supabase Postgres 15+. Also runs unchanged on PGlite (local dev + the offline tests),
-- which is how every policy and trigger below is exercised before any real project exists.
-- Written as a file only: nothing in this repo applies it to a Supabase project.
--
-- Boundary model
--   * Everything lives in schema `keel`. PostgREST exposes `public` and `graphql_public` by
--     default, so the anon key and Supabase Auth JWTs reach nothing here.
--   * The app connects with the database connection string, server-side only. That string is
--     the primary boundary.
--   * Per-user work runs inside a transaction that does
--         select set_config('keel.user_id', '<uuid>', true); set local role keel_user;
--     keel_user is NOLOGIN, NOBYPASSRLS, and every table has RLS, so a query that forgets its
--     `where user_id = ...` still cannot touch another user's rows. This is defense in depth
--     against app bugs, NOT against SQL injection: SQL that can run can also call set_config.
--   * Owner-level ("service") access is used only to create users and sessions, look a session
--     up by token hash, and list user ids for the worker.
--
-- Send invariant, DB half (the app half is lib/send/executor.ts):
--   * executions.executor is constrained to 'fake' in phase 1. A real executor needs a migration.
--   * An execution row can only be inserted against a CONSUMED approval of the same user and
--     decision (trigger), and at most one live (pending|done) execution exists per decision.
--   * A decision can only become 'executed' if a 'done' execution exists (trigger).
--   * Approvals bind (decision, user) and (session, user) by composite foreign keys, can only be
--     inserted for a live session of the acting user (policy), live 15 minutes at most (check),
--     and keel_user may update only consumed_at (column grant).

-- ---------------------------------------------------------------------------- role + schema

do $$
begin
  if not exists (select 1 from pg_catalog.pg_roles where rolname = 'keel_user') then
    create role keel_user nologin noinherit nobypassrls;
  end if;
end
$$;

-- The connecting role must be able to SET ROLE keel_user.
grant keel_user to current_user;

create schema if not exists keel;
revoke all on schema keel from public;
grant usage on schema keel to keel_user;

-- ---------------------------------------------------------------------------- functions

create or replace function keel.current_user_id() returns uuid
  language sql stable
  set search_path = pg_catalog
as $$
  select nullif(pg_catalog.current_setting('keel.user_id', true), '')::uuid
$$;

create or replace function keel.touch_updated_at() returns trigger
  language plpgsql
  set search_path = pg_catalog
as $$
begin
  new.updated_at := now();
  return new;
end
$$;

-- ---------------------------------------------------------------------------- tables

create table keel.users (
  id                 uuid primary key default gen_random_uuid(),
  email              text not null unique check (char_length(email) between 3 and 320),
  display_name       text check (char_length(display_name) <= 200),
  google_sub         text unique check (char_length(google_sub) <= 255),
  timezone           text not null default 'America/New_York' check (char_length(timezone) <= 64),
  -- NULL = use the server default (KEEL_MONTHLY_BUDGET_USD, $25 unless overridden).
  monthly_budget_usd numeric(10,2) check (monthly_budget_usd is null or monthly_budget_usd >= 0),
  created_at         timestamptz not null default now()
);

create table keel.sessions (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references keel.users(id) on delete cascade,
  -- sha256 of the opaque cookie token; the token itself is never stored.
  token_hash  bytea not null unique check (octet_length(token_hash) = 32),
  created_at  timestamptz not null default now(),
  expires_at  timestamptz not null,
  revoked_at  timestamptz,
  user_agent  text check (char_length(user_agent) <= 512),
  check (expires_at > created_at),
  unique (id, user_id)
);
create index sessions_user_idx on keel.sessions(user_id);

create table keel.google_connections (
  user_id                  uuid primary key references keel.users(id) on delete cascade,
  google_sub               text not null check (char_length(google_sub) <= 255),
  google_email             text not null check (char_length(google_email) <= 320),
  scopes                   text[] not null,
  -- AES-256-GCM, app-side (lib/crypto/tokens.ts). AAD binds each blob to user_id + column,
  -- so a ciphertext copied to another row or column will not decrypt.
  access_token_enc         bytea not null,
  refresh_token_enc        bytea,
  token_key_id             smallint not null check (token_key_id between 1 and 255),
  access_token_expires_at  timestamptz not null,
  status                   text not null default 'active' check (status in ('active', 'revoked', 'error')),
  created_at               timestamptz not null default now(),
  updated_at               timestamptz not null default now()
);
create trigger google_connections_touch before update on keel.google_connections
  for each row execute function keel.touch_updated_at();

-- Everything the worker read. Untrusted text is stored AFTER sanitizing (lib/sanitize/untrusted.ts).
create table keel.inbox_items (
  id                uuid primary key default gen_random_uuid(),
  user_id           uuid not null references keel.users(id) on delete cascade,
  source            text not null check (source in ('fixture', 'gmail', 'gcal')),
  external_id       text not null check (char_length(external_id) between 1 and 512),
  kind              text not null check (kind in ('email_in', 'email_awaiting_reply', 'calendar_conflict')),
  occurred_at       timestamptz not null,
  counterpart_addr  text check (char_length(counterpart_addr) <= 320),
  counterpart_name  text check (char_length(counterpart_name) <= 200),
  subject           text check (char_length(subject) <= 1000),
  body_text         text check (char_length(body_text) <= 20000),
  payload           jsonb not null default '{}'::jsonb,
  created_at        timestamptz not null default now(),
  claimed_at        timestamptz,
  claim_run_id      uuid,
  processed_at      timestamptz,
  outcome           text check (char_length(outcome) <= 64),
  -- Idempotency: the same upstream item is ingested once per user, however often the worker runs.
  unique (user_id, source, external_id)
);
create index inbox_items_unprocessed_idx on keel.inbox_items(user_id, created_at) where processed_at is null;

-- The queue: drafted decisions waiting for approve / hold / kill.
create table keel.decisions (
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references keel.users(id) on delete cascade,
  inbox_item_id  uuid not null references keel.inbox_items(id) on delete cascade,
  kind           text not null check (kind in ('reply', 'calendar_move', 'nudge')),
  status         text not null default 'pending'
                 check (status in ('pending', 'held', 'killed', 'approved', 'executed', 'blocked', 'failed')),
  title          text not null check (char_length(title) <= 200),
  who            text not null check (char_length(who) <= 400),
  why            text not null check (char_length(why) <= 1000),
  context        jsonb not null default '{}'::jsonb,
  draft          jsonb not null,
  draft_version  integer not null default 1,
  model          text not null check (char_length(model) <= 120),
  held_until     timestamptz,
  decided_at     timestamptz,
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now(),
  -- Idempotency: one decision of a kind per inbox item, ever. A killed draft is never re-raised.
  unique (user_id, inbox_item_id, kind),
  unique (id, user_id)
);
create index decisions_user_status_idx on keel.decisions(user_id, status);

-- An approval is one tap, by one session, on one version of one draft.
create table keel.approvals (
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references keel.users(id) on delete cascade,
  decision_id    uuid not null,
  session_id     uuid not null,
  draft_version  integer not null,
  created_at     timestamptz not null default now(),
  expires_at     timestamptz not null,
  consumed_at    timestamptz,
  foreign key (decision_id, user_id) references keel.decisions(id, user_id) on delete cascade,
  foreign key (session_id, user_id) references keel.sessions(id, user_id) on delete cascade,
  unique (id, user_id),
  check (expires_at > created_at and expires_at <= created_at + interval '15 minutes')
);
create index approvals_decision_idx on keel.approvals(decision_id);

-- What was (or, in phase 1, would have been) sent or moved.
create table keel.executions (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid not null references keel.users(id) on delete cascade,
  decision_id   uuid not null,
  approval_id   uuid not null unique,
  status        text not null check (status in ('pending', 'done', 'failed', 'blocked')),
  reason        text check (char_length(reason) <= 500),
  -- Phase 1 has no real executor. Adding one ('gmail', 'gcal') needs a migration AND ultron.
  executor      text not null check (executor in ('fake')),
  effect        jsonb not null,
  external_ref  text check (char_length(external_ref) <= 200),
  created_at    timestamptz not null default now(),
  finished_at   timestamptz,
  foreign key (decision_id, user_id) references keel.decisions(id, user_id) on delete cascade,
  foreign key (approval_id, user_id) references keel.approvals(id, user_id)
);
-- At most one live execution per decision, whichever approval it came from.
create unique index executions_one_live_per_decision on keel.executions(decision_id)
  where status in ('pending', 'done');

create table keel.push_subscriptions (
  id               uuid primary key default gen_random_uuid(),
  user_id          uuid not null references keel.users(id) on delete cascade,
  -- The server POSTs to this URL. The app allowlists known push-service hosts before insert.
  endpoint         text not null unique check (endpoint ~ '^https://' and char_length(endpoint) <= 2048),
  p256dh           text not null check (char_length(p256dh) <= 256),
  auth             text not null check (char_length(auth) <= 64),
  user_agent       text check (char_length(user_agent) <= 512),
  created_at       timestamptz not null default now(),
  last_success_at  timestamptz
);
create index push_subscriptions_user_idx on keel.push_subscriptions(user_id);

-- Cost from day one: tokens and dollars per user per day per model (UTC days).
create table keel.usage_ledger (
  user_id             uuid not null references keel.users(id) on delete cascade,
  day                 date not null,
  provider            text not null check (provider in ('stub', 'anthropic', 'ollama')),
  model               text not null check (char_length(model) <= 120),
  calls               integer not null default 0 check (calls >= 0),
  input_tokens        bigint not null default 0 check (input_tokens >= 0),
  output_tokens       bigint not null default 0 check (output_tokens >= 0),
  cache_read_tokens   bigint not null default 0 check (cache_read_tokens >= 0),
  cache_write_tokens  bigint not null default 0 check (cache_write_tokens >= 0),
  cost_usd            numeric(12,6) not null default 0 check (cost_usd >= 0),
  primary key (user_id, day, provider, model)
);

create table keel.worker_runs (
  id                 uuid primary key default gen_random_uuid(),
  user_id            uuid not null references keel.users(id) on delete cascade,
  trigger            text not null check (trigger in ('cron', 'cli', 'dev', 'test')),
  started_at         timestamptz not null default now(),
  finished_at        timestamptz,
  status             text not null default 'running'
                     check (status in ('running', 'ok', 'paused_budget', 'error')),
  items_seen         integer not null default 0,
  items_new          integer not null default 0,
  decisions_drafted  integer not null default 0,
  model_calls        integer not null default 0,
  cost_usd           numeric(12,6) not null default 0,
  push_sent          boolean not null default false,
  error              text check (char_length(error) <= 1000)
);
create index worker_runs_user_idx on keel.worker_runs(user_id, started_at desc);

-- ---------------------------------------------------------------------------- invariant triggers

create or replace function keel.session_is_live(sid uuid) returns boolean
  language sql stable security definer
  set search_path = pg_catalog, keel
as $$
  select exists (
    select 1 from keel.sessions s
     where s.id = sid
       and s.user_id = keel.current_user_id()
       and s.revoked_at is null
       and s.expires_at > now()
  )
$$;
revoke all on function keel.session_is_live(uuid) from public;
grant execute on function keel.session_is_live(uuid) to keel_user;

create or replace function keel.decisions_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
begin
  if old.status in ('executed', 'killed', 'blocked') and new.status is distinct from old.status then
    raise exception 'decision % is % and cannot change', old.id, old.status using errcode = 'check_violation';
  end if;
  if new.draft is distinct from old.draft then
    if old.status not in ('pending', 'held', 'failed') then
      raise exception 'decision % is % and its draft is frozen', old.id, old.status using errcode = 'check_violation';
    end if;
    -- Any edit bumps the version, so an approval of version N can never execute version N+1.
    new.draft_version := old.draft_version + 1;
  else
    new.draft_version := old.draft_version;
  end if;
  if new.status = 'executed' and old.status is distinct from 'executed' then
    if not exists (select 1 from keel.executions e where e.decision_id = new.id and e.status = 'done') then
      raise exception 'decision % cannot be marked executed without a completed execution', new.id
        using errcode = 'check_violation';
    end if;
  end if;
  new.updated_at := now();
  return new;
end
$$;
create trigger decisions_guard before update on keel.decisions
  for each row execute function keel.decisions_guard();

create or replace function keel.executions_insert_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
declare
  a record;
begin
  select ap.user_id, ap.decision_id, ap.consumed_at
    into a
    from keel.approvals ap
   where ap.id = new.approval_id;
  if not found then
    raise exception 'an execution requires an approval' using errcode = 'check_violation';
  end if;
  if a.user_id <> new.user_id or a.decision_id <> new.decision_id then
    raise exception 'approval % does not cover this decision and user', new.approval_id using errcode = 'check_violation';
  end if;
  if a.consumed_at is null then
    raise exception 'approval % has not been consumed', new.approval_id using errcode = 'check_violation';
  end if;
  return new;
end
$$;
create trigger executions_insert_guard before insert on keel.executions
  for each row execute function keel.executions_insert_guard();

create or replace function keel.executions_update_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
begin
  if old.status <> 'pending' then
    raise exception 'execution % is final (%)', old.id, old.status using errcode = 'check_violation';
  end if;
  if new.status not in ('done', 'failed') then
    raise exception 'execution % can only move pending -> done|failed', old.id using errcode = 'check_violation';
  end if;
  if new.effect is distinct from old.effect or new.approval_id <> old.approval_id
     or new.decision_id <> old.decision_id or new.user_id <> old.user_id then
    raise exception 'execution % is immutable apart from its outcome', old.id using errcode = 'check_violation';
  end if;
  return new;
end
$$;
create trigger executions_update_guard before update on keel.executions
  for each row execute function keel.executions_update_guard();

-- ---------------------------------------------------------------------------- row level security

alter table keel.users               enable row level security;
alter table keel.sessions            enable row level security;
alter table keel.google_connections  enable row level security;
alter table keel.inbox_items         enable row level security;
alter table keel.decisions           enable row level security;
alter table keel.approvals           enable row level security;
alter table keel.executions          enable row level security;
alter table keel.push_subscriptions  enable row level security;
alter table keel.usage_ledger        enable row level security;
alter table keel.worker_runs         enable row level security;

-- users: a user can read their own row. Nothing else.
create policy users_self_select on keel.users for select to keel_user
  using (id = (select keel.current_user_id()));

-- sessions: no policy and no grant. keel_user can only ask keel.session_is_live().

create policy google_connections_own_select on keel.google_connections for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy google_connections_own_insert on keel.google_connections for insert to keel_user
  with check (user_id = (select keel.current_user_id()));
create policy google_connections_own_update on keel.google_connections for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy inbox_items_own_select on keel.inbox_items for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy inbox_items_own_insert on keel.inbox_items for insert to keel_user
  with check (user_id = (select keel.current_user_id()));
create policy inbox_items_own_update on keel.inbox_items for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy decisions_own_select on keel.decisions for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy decisions_own_insert on keel.decisions for insert to keel_user
  with check (user_id = (select keel.current_user_id()));
create policy decisions_own_update on keel.decisions for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy approvals_own_select on keel.approvals for select to keel_user
  using (user_id = (select keel.current_user_id()));
-- An approval can only be written by a live session of the acting user.
create policy approvals_own_insert on keel.approvals for insert to keel_user
  with check (user_id = (select keel.current_user_id()) and keel.session_is_live(session_id));
create policy approvals_own_update on keel.approvals for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy executions_own_select on keel.executions for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy executions_own_insert on keel.executions for insert to keel_user
  with check (user_id = (select keel.current_user_id()));
create policy executions_own_update on keel.executions for update to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy push_subscriptions_own_all on keel.push_subscriptions for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy usage_ledger_own_all on keel.usage_ledger for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

create policy worker_runs_own_all on keel.worker_runs for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

-- ---------------------------------------------------------------------------- grants (least privilege)

revoke all on all tables in schema keel from public;

grant select                                        on keel.users              to keel_user;
grant select, insert                                on keel.google_connections to keel_user;
grant update (scopes, access_token_enc, refresh_token_enc, token_key_id, access_token_expires_at, status)
                                                    on keel.google_connections to keel_user;
grant select, insert                                on keel.inbox_items        to keel_user;
grant update (claimed_at, claim_run_id, processed_at, outcome)
                                                    on keel.inbox_items        to keel_user;
grant select, insert                                on keel.decisions          to keel_user;
grant update (status, held_until, decided_at, draft) on keel.decisions         to keel_user;
grant select, insert                                on keel.approvals          to keel_user;
grant update (consumed_at)                          on keel.approvals          to keel_user;
grant select, insert                                on keel.executions         to keel_user;
grant update (status, reason, external_ref, finished_at) on keel.executions    to keel_user;
grant select, insert, update, delete                on keel.push_subscriptions to keel_user;
grant select, insert, update                        on keel.usage_ledger       to keel_user;
grant select, insert, update                        on keel.worker_runs        to keel_user;

-- Supabase API roles (they do not exist on PGlite): make sure they hold nothing in this schema,
-- whatever default privileges the project carries.
do $$
declare
  r text;
begin
  foreach r in array array['anon', 'authenticated', 'service_role'] loop
    if exists (select 1 from pg_catalog.pg_roles where rolname = r) then
      execute format('revoke all on schema keel from %I', r);
      execute format('revoke all on all tables in schema keel from %I', r);
      execute format('revoke all on all functions in schema keel from %I', r);
    end if;
  end loop;
end
$$;

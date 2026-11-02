-- Keel v1.1: personalized and drafts-only, on the user's own Google account (STARK-V11-BRIEF.md).
-- A new file: migrate() tracks applied files by name (ultron N-7), so no applied file is edited.
-- Written as a file only: nothing in this repo applies it to a Supabase project.
--
-- What changes, and the invariant each piece holds:
--   * Keel never sends. A real-source (gmail / gcal) approval becomes a HAND-OFF: the user gets a
--     pre-filled Gmail compose window and presses send there. keel.handoffs records it; the fake
--     executor still runs fixture-born decisions only, and executions.executor stays 'fake'.
--   * Keel learns the user only from their own connected mail and calendar, as derived facts the
--     user can see, edit and delete (profile_facts). A deleted fact leaves only a hash of its key
--     (profile_suppressions), so the next pass doesn't learn it back.
--   * Raw bodies in inbox_items are purged once drafted, at the latest 24 h after ingest. A sha256
--     of the purged text stays. A body can be purged, never rewritten (trigger).
--   * "Delete everything" runs as keel_user under RLS: the user's own rows only.

-- ---------------------------------------------------------------------------- google_connections
alter table keel.google_connections drop constraint google_connections_status_check;
alter table keel.google_connections add constraint google_connections_status_check
  check (status in ('active', 'needs_reconsent', 'revoked', 'error'));
-- internalDate (ms) of the newest INBOX message already read, so a pass lists only newer mail.
alter table keel.google_connections add column gmail_cursor_ms bigint check (gmail_cursor_ms is null or gmail_cursor_ms >= 0);
alter table keel.google_connections add column last_sync_at timestamptz;
grant update (gmail_cursor_ms, last_sync_at) on keel.google_connections to keel_user;
grant delete on keel.google_connections to keel_user;
create policy google_connections_own_delete on keel.google_connections for delete to keel_user
  using (user_id = (select keel.current_user_id()));

-- ---------------------------------------------------------------------------- inbox_items retention
alter table keel.inbox_items add column body_sha256 bytea check (body_sha256 is null or octet_length(body_sha256) = 32);
alter table keel.inbox_items add column purged_at timestamptz;
grant update (body_text, body_sha256, purged_at) on keel.inbox_items to keel_user;
grant delete on keel.inbox_items to keel_user;
create policy inbox_items_own_delete on keel.inbox_items for delete to keel_user
  using (user_id = (select keel.current_user_id()));

-- What the model read can be purged, never replaced: nothing may write new text into a stored body.
create or replace function keel.inbox_items_retention_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
begin
  if new.body_text is distinct from old.body_text and new.body_text is not null then
    raise exception 'inbox item % body can only be purged, never rewritten', old.id using errcode = 'check_violation';
  end if;
  if old.purged_at is not null and new.purged_at is distinct from old.purged_at then
    raise exception 'inbox item % was already purged', old.id using errcode = 'check_violation';
  end if;
  return new;
end
$$;
create trigger inbox_items_retention_guard before update on keel.inbox_items
  for each row execute function keel.inbox_items_retention_guard();

-- ---------------------------------------------------------------------------- hand-offs
alter table keel.decisions drop constraint decisions_status_check;
alter table keel.decisions add constraint decisions_status_check
  check (status in ('pending', 'held', 'killed', 'approved', 'executed', 'blocked', 'failed', 'handed_off'));
grant delete on keel.decisions to keel_user;
create policy decisions_own_delete on keel.decisions for delete to keel_user
  using (user_id = (select keel.current_user_id()));

-- One approval of a real-source decision, handed to Gmail. Holds no draft text and no URL: the
-- compose link is rebuilt from the frozen draft whenever it is shown.
create table keel.handoffs (
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references keel.users(id) on delete cascade,
  decision_id    uuid not null,
  approval_id    uuid not null unique,
  draft_version  integer not null,
  mode           text not null check (mode in ('url', 'copy')),
  created_at     timestamptz not null default now(),
  foreign key (decision_id, user_id) references keel.decisions(id, user_id) on delete cascade,
  foreign key (approval_id, user_id) references keel.approvals(id, user_id) on delete cascade
);
create unique index handoffs_one_per_decision on keel.handoffs(decision_id);

-- A hand-off needs a consumed approval of the same user and decision, and a real-source inbox
-- item. Fixture-born decisions go to the fake executor, never here (and real-source ones never
-- reach the executor: executions_provenance_guard).
create or replace function keel.handoffs_insert_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
declare
  a record;
  src text;
begin
  select ap.user_id, ap.decision_id, ap.consumed_at, ap.draft_version
    into a
    from keel.approvals ap
   where ap.id = new.approval_id;
  if not found then
    raise exception 'a hand-off requires an approval' using errcode = 'check_violation';
  end if;
  if a.user_id <> new.user_id or a.decision_id <> new.decision_id or a.draft_version <> new.draft_version then
    raise exception 'approval % does not cover this hand-off', new.approval_id using errcode = 'check_violation';
  end if;
  if a.consumed_at is null then
    raise exception 'approval % has not been consumed', new.approval_id using errcode = 'check_violation';
  end if;
  select i.source
    into src
    from keel.decisions d
    join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id
   where d.id = new.decision_id and d.user_id = new.user_id;
  if src is null or src not in ('gmail', 'gcal') then
    raise exception 'only a decision from the user''s own mail or calendar is handed off (source %)', coalesce(src, 'none')
      using errcode = 'check_violation';
  end if;
  return new;
end
$$;
create trigger handoffs_insert_guard before insert on keel.handoffs
  for each row execute function keel.handoffs_insert_guard();

-- decisions_guard, with 'handed_off' added: final like executed, and reachable only with a hand-off
-- row. Otherwise identical to the core version.
create or replace function keel.decisions_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
begin
  if old.status in ('executed', 'killed', 'blocked', 'handed_off') and new.status is distinct from old.status then
    raise exception 'decision % is % and cannot change', old.id, old.status using errcode = 'check_violation';
  end if;
  if new.draft is distinct from old.draft then
    if old.status not in ('pending', 'held', 'failed') then
      raise exception 'decision % is % and its draft is frozen', old.id, old.status using errcode = 'check_violation';
    end if;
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
  if new.status = 'handed_off' and old.status is distinct from 'handed_off' then
    if not exists (select 1 from keel.handoffs h where h.decision_id = new.id) then
      raise exception 'decision % cannot be marked handed_off without a hand-off', new.id using errcode = 'check_violation';
    end if;
  end if;
  new.updated_at := now();
  return new;
end
$$;

-- ---------------------------------------------------------------------------- worker runs
alter table keel.worker_runs drop constraint worker_runs_status_check;
alter table keel.worker_runs add constraint worker_runs_status_check
  check (status in ('running', 'ok', 'paused_budget', 'needs_reconsent', 'error'));
alter table keel.worker_runs drop constraint worker_runs_trigger_check;
alter table keel.worker_runs add constraint worker_runs_trigger_check
  check (trigger in ('cron', 'cli', 'dev', 'test', 'onboarding'));
grant delete on keel.worker_runs to keel_user;

-- ---------------------------------------------------------------------------- what Keel knows about you
-- Derived facts only, never a raw body. Each fact names the message or event ids it came from and
-- when it was observed. user_edited facts are never overwritten by a pass.
create table keel.profile_facts (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references keel.users(id) on delete cascade,
  kind         text not null check (kind in ('person', 'role', 'style', 'commitment')),
  fact_key     text not null check (char_length(fact_key) between 1 and 400),
  value        jsonb not null check (octet_length(value::text) <= 4000),
  source_kind  text not null check (source_kind in ('gmail', 'gcal', 'fixture', 'user')),
  source_ids   text[] not null default '{}' check (cardinality(source_ids) <= 20),
  user_edited  boolean not null default false,
  observed_at  timestamptz not null,
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now(),
  unique (user_id, kind, fact_key)
);
create trigger profile_facts_touch before update on keel.profile_facts
  for each row execute function keel.touch_updated_at();

-- A fact the user deleted, by a hash of its key only: the pass won't learn it back, and nothing
-- readable about it is kept.
create table keel.profile_suppressions (
  user_id     uuid not null references keel.users(id) on delete cascade,
  kind        text not null check (kind in ('person', 'role', 'style', 'commitment')),
  key_sha256  bytea not null check (octet_length(key_sha256) = 32),
  created_at  timestamptz not null default now(),
  primary key (user_id, kind, key_sha256)
);

create table keel.profile_state (
  user_id       uuid primary key references keel.users(id) on delete cascade,
  refreshed_at  timestamptz,
  onboarded_at  timestamptz
);

alter table keel.handoffs              enable row level security;
alter table keel.profile_facts         enable row level security;
alter table keel.profile_suppressions  enable row level security;
alter table keel.profile_state         enable row level security;

create policy handoffs_own_select on keel.handoffs for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy handoffs_own_insert on keel.handoffs for insert to keel_user
  with check (user_id = (select keel.current_user_id()));

create policy profile_facts_own_all on keel.profile_facts for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));
create policy profile_suppressions_own_all on keel.profile_suppressions for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));
create policy profile_state_own_all on keel.profile_state for all to keel_user
  using (user_id = (select keel.current_user_id()))
  with check (user_id = (select keel.current_user_id()));

revoke all on keel.handoffs, keel.profile_facts, keel.profile_suppressions, keel.profile_state from public;
grant select, insert                                  on keel.handoffs             to keel_user;
grant select, insert, delete                          on keel.profile_facts        to keel_user;
grant update (value, source_kind, source_ids, user_edited, observed_at) on keel.profile_facts to keel_user;
grant select, insert, delete                          on keel.profile_suppressions to keel_user;
grant select, insert, delete                          on keel.profile_state        to keel_user;
grant update (refreshed_at, onboarded_at)             on keel.profile_state        to keel_user;

-- Supabase API roles hold nothing in this schema, new tables included.
do $$
declare
  r text;
begin
  foreach r in array array['anon', 'authenticated', 'service_role'] loop
    if exists (select 1 from pg_catalog.pg_roles where rolname = r) then
      execute format('revoke all on all tables in schema keel from %I', r);
      execute format('revoke all on all functions in schema keel from %I', r);
    end if;
  end loop;
end
$$;

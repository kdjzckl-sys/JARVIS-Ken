-- Cockpit store schema. Run ONCE, as the Neon project's owner role, in a NEW
-- Neon project created only for the cockpit (never the Alt. Ego database).
-- Then run roles.sql. Kenneth's step; nothing in the v1 build runs this.
--
-- Shape (ruling 2026-10-21, "Store and credentials" + "Last-known state"):
--   snapshots   only the latest row survives (a trigger deletes older ones)
--   heartbeats  7 days survive
--   latest      one row: the newest snapshot + the newest heartbeat
-- The writer can INSERT and nothing else, so retention and the seq guard run
-- as triggers owned by the owner role (SECURITY DEFINER, pinned search_path).

begin;

create schema if not exists cockpit;
set local search_path = cockpit;

create table cockpit.snapshots (
  -- upper bound keeps seq inside the JSON schema / JS safe-integer range. A writer can
  -- still wedge the store AT this bound (fails red, inside the writer's accepted blast
  -- radius; ultron 10-22 R-4). Recovery, as owner:
  --   delete from cockpit.snapshots where seq > <real seq>;
  --   delete from cockpit.heartbeats where seq > <real seq>;
  seq          bigint      primary key check (seq > 0 and seq <= 9007199254740991),
  generated_at timestamptz not null,
  body         jsonb       not null,
  written_at   timestamptz not null default now(),
  -- 64 KB ceiling, the same one the exporter enforces before it pushes.
  constraint snapshot_size check (octet_length(body::text) <= 65536),
  -- the body must carry the seq it is filed under (no replay under a new key)
  constraint snapshot_seq_matches check ((body->>'seq')::bigint = seq),
  -- more than 5 minutes in the future is invalid on write, as it is on read
  constraint snapshot_not_future check (generated_at <= now() + interval '5 minutes')
);

create table cockpit.heartbeats (
  seq          bigint      primary key check (seq > 0 and seq <= 9007199254740991),
  generated_at timestamptz not null,
  export_ok    boolean     not null,
  error_code   text        not null check (error_code in (
                 'none', 'schema_invalid', 'backstop_hit', 'guard_unavailable', 'size_exceeded',
                 'size_jump', 'source_error', 'sink_error', 'internal')),
  written_at   timestamptz not null default now(),
  constraint heartbeat_not_future check (generated_at <= now() + interval '5 minutes'),
  constraint heartbeat_ok_code check (export_ok = (error_code = 'none'))
);

-- seq only ever increases, per table. A replayed or stale write is refused
-- with a recognisable message the exporter maps to `seq_regression`.
create function cockpit.guard_seq() returns trigger
language plpgsql security definer set search_path = cockpit, pg_temp as $$
declare
  top bigint;
begin
  if tg_table_name = 'snapshots' then
    select max(seq) into top from cockpit.snapshots;
  else
    select max(seq) into top from cockpit.heartbeats;
  end if;
  if top is not null and new.seq <= top then
    raise exception 'cockpit_seq_regression: % <= %', new.seq, top;
  end if;
  return new;
end $$;

create function cockpit.retain_snapshots() returns trigger
language plpgsql security definer set search_path = cockpit, pg_temp as $$
begin
  delete from cockpit.snapshots where seq < new.seq;
  return null;
end $$;

create function cockpit.retain_heartbeats() returns trigger
language plpgsql security definer set search_path = cockpit, pg_temp as $$
begin
  delete from cockpit.heartbeats where generated_at < new.generated_at - interval '7 days';
  return null;
end $$;

create trigger snapshots_seq before insert on cockpit.snapshots
  for each row execute function cockpit.guard_seq();
create trigger heartbeats_seq before insert on cockpit.heartbeats
  for each row execute function cockpit.guard_seq();
create trigger snapshots_retain after insert on cockpit.snapshots
  for each row execute function cockpit.retain_snapshots();
create trigger heartbeats_retain after insert on cockpit.heartbeats
  for each row execute function cockpit.retain_heartbeats();

-- The only thing the reader can see. A view runs with its owner's rights, so
-- cockpit_reader needs SELECT on this view and nothing on the tables.
create view cockpit.latest with (security_barrier = true) as
select
  s.seq          as snapshot_seq,
  s.body         as snapshot,
  h.seq          as heartbeat_seq,
  h.generated_at as heartbeat_generated_at,
  h.export_ok    as heartbeat_export_ok,
  h.error_code   as heartbeat_error_code
from (select 1) as one
left join lateral (select seq, body from cockpit.snapshots order by seq desc limit 1) s on true
left join lateral (select seq, generated_at, export_ok, error_code
                   from cockpit.heartbeats order by seq desc limit 1) h on true;

-- Nothing is reachable through public.
revoke all on schema public from public;
revoke all on all tables in schema cockpit from public;
revoke all on all functions in schema cockpit from public;
revoke all on schema cockpit from public;

commit;

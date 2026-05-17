-- JARVIS Life OS — Supabase schema
-- Paste into the Supabase SQL editor and run. Single-user v1 (no user_id
-- columns). Add RLS + auth.uid() filters when you turn on auth.

-- ─────────────────────────────────────────────────────────────────────────────
-- Reference: 11 life areas
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists areas (
  slug         text primary key,
  display_name text not null,
  position     int  not null
);

insert into areas (slug, display_name, position) values
  ('alt-ego',     'Alt. Ego',             0),
  ('auctus',      'Auctus Systems & Ops', 1),
  ('school',      'School',               2),
  ('training',    'Training',             3),
  ('nutrition',   'Nutrition',            4),
  ('finances',    'Finances',             5),
  ('network',     'Network',              6),
  ('clubs',       'Clubs',                7),
  ('internships', 'Internships',          8),
  ('family',      'Family',               9),
  ('learning',    'Learning',            10)
on conflict (slug) do nothing;

-- ─────────────────────────────────────────────────────────────────────────────
-- Compass — one row per quarterly refresh. Never UPDATE. Always INSERT a new
-- row when /compass refresh runs, then query the latest by refreshed_at desc.
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists compass (
  id                   uuid primary key default gen_random_uuid(),
  quarter              text not null,
  refreshed_at         timestamptz not null default now(),
  next_refresh_due_at  timestamptz not null,
  the_bet              text not null,
  this_worked          text not null,
  walking_toward       text not null,
  walking_away         text not null,
  refuse_to_trade      text not null,
  three_things_90d     jsonb not null  -- ["...", "...", "..."]
);

create index if not exists compass_refreshed_at_idx on compass (refreshed_at desc);

-- ─────────────────────────────────────────────────────────────────────────────
-- Cadence — single live row. The whole structure lives here.
-- anchors: [{label, when}]
-- blocks:  [{id, name, when, hoursPerWeek, shape, belongs, doesNotBelong}]
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists cadence (
  id              uuid primary key default gen_random_uuid(),
  last_edited_at  timestamptz not null default now(),
  anchors         jsonb not null default '[]'::jsonb,
  blocks          jsonb not null default '[]'::jsonb,
  buffer_when     text not null default '',
  off_hours       text not null default ''
);

-- ─────────────────────────────────────────────────────────────────────────────
-- Focus contracts — one row per day. today.md replacement.
-- on_areas:  [{areaSlug, outcome}]
-- off_areas: [{areaSlug, returnsAt}]
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists focus_contracts (
  id           uuid primary key default gen_random_uuid(),
  date         date not null unique,
  on_areas     jsonb not null default '[]'::jsonb,
  off_areas    jsonb not null default '[]'::jsonb,
  archived_at  timestamptz
);

-- ─────────────────────────────────────────────────────────────────────────────
-- Inbox — capture stream
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists inbox_items (
  id              uuid primary key default gen_random_uuid(),
  text            text not null,
  created_at      timestamptz not null default now(),
  classification  text not null default 'unknown'
    check (classification in ('task','idea','person','decision','link','unknown')),
  status          text not null default 'open'
    check (status in ('open','routed','dismissed')),
  routed_to       text
);

create index if not exists inbox_items_open_idx
  on inbox_items (created_at desc) where status = 'open';

-- ─────────────────────────────────────────────────────────────────────────────
-- Areas — state, threads, parking
-- area_state: one row per area (seeded below)
-- area_threads: many per area
-- area_parked: one row per area
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists area_state (
  area_slug          text primary key references areas(slug) on delete cascade,
  current_state_md   text not null default '',
  recent_context_md  text not null default '',
  updated_at         timestamptz not null default now()
);

create table if not exists area_threads (
  id          uuid primary key default gen_random_uuid(),
  area_slug   text not null references areas(slug) on delete cascade,
  text        text not null,
  created_at  timestamptz not null default now(),
  status      text not null default 'open'
    check (status in ('open','done','dropped'))
);

create index if not exists area_threads_open_idx
  on area_threads (area_slug, created_at desc) where status = 'open';

create table if not exists area_parked (
  area_slug       text primary key references areas(slug) on delete cascade,
  last_parked_at  timestamptz not null,
  body_md         text not null default ''
);

-- seed one area_state row per area (empty)
insert into area_state (area_slug)
select slug from areas
on conflict (area_slug) do nothing;

-- ─────────────────────────────────────────────────────────────────────────────
-- Decisions — append-only. Never UPDATE existing rows. A superseding decision
-- inserts a new row and points supersedes_slug at the one it replaces.
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists decisions (
  slug                         text primary key,
  date                         date not null,
  status                       text not null
    check (status in ('decided','provisional')),
  topic                        text not null,
  the_call                     text not null default '',
  options                      text not null default '',
  costs_buys                   text not null default '',
  gut_kenneth                  text not null default '',
  gut_jarvis                   text not null default '',
  the_choice                   text not null default '',
  what_would_change_our_mind   text not null default '',
  supersedes_slug              text references decisions(slug) on delete set null
);

create index if not exists decisions_date_idx on decisions (date desc);

-- ─────────────────────────────────────────────────────────────────────────────
-- Journal
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists daily_notes (
  date           date primary key,
  body_md        text not null default '',
  top3           jsonb not null default '[]'::jsonb,
  compass_serve  text check (compass_serve in ('yes','no','partial'))
);

create table if not exists weekly_reviews (
  iso_week    text primary key,           -- format YYYY-Www
  body_md     text not null default '',
  created_at  timestamptz not null default now()
);

-- ─────────────────────────────────────────────────────────────────────────────
-- Memory — single-row growing markdown
-- ─────────────────────────────────────────────────────────────────────────────
create table if not exists memory (
  id          int primary key default 1 check (id = 1),
  body_md     text not null default '',
  updated_at  timestamptz not null default now()
);

insert into memory (id, body_md) values (1, '')
on conflict (id) do nothing;

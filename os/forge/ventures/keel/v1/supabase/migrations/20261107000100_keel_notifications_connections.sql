-- Keel v1.2: installable app, notification preferences, the Connections screen. A NEW file: applied
-- migrations are tracked by name and never edited (N-7). Written as a file only: nothing here applies
-- it to a Supabase project. Every new table has RLS on and own-row policies, like the rest of keel.

-- ---------------------------------------------------------------------------- google_connections
-- When Google last issued a refresh token (each consent: the start route always asks prompt=consent).
-- A Testing-mode OAuth client's refresh tokens die 7 days after this, so the console and a push
-- nudge a re-consent on days 5-6. Existing rows: their first consent is the best known value.
alter table keel.google_connections add column consented_at timestamptz;
update keel.google_connections set consented_at = created_at where consented_at is null;
alter table keel.google_connections alter column consented_at set default now();
alter table keel.google_connections alter column consented_at set not null;
grant update (consented_at) on keel.google_connections to keel_user;

-- ---------------------------------------------------------------------------- push_subscriptions
-- expires_at: the browser's own expirationTime for the subscription, when it gives one.
-- failure_count: consecutive refusals from the push service (not 404/410, which delete at once).
-- Both let the sender clean up subscriptions that can no longer be delivered to.
alter table keel.push_subscriptions
  add column expires_at timestamptz,
  add column failure_count integer not null default 0 check (failure_count >= 0),
  add column last_failure_at timestamptz;

-- ---------------------------------------------------------------------------- notification_prefs
-- One row per user; no row = the defaults (every type on, no quiet hours). Quiet hours are minutes
-- after local midnight in keel.users.timezone; start > end wraps past midnight; both null = off.
create table keel.notification_prefs (
  user_id         uuid primary key references keel.users(id) on delete cascade,
  morning_brief   boolean not null default true,
  decisions       boolean not null default true,
  awaiting_reply  boolean not null default true,
  weekly_receipt  boolean not null default true,
  quiet_start_min smallint check (quiet_start_min between 0 and 1439),
  quiet_end_min   smallint check (quiet_end_min between 0 and 1439),
  updated_at      timestamptz not null default now(),
  check ((quiet_start_min is null) = (quiet_end_min is null)),
  check (quiet_start_min is null or quiet_start_min <> quiet_end_min)
);

-- ---------------------------------------------------------------------------- notification_log
-- What a scheduled push already went out for, so a 15-minute cron sends each one once:
-- morning_brief and awaiting_reply once per local day, weekly_receipt once per local week,
-- reconsent once per local day. Counts only ever reach the push; nothing here holds content.
create table keel.notification_log (
  user_id     uuid not null references keel.users(id) on delete cascade,
  kind        text not null check (kind in ('morning_brief', 'awaiting_reply', 'weekly_receipt', 'reconsent')),
  period_key  text not null check (period_key ~ '^\d{4}-\d{2}-\d{2}$'),
  sent_at     timestamptz not null default now(),
  delivered   integer not null default 0 check (delivered >= 0),
  primary key (user_id, kind, period_key)
);

alter table keel.notification_prefs enable row level security;
alter table keel.notification_log   enable row level security;

create policy notification_prefs_own_all on keel.notification_prefs for all to keel_user
  using (user_id = (select keel.current_user_id())) with check (user_id = (select keel.current_user_id()));
create policy notification_log_own_all on keel.notification_log for all to keel_user
  using (user_id = (select keel.current_user_id())) with check (user_id = (select keel.current_user_id()));

grant select, insert, delete on keel.notification_prefs to keel_user;
grant update (morning_brief, decisions, awaiting_reply, weekly_receipt, quiet_start_min, quiet_end_min, updated_at)
  on keel.notification_prefs to keel_user;
grant select, insert, delete on keel.notification_log to keel_user;
grant update (delivered) on keel.notification_log to keel_user;

-- ---------------------------------------------------------------------------- worker_runs trigger
-- Disconnect takes the user's one running-pass slot before it revokes, exactly like Delete
-- everything (V11-4), so no pass in flight can write mail back after the grant is gone.
alter table keel.worker_runs drop constraint worker_runs_trigger_check;
alter table keel.worker_runs add constraint worker_runs_trigger_check
  check (trigger in ('cron', 'cli', 'dev', 'test', 'onboarding', 'delete', 'disconnect'));

-- Keel v1.2: the weekly receipt log (ANGLE-2026-11-06 change 3). A NEW file: applied migrations are
-- tracked by name and never edited (N-7). Written as a file only: nothing here applies it to a
-- Supabase project.
--
-- One row per user per local Sunday, written by the 15-minute cron from Sunday 18:00 local (the same
-- run that sends the Sunday push), whether or not the user has a device to push to. It holds the
-- receipt's counts and the week's model cost summed from keel.usage_ledger, so musk's
-- <= $10/user/mo falsifier reads off one table. Counts and dollars only: no content, no address.
-- The cost is INTERNAL: no page or push reads this table. Delete everything wipes it
-- (lib/account/delete.ts); the per-day ledger it is summed from is kept, as the privacy page says.

create table keel.weekly_receipts (
  user_id         uuid not null references keel.users(id) on delete cascade,
  week_key        text not null check (week_key ~ '^\d{4}-\d{2}-\d{2}$'),
  window_from     timestamptz not null,
  window_to       timestamptz not null,
  drafted         integer not null check (drafted >= 0),
  handed_off      integer not null check (handed_off >= 0),
  held            integer not null check (held >= 0),
  killed          integer not null check (killed >= 0),
  sent_by_keel    integer not null check (sent_by_keel >= 0),
  loops_closed    integer not null check (loops_closed >= 0),
  quiet_loops     integer not null check (quiet_loops >= 0),
  cost_from_day   date not null,
  cost_to_day     date not null,
  model_calls     integer not null check (model_calls >= 0),
  model_cost_usd  numeric(12,6) not null check (model_cost_usd >= 0),
  created_at      timestamptz not null default now(),
  primary key (user_id, week_key),
  check (window_from < window_to),
  check (cost_from_day <= cost_to_day)
);

alter table keel.weekly_receipts enable row level security;

-- Written once (insert ... on conflict do nothing) and never changed: no update grant, no update policy.
create policy weekly_receipts_own_select on keel.weekly_receipts for select to keel_user
  using (user_id = (select keel.current_user_id()));
create policy weekly_receipts_own_insert on keel.weekly_receipts for insert to keel_user
  with check (user_id = (select keel.current_user_id()));
create policy weekly_receipts_own_delete on keel.weekly_receipts for delete to keel_user
  using (user_id = (select keel.current_user_id()));

grant select, insert, delete on keel.weekly_receipts to keel_user;

-- Keel v1.1 gate fixes (ultron, os/forge/audits/2026-11-02-keel-v11.md). A NEW file: applied
-- migrations are tracked by name and never edited (N-7).

-- ---------------------------------------------------------------------------- V11-3 retention
-- A purged body stays purged, and so does its fingerprint: nothing may write text back or swap the
-- sha256 once purged_at is set. The check makes "purged" and "has a body" mutually exclusive.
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
  if old.purged_at is not null and new.body_sha256 is distinct from old.body_sha256 then
    raise exception 'inbox item % fingerprint is fixed once purged', old.id using errcode = 'check_violation';
  end if;
  return new;
end
$$;

alter table keel.inbox_items add constraint inbox_items_purged_has_no_body
  check (purged_at is null or body_text is null);

-- ---------------------------------------------------------------------------- V11-4 delete vs a pass
-- Delete everything takes the user's one running-pass slot (worker_runs_one_running_per_user)
-- before it revokes or wipes, so no pass can write after the wipe.
alter table keel.worker_runs drop constraint worker_runs_trigger_check;
alter table keel.worker_runs add constraint worker_runs_trigger_check
  check (trigger in ('cron', 'cli', 'dev', 'test', 'onboarding', 'delete'));

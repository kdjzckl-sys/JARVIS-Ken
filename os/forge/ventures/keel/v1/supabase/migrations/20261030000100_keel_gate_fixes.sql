-- Keel v1, fixes from ultron's phase-1 gate (os/forge/audits/2026-10-30-keel-v1-phase1.md).
-- A new file rather than an edit to the core migration: migrate() records applied files by name,
-- so an edited core file would be silently skipped by any database that already has it.
-- Written as a file only: nothing in this repo applies it to a Supabase project.

-- ---------------------------------------------------------------------------- P3-5 provenance
-- An execution row now also proves WHERE its effect came from: the decision's inbox item must
-- come from the source the executor is allowed to act on. Phase 1 wires only the fake executor,
-- and it may run fixture-born effects only. A real executor ('gmail' for send_email, 'gcal' for
-- move_event) adds its own pair here, in the same migration that widens executions.executor.
-- Same rule in the app: lib/send/executor.ts sourceAllowed().

create or replace function keel.executions_insert_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
declare
  a record;
  src text;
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

  select i.source
    into src
    from keel.decisions d
    join keel.inbox_items i on i.id = d.inbox_item_id and i.user_id = d.user_id
   where d.id = new.decision_id and d.user_id = new.user_id;
  if src is null then
    raise exception 'execution for decision % has no inbox item to prove its source', new.decision_id
      using errcode = 'check_violation';
  end if;
  if not (new.executor = 'fake' and src = 'fixture') then
    raise exception 'executor % may not run an effect that came from source %', new.executor, src
      using errcode = 'check_violation';
  end if;
  return new;
end
$$;

-- ---------------------------------------------------------------------------- P3-4 one pass per user
-- At most one running worker pass per user, whatever triggered it (a duplicate cron delivery, a
-- dev run-pass during cron, two CLI runs). Each pass spends toward the user's cap from its own
-- in-memory guard, so two at once could overshoot it. A second pass finds the slot taken and
-- skips. A pass that died while running is reaped by the next one after 10 minutes
-- (lib/worker/pass.ts), so a crash can delay a user by at most that long.

create unique index worker_runs_one_running_per_user on keel.worker_runs(user_id)
  where status = 'running';

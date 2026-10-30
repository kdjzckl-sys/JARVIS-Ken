-- Keel v1, fixes from ultron's phase-1 gate (os/forge/audits/2026-10-30-keel-v1-phase1.md).
-- A new file rather than an edit to the core migration: migrate() records applied files by name,
-- so an edited core file would be silently skipped by any database that already has it.
-- Written as a file only: nothing in this repo applies it to a Supabase project.

-- ---------------------------------------------------------------------------- P3-5 provenance
-- An execution row must also prove WHERE its effect came from: the decision's inbox item has to
-- come from the source the executor may act on. Phase 1 wires only the fake executor, and it may
-- run fixture-born effects only. A real executor ('gmail' for send_email, 'gcal' for move_event)
-- adds its own pair here, in the same migration that widens executions.executor. Anything not
-- listed is refused (fail closed). Same rule in the app: lib/send/executor.ts sourceAllowed().
--
-- AFTER INSERT on purpose: BEFORE triggers run ahead of CHECK constraints, and the executor CHECK
-- (executor in ('fake')) must stay the first thing a non-fake executor hits. Raising here still
-- aborts the insert, so no row survives.

create or replace function keel.executions_provenance_guard() returns trigger
  language plpgsql
  set search_path = pg_catalog, keel
as $$
declare
  src text;
begin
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
  return null;
end
$$;
create trigger executions_provenance_guard after insert on keel.executions
  for each row execute function keel.executions_provenance_guard();

-- ---------------------------------------------------------------------------- P3-4 one pass per user
-- At most one running worker pass per user, whatever triggered it (a duplicate cron delivery, a
-- dev run-pass during cron, two CLI runs). Each pass spends toward the user's cap from its own
-- in-memory guard, so two at once could overshoot it. A second pass finds the slot taken and
-- skips. A pass that died while running is reaped by the next one after 10 minutes
-- (lib/worker/pass.ts), so a crash can delay a user by at most that long.

create unique index worker_runs_one_running_per_user on keel.worker_runs(user_id)
  where status = 'running';

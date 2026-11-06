-- Keel v1.1, ultron V11-9: a purged body keeps nothing of itself. A NEW file: applied migrations are
-- tracked by name and never edited (N-7). Written as a file only: nothing here applies it to a
-- Supabase project.
--
-- inbox_items.body_sha256 was an unkeyed SHA-256 of a low-entropy input: anyone holding the DB could
-- confirm a guessed short message against it. No application code reads it, so it goes, instead of
-- being re-keyed. The profile's suppression fingerprints are keyed in application code
-- (HMAC-SHA256 under a key HKDF'd from KEEL_COOKIE_SECRET, lib/crypto/tokens.ts), so they need no DDL.

-- The retention guard first, without the clause that names the column, then the column itself.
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

-- Dropping the column also drops keel_user's column grant on it.
alter table keel.inbox_items drop column body_sha256;

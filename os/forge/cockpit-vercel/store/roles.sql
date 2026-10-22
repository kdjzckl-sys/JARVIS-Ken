-- Cockpit roles and grants. Run ONCE as the project owner (neondb_owner), after
-- schema.sql. Kenneth's step.
--
-- The roles are created HERE, in SQL, never in the Neon console, API or CLI.
-- Neon puts console/API/CLI-created roles in neon_superuser, and a REVOKE from
-- neondb_owner is not guaranteed to take that back (ultron 10-22 P1-2).
-- SQL-created roles are never members of it.
--
-- Passwords: generate each one locally first,
--     python -c "import secrets; print(secrets.token_urlsafe(32))"
-- paste it over <generated-writer> / <generated-reader> in the Neon SQL editor
-- only, run, then clear the editor. Never put a password in this file, the
-- repo, chat, setx or a .env in the repo.
--
--   cockpit_writer  the box. INSERT on snapshots + heartbeats. Nothing else:
--                   no SELECT (it cannot read state back), no UPDATE, no DELETE.
--                   Blast radius = "can write a fake snapshot".
--   cockpit_reader  Vercel. SELECT on cockpit.latest. Nothing else: no table
--                   access, no writes. A compromised function cannot write.
--
-- The writer's INSERT still fires the SECURITY DEFINER triggers in schema.sql,
-- which is how retention and the seq guard run without the writer holding
-- DELETE or SELECT itself. `neondb` is Neon's default database name; change
-- both lines below if the project uses another.

begin;

create role cockpit_writer login password '<generated-writer>'
  nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 3;
create role cockpit_reader login password '<generated-reader>'
  nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 10;

revoke create on schema public from cockpit_writer, cockpit_reader;
revoke all on database neondb from cockpit_writer, cockpit_reader;
grant connect on database neondb to cockpit_writer, cockpit_reader;

revoke all on all tables in schema cockpit from cockpit_writer, cockpit_reader;
grant usage on schema cockpit to cockpit_writer, cockpit_reader;

grant insert on cockpit.snapshots  to cockpit_writer;
grant insert on cockpit.heartbeats to cockpit_writer;

grant select on cockpit.latest to cockpit_reader;

alter role cockpit_writer set statement_timeout = '10s';
alter role cockpit_reader set statement_timeout = '5s';
alter role cockpit_writer set search_path = cockpit;
alter role cockpit_reader set search_path = cockpit;
alter role cockpit_reader set default_transaction_read_only = on;

commit;

-- ---------------------------------------------------------------- VERIFY
-- 1) Membership in ANY role. MUST return ZERO rows. If it returns a row, stop:
--    drop both roles (drop role cockpit_writer; drop role cockpit_reader;) and
--    recreate them with this file. Do not deploy, do not set any URL.
--
--   select r.rolname, m.member::regrole
--     from pg_auth_members m join pg_roles r on r.oid = m.roleid
--    where m.member in ('cockpit_writer'::regrole, 'cockpit_reader'::regrole);
--
-- 2) Grants (as the owner). Each line must return what its comment says:
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'SELECT');   -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'DELETE');   -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.heartbeats', 'DELETE');  -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'INSERT');   -- true
--   select has_table_privilege('cockpit_reader', 'cockpit.snapshots', 'SELECT');   -- false
--   select has_table_privilege('cockpit_reader', 'cockpit.latest', 'SELECT');      -- true
--   select has_table_privilege('cockpit_reader', 'cockpit.latest', 'INSERT');      -- false
--
-- 3) Live negative tests, connected AS EACH ROLE (psql with that role's string).
--    Every statement must end in "permission denied" (or "read-only transaction"
--    for the reader's first attempt). Any success = stop, same as step 1.
--   as cockpit_reader:
--     set default_transaction_read_only = off;
--     insert into cockpit.heartbeats values (1, now(), true, 'none', now());
--     set role neon_superuser;
--   as cockpit_writer:
--     select * from cockpit.snapshots;
--     delete from cockpit.heartbeats;
--     set role neon_superuser;

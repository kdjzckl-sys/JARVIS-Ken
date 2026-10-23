-- Cockpit roles and grants. Run ONCE as the project owner (neondb_owner), after
-- schema.sql. Kenneth's step.
--
-- The roles are created HERE, in SQL, never in the Neon console, API or CLI.
-- Neon puts console/API/CLI-created roles in neon_superuser, and a REVOKE from
-- neondb_owner is not guaranteed to take that back (ultron 10-22 P1-2).
-- SQL-created roles are never members of it.
--
-- If cockpit_writer or cockpit_reader already exists (e.g. from the old console
-- step), delete it in the Neon console first; otherwise `create role` aborts the
-- whole transaction (loud and correct).
--
-- Passwords are NOT in this file and NOT typed into the SQL editor (it keeps a
-- query history; ultron 10-22 R-6). After this file commits, set each from psql
-- on the box, connected as neondb_owner, which sends only a SCRAM verifier:
--     \password cockpit_writer
--     \password cockpit_reader
-- Generate each password locally:
--     python -c "import secrets; print(secrets.token_urlsafe(32))"
-- No psql? Fallback: in the SQL editor run
--     alter role cockpit_writer password '<generated>';   (and the same for the reader)
-- then delete those entries from the editor's history. Never put a password in
-- this file, the repo, chat, setx or a .env in the repo.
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

create role cockpit_writer login
  nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 3;
create role cockpit_reader login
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
-- 1) Membership in ANY role. MUST return ZERO rows. If it returns a row (or any
--    check below fails), stop. Do not deploy, do not set any URL. Recover, as
--    neondb_owner connected to neondb (type the two names exactly):
--      drop owned by cockpit_writer, cockpit_reader;  -- revokes their grants; they own no objects
--      drop role cockpit_writer;
--      drop role cockpit_reader;
--    then run this file again. If verify fails a SECOND time, stop and route it
--    to ANVIL. Do not deploy.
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
--    SETUP lines are expected to succeed. Every TEST line must fail with the
--    error shown. A TEST that succeeds = stop and recover, same as step 1.
--   as cockpit_reader:
--     set default_transaction_read_only = off;   -- SETUP, expected output: SET
--     insert into cockpit.heartbeats values (1, now(), true, 'none', now());  -- TEST: permission denied for table heartbeats
--     set role neon_superuser;                   -- TEST: permission denied to set role
--   as cockpit_writer:
--     select * from cockpit.snapshots;           -- TEST: permission denied for table snapshots
--     delete from cockpit.heartbeats;            -- TEST: permission denied for table heartbeats
--     set role neon_superuser;                   -- TEST: permission denied to set role

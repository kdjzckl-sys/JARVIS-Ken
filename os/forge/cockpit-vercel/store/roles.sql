-- Cockpit role grants. Run ONCE as the project owner (neondb_owner), after
-- schema.sql. Kenneth's step.
--
-- Create the two roles FIRST in the Neon console (Branch -> Roles -> New role),
-- named exactly cockpit_writer and cockpit_reader. The console generates each
-- password and shows it once; that keeps a password out of this file, the repo
-- and chat. Never put either connection string in setx or a .env in the repo.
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

alter role cockpit_writer nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 3;
alter role cockpit_reader nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 10;

-- Neon adds console-created roles to neon_superuser. Take that back out, or the
-- grants below are decoration.
revoke neon_superuser from cockpit_writer;
revoke neon_superuser from cockpit_reader;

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

-- Verify (as the owner). Each line must return what its comment says:
--   select pg_has_role('cockpit_writer', 'neon_superuser', 'member');              -- false
--   select pg_has_role('cockpit_reader', 'neon_superuser', 'member');              -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'SELECT');   -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'DELETE');   -- false
--   select has_table_privilege('cockpit_writer', 'cockpit.snapshots', 'INSERT');   -- true
--   select has_table_privilege('cockpit_reader', 'cockpit.snapshots', 'SELECT');   -- false
--   select has_table_privilege('cockpit_reader', 'cockpit.latest', 'SELECT');      -- true
--   select has_table_privilege('cockpit_reader', 'cockpit.latest', 'INSERT');      -- false

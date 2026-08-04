-- WOW Brand cockpit — restore the team invite gate. Written 2026-08-04.
-- Target: Neon project "WOW Brand Cockpit" (flat-pine-43135167), branch br-bold-surf-af762fdz, db neondb.
--
-- WHY THIS IS NEEDED
-- The 5 team accounts were created on 2026-07-13 against the OLD Supabase project
-- (chjcmezyezlwuoteaicx). The 2026-07-19 cutover to Neon + Neon Auth did not carry
-- them: neon_auth."user" holds 0 rows and allowed_emails holds only 3 addresses,
-- none of them a WOW Brand teammate. Nobody on the team can currently use the cockpit.
--
-- WHY THERE IS NO "CREATE THE USER" STEP HERE
-- Neon Auth is a MANAGED Better Auth server; it creates the neon_auth."user" row
-- itself on each person's first Google sign-in, along with the matching account row
-- it owns. Hand-inserting into that table (which is what the old Supabase flow
-- required, because signInWithOtp had shouldCreateUser:false) would be forging rows
-- in a schema this app does not own. allowed_emails IS the gate: src/lib/auth.ts
-- requireUser() checks the live session, rejects emailVerified === false, then calls
-- isAllowed(email) against this table. An address that is not here signs in fine and
-- then gets a 403.
--
-- ⚠️ VERIFY BEFORE RUNNING: these five addresses come from the 2026-07-13
-- provisioning log, not from the teammates. The allowlist is keyed on the exact
-- Google address. If someone's real Google account differs by even a dot, they will
-- authenticate and then be denied, which looks identical to "the app is broken."
-- Confirm all five with the team first.

insert into allowed_emails (email, note) values
  ('kenneth.l.wowbrand@gmail.com', 'WOW Brand team - Kenneth (owner/admin). Re-added 2026-08-04 after the Supabase->Neon cutover dropped the team.'),
  ('jessica.wowbrand@gmail.com',   'WOW Brand team - Jessica. Re-added 2026-08-04.'),
  ('july.wowbrand@gmail.com',      'WOW Brand team - July. Re-added 2026-08-04.'),
  ('kam.wowbrand@gmail.com',       'WOW Brand team - Kam. Re-added 2026-08-04.'),
  ('caren.k.wow@gmail.com',        'WOW Brand team - Caren. Re-added 2026-08-04.')
on conflict (email) do nothing;

select email, note from allowed_emails order by email;


-- ─────────────────────────────────────────────────────────────────────────────
-- SEPARATE DECISION, NOT RUN ABOVE: three non-team addresses currently hold
-- access to 355 NY business owners' names, direct phones and emails.
--
--   astanwa@gmail.com          -- a friend's account; you are migrating OFF it.
--                                 Removed from the allowlist on 2026-07-13, then
--                                 came back with the Neon seed.
--   kdjzck.l@gmail.com         -- the Neon org owner account.
--   kenneth.lionel73@gmail.com -- your personal address.
--
-- Uncomment what you actually want revoked. Access removal is your call, not mine.
--
-- delete from allowed_emails where email = 'astanwa@gmail.com';

#!/usr/bin/env node
/**
 * WOW Brand cockpit — manage the invite gate (`allowed_emails` in Neon).
 *
 *   node bin/wow-allowlist.js                 # show the current allowlist
 *   node bin/wow-allowlist.js --sync-team     # add the 5 WOW Brand teammates
 *   node bin/wow-allowlist.js --revoke <email>
 *
 * WHY THIS TABLE IS THE WHOLE GATE. Neon Auth is a MANAGED Better Auth server: it
 * creates the neon_auth."user" row itself on a person's first Google sign-in, along
 * with the account row it owns. There is no "pre-create the user" step to perform
 * (the old Supabase flow needed one only because signInWithOtp ran with
 * shouldCreateUser:false). What actually decides access is src/lib/auth.ts
 * requireUser(): validate a live session -> reject emailVerified === false ->
 * isAllowed(email) against this table. An address that is not here signs in
 * successfully and THEN gets a 403, which is indistinguishable from a broken app.
 *
 * The 5 team accounts provisioned 2026-07-13 lived on the old Supabase project and
 * did not survive the 07-19 Neon cutover -- the allowlist came back holding three
 * addresses, none of them a teammate, so nobody on the team could use the cockpit.
 *
 * ⚠️ The addresses below come from the 2026-07-13 provisioning log, NOT from the
 * teammates. The gate keys on the exact Google address; one character off and that
 * person is locked out. Confirm each one before trusting this.
 *
 * Requires DATABASE_URL in areas/internships/wow-brand/.env.local (gitignored).
 */
const fs = require('fs');
const path = require('path');

const AREA = path.resolve(__dirname, '..', 'areas', 'internships', 'wow-brand');

// Source of truth for who is on the team. Edit here, re-run --sync-team.
const TEAM = [
  ['kenneth.l.wowbrand@gmail.com', 'WOW Brand team - Kenneth (owner/admin). Re-added 2026-08-04 after the Supabase->Neon cutover dropped the team.'],
  ['jessica.wowbrand@gmail.com',   'WOW Brand team - Jessica. Re-added 2026-08-04.'],
  ['july.wowbrand@gmail.com',      'WOW Brand team - July. Re-added 2026-08-04.'],
  ['kam.wowbrand@gmail.com',       'WOW Brand team - Kam. Re-added 2026-08-04.'],
  ['caren.k.wow@gmail.com',        'WOW Brand team - Caren. Re-added 2026-08-04.'],
];

function loadEnv(){
  const f = path.join(AREA, '.env.local'); const out = {};
  if (fs.existsSync(f)) for (const ln of fs.readFileSync(f,'utf8').split(/\r?\n/)){
    if (ln.trim().startsWith('#')) continue;
    const m = ln.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/); if (m) out[m[1]] = m[2].trim();
  }
  return out;
}

async function main(){
  const env = loadEnv();
  const CS = env.DATABASE_URL || '';
  if(!CS){ console.error('wow-allowlist: need DATABASE_URL in areas/internships/wow-brand/.env.local'); process.exit(2); }
  const host = new URL(CS).hostname;

  const sql = async (query, params=[]) => {
    const r = await fetch(`https://${host}/sql`, { method:'POST',
      headers:{ 'content-type':'application/json', 'neon-connection-string':CS },
      body: JSON.stringify({ query, params }) });
    const body = await r.text();
    if(!r.ok) throw new Error(`neon ${r.status}: ${body.slice(0,300)}`);
    return JSON.parse(body);
  };

  const argv = process.argv.slice(2);
  const ri = argv.indexOf('--revoke');

  if (argv.includes('--sync-team')) {
    let added = 0;
    for (const [email, note] of TEAM) {
      const r = await sql(
        'insert into allowed_emails (email, note) values ($1, $2) ' +
        'on conflict (email) do nothing returning email', [email.toLowerCase(), note]);
      if (r.rows.length) { added++; console.log(`  + ${email}`); }
      else console.log(`  = ${email} (already present)`);
    }
    console.log(`sync-team: ${added} added, ${TEAM.length - added} already there`);
  }

  if (ri !== -1) {
    const email = (argv[ri+1] || '').toLowerCase();
    if (!email || email.startsWith('--')) { console.error('wow-allowlist: --revoke needs an email'); process.exit(2); }
    const r = await sql('delete from allowed_emails where email = $1 returning email', [email]);
    console.log(r.rows.length ? `  - ${email} (revoked)` : `  ? ${email} was not on the allowlist`);
  }

  const all = await sql("select email, coalesce(note,'-') as note from allowed_emails order by email");
  console.log(`\nallowed_emails (${all.rows.length}):`);
  for (const r of all.rows) console.log(`  ${r.email.padEnd(32)} ${r.note.slice(0,64)}`);

  // Users appear here only after each person's first Google sign-in.
  const u = await sql('select count(*)::int as n from neon_auth."user"');
  console.log(`\nneon_auth.user rows: ${u.rows[0].n} ` +
              `(created by the managed auth server on first sign-in, not by this script)`);
}
main().catch(e=>{ console.error('wow-allowlist:', e.message); process.exit(1); });

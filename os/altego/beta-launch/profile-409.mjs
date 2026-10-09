// Server backstop for ultron P2-R4: PUT /api/profile with an ownerId that is not the bearer's
// account must 409; matching or absent ownerId writes. Throwaway @smoke.invalid user, deleted after.
//   DATABASE_URL=<smoke branch> AUTH_SESSION_SECRET=<same as server> node profile-409.mjs <base> [--require-owner]
// Refuses to run unless DATABASE_URL is the smoke branch (ep-ancient-cherry).
import { createRequire } from 'node:module';
import crypto from 'node:crypto';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const { Client } = require('pg');
const base = (process.argv[2] || 'http://localhost:3079').replace(/\/+$/, '');
if (!/ep-ancient-cherry/.test(process.env.DATABASE_URL || '')) { console.error('refusing: not the smoke branch'); process.exit(2); }
const db = new Client({ connectionString: process.env.DATABASE_URL }); await db.connect();
const email = 'p409-' + crypto.randomBytes(5).toString('hex') + '@smoke.invalid';
const out = {};
try {
  const jti = crypto.randomBytes(18).toString('base64url'), exp = Date.now() + 20 * 60000;
  await db.query('insert into auth_magic_links (jti, email, expires_at) values ($1,$2,to_timestamp($3/1000.0))', [jti, email, exp]);
  const body = Buffer.from(JSON.stringify({ t: 'ml', email, jti, exp })).toString('base64url');
  const tok = 'v1.' + body + '.' + crypto.createHmac('sha256', process.env.AUTH_SESSION_SECRET).update(body).digest('base64url');
  const v = await (await fetch(base + '/api/auth/magic/verify', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ token: tok }) })).json();
  const bearer = v.access_token;
  const me = await (await fetch(base + '/api/profile', { headers: { authorization: 'Bearer ' + bearer } })).json();
  const uid = me.profile.userId;
  const put = async (extra) => (await fetch(base + '/api/profile', { method: 'PUT', headers: { authorization: 'Bearer ' + bearer, 'content-type': 'application/json' },
    body: JSON.stringify({ pathwayPhase: 2, data: { state: { probe: 1 } }, ...extra }) })).status;
  out.mismatch = await put({ ownerId: 'someone-else' });
  out.match = await put({ ownerId: uid });
  out.absent = await put({});
  out.objectOwner = await put({ ownerId: { toString: 'x' } });
  out.numberOwner = await put({ ownerId: 12345 });
  const row = (await db.query('select pathway_phase from profiles where user_id = $1', [uid])).rows[0];
  out.rowPhase = row && row.pathway_phase;
  const REQ = process.argv.includes('--require-owner');   // server started with PROFILE_REQUIRE_OWNER=1
  out.pass = out.mismatch === 409 && out.match === 200 && out.absent === (REQ ? 428 : 200) &&
             out.objectOwner === 400 && out.numberOwner === 400;
} finally {
  await db.query('delete from users where lower(email) = lower($1)', [email]);
  await db.query('delete from auth_magic_links where lower(email) = lower($1)', [email]);
  out.leftover = (await db.query('select count(*)::int as n from users where lower(email) = lower($1)', [email])).rows[0].n;
  await db.end();
}
console.log(JSON.stringify(out));
process.exit(out.pass && out.leftover === 0 ? 0 : 1);

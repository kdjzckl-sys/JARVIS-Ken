#!/usr/bin/env node
// Per-episode reel attribution readout. Read-only, Class C, no model.
//   ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-readout.mjs [--days 30] [--base URL] [--views views.json] [--json [path]]
// Reads GET /api/events/via (first-touch ?via= tag per anon_id, people not events).
// views.json (optional, hand-typed from Instagram insights): { "kenneth-ep1": 4210, ... }
// Prints intake starts per 1,000 views per episode when views are given.
// --json [path] ALSO writes a snapshot (default os/altego/attribution/via-snapshot.json) for forge's [GT] adapter
// (bin/loops/mkt/gt-adapt.py; contract os/forge/routed/2026-10-08-via-readout-json-contract.md):
//   {"read_at":"YYYY-MM-DD" (ET), "days":N, "attribution":"first-touch", "rows":[{via, landed, cta, intake_start,
//    intake_complete, intake_complete_signed_in}], "truncated":bool}
// Counts per tag only, via passed through clean(). Atomic (tmp + rename). Written only after a successful read,
// so a failed fetch never replaces a good snapshot. The stdout table is identical with or without --json.
import fs from 'node:fs';
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const here = f => new URL(f, import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const BASE = opt('--base', 'https://www.alt-ego.org').replace(/\/+$/, '');
const DAYS = opt('--days', '30');
const VIEWS_FILE = opt('--views', here('./views.json'));
const JSON_I = args.indexOf('--json');
const JSON_OUT = JSON_I < 0 ? null
  : (args[JSON_I + 1] && !args[JSON_I + 1].startsWith('--') ? args[JSON_I + 1] : here('./via-snapshot.json'));
const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) { console.error('Set ALTEGO_ADMIN_TOKEN (the Render ADMIN_TOKEN).'); process.exit(1); }

let views = {};
try { views = JSON.parse(fs.readFileSync(VIEWS_FILE, 'utf8')); } catch (_e) { /* no views yet */ }

const r = await fetch(`${BASE}/api/events/via?days=${DAYS}`, { headers: { 'x-admin-token': TOKEN } });
if (!r.ok) { console.error('via', r.status, r.status === 404 ? '(endpoint not deployed yet)' : ''); process.exit(2); }
const j = await r.json();
const per1k = (n, v) => (v ? ((1000 * n) / v).toFixed(2) : '   -');
// Stored values are untrusted (rows written before the allowlist, or forged): never print raw.
const clean = x => String(x).replace(/[^a-z0-9-]/g, '?').slice(0, 24);
const pct = (a, b) => (b ? ((100 * a) / b).toFixed(0) + '%' : '  -');

console.log(`window ${j.days}d, attribution ${j.attribution}, people (distinct anon_id)\n`);
console.log('via              views  landed  cta  start  done  signed  start/1k  start/landed');
for (const row of j.rows) {
  const via = clean(row.via);
  const v = Number(views[via]) || 0;
  console.log(
    via.padEnd(16), String(v || '-').padStart(6), String(row.landed).padStart(7),
    String(row.cta).padStart(4), String(row.intake_start).padStart(6), String(row.intake_complete).padStart(5), String(Number(row.intake_complete_signed_in) || 0).padStart(7),
    per1k(row.intake_start, v).padStart(9), pct(row.intake_start, row.landed).padStart(13)
  );
}
if (!j.rows.length) console.log('(no ?via= landings in window)');
if (j.truncated) console.log('(truncated at 200 tags; the rest are not shown)');
console.log('\nNote: /api/events is public. One forged anonId can push a person through every stage, so ratios');
console.log('can be faked, not just counts. "signed" = completes by a signed-in user, the only column a forger');
console.log('cannot fake cheaply. Small numbers are directional.');

if (JSON_OUT) {
  const n = x => Number(x) || 0;
  // read_at is the ET calendar day (the box's day clock), the same day /posted stamps on a post.
  const readAt = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  const snap = {
    read_at: readAt,
    days: n(j.days) || n(DAYS),
    attribution: String(j.attribution || 'first-touch').replace(/_/g, '-'),
    rows: j.rows.map(row => ({
      via: clean(row.via), landed: n(row.landed), cta: n(row.cta), intake_start: n(row.intake_start),
      intake_complete: n(row.intake_complete), intake_complete_signed_in: n(row.intake_complete_signed_in),
    })),
    truncated: Boolean(j.truncated),
  };
  const tmp = `${JSON_OUT}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, JSON.stringify(snap, null, 1) + '\n');
  fs.renameSync(tmp, JSON_OUT);
  console.error(`snapshot: ${JSON_OUT} (read_at ${readAt}, ${snap.rows.length} tag(s))`);
}

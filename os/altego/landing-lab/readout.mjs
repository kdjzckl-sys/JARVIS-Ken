#!/usr/bin/env node
// Landing -> app funnel readout from LIVE beta data. Read-only, Class C, no model.
//   ALTEGO_ADMIN_TOKEN=... node os/altego/landing-lab/readout.mjs [--days 7] [--base URL]
// Uses GET /api/events/funnel (distinct anon_id per event name). Prints the landing
// steps first, then every other step, so a drop between "saw the page" and
// "clicked Begin" and "started the intake" is visible in one table.
// Append the printed row to os/altego/landing-lab/LEDGER.md under "Live funnel".
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = opt('--base', 'https://altego-backend.onrender.com').replace(/\/+$/, '');
const DAYS = opt('--days', '7');
const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) { console.error('Set ALTEGO_ADMIN_TOKEN (the Render ADMIN_TOKEN).'); process.exit(1); }

const r = await fetch(`${BASE}/api/events/funnel?days=${DAYS}`, { headers: { 'x-admin-token': TOKEN } });
if (!r.ok) { console.error('funnel', r.status); process.exit(2); }
const j = await r.json();
const by = {};
for (const row of j.funnel) {
  const k = row.step ? `${row.name}:${row.step}` : row.name;
  by[k] = (by[k] || 0) + row.people;
}
const views = by.landing_view || 0, clicks = by.landing_cta_click || 0;
const pct = (a, b) => (b ? ((100 * a) / b).toFixed(1) + '%' : 'n/a');
console.log(`window: ${DAYS}d   landing_view ${views}   landing_cta_click ${clicks} (${pct(clicks, views)} of viewers)   waitlist_submit ${by.waitlist_submit || 0}`);
console.log('\nall steps (distinct people):');
for (const [k, v] of Object.entries(by).sort((a, b) => b[1] - a[1])) console.log(`  ${String(v).padStart(5)}  ${k}`);
if (j.feedback && j.feedback.length) console.log(`\nfeedback notes in window: ${j.feedback.length}`);
console.log(`\nLEDGER row: | ${new Date().toISOString().slice(0, 10)} | ${DAYS}d | ${views} | ${clicks} | ${pct(clicks, views)} | |`);

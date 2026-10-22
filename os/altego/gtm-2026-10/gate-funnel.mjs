// Class C read of the live funnel around the sign-in gate. Prints counts only, never the token.
// Usage: node os/altego/gtm-2026-10/gate-funnel.mjs [days...]   (reads ADMIN_TOKEN from Alt.-Ego-/server/.env)
import { readFileSync } from 'node:fs';
const env = readFileSync('C:/Users/lionelke/Downloads/Alt.-Ego-/server/.env', 'utf8');
const TOKEN = ((env.match(/^ADMIN_TOKEN=(.*)$/m) || [])[1] || '').trim().replace(/^["']|["']$/g, '');
if (!TOKEN) { console.error('ADMIN_TOKEN missing in server/.env'); process.exit(1); }
const BASE = 'https://www.alt-ego.org';
const KEYS = ['landing_view', 'landing_cta_click', 'app_view', 'gate_view', 'signin_start', 'signin_complete', 'intake_start', 'prompt_view:p1', 'prompt_submit:p1', 'intake_complete', 'share_card_shared'];
const days = process.argv.slice(2).map(Number).filter(Boolean);
for (const d of (days.length ? days : [7, 30])) {
  const r = await fetch(`${BASE}/api/events/funnel?days=${d}`, { headers: { 'x-admin-token': TOKEN } });
  if (!r.ok) { console.log(`${d}d -> HTTP ${r.status}`); continue; }
  const j = await r.json();
  const by = {};
  for (const row of j.funnel) { const k = row.step ? `${row.name}:${row.step}` : row.name; by[k] = (by[k] || 0) + row.people; }
  console.log(`\n${d} days (distinct browsers)`);
  for (const k of KEYS) console.log(`  ${k.padEnd(20)} ${by[k] ?? '-'}`);
  const other = Object.keys(by).filter(k => !KEYS.includes(k) && !/^(prompt|dilemma|shadow|ph|sh)/.test(k.split(':')[1] || '') ).filter(k => !k.includes(':'));
  console.log(`  other names: ${other.join(', ')}`);
}

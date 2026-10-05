#!/usr/bin/env node
// Fit-check readout from LIVE beta data. Read-only, Class C, no model.
//   ALTEGO_ADMIN_TOKEN=... node os/altego/beta-launch/fitcheck-readout.mjs [--days 30] [--base URL] [--include-debug]
// Uses GET /api/events/fitcheck (admin-guarded; added on feat/fit-check). Prints:
//   1. response rate (viewed -> submitted / skipped)
//   2. fit rate per slot (primary / secondary / shadow): fits / sort of / not me
//   3. primary fit by shown primary archetype
//   4. primary fit by score-margin quartile (does a bigger margin mean a better fit?)
//   5. the "call yourself instead" notes
// These labels are the engine's only ground truth. Recalibrate at ~100 submits.
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = opt('--base', 'https://www.alt-ego.org').replace(/\/+$/, '');
const DAYS = opt('--days', '30');
const INCLUDE_DEBUG = args.includes('--include-debug');
const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) { console.error('Set ALTEGO_ADMIN_TOKEN (the Render ADMIN_TOKEN).'); process.exit(1); }

const r = await fetch(`${BASE}/api/events/fitcheck?days=${DAYS}`, { headers: { 'x-admin-token': TOKEN } });
if (!r.ok) { console.error('fitcheck', r.status, r.status === 404 ? '(route not deployed yet: feat/fit-check)' : ''); process.exit(2); }
const j = await r.json();

// Server returns one label per person, debug excluded, with signed_in. Anonymous labels can be forged
// (public events endpoint), so tuning uses signed-in rows only unless --include-anon.
const INCLUDE_ANON = args.includes('--include-anon');
// Gate P3-8: a server older than b75bb26 has no signed_in field; treating "absent" as signed-in would count
// forged labels as real. Refuse to run instead of guessing.
if ((j.labels || []).some(x => typeof x.signed_in !== 'boolean')) {
  console.error('labels carry no signed_in flag: the live server predates b75bb26. Deploy it, then rerun.'); process.exit(3);
}
const withFlag = (j.labels || []).map(x => ({ p: (typeof x.props === 'string' ? JSON.parse(x.props) : x.props) || {}, signed: x.signed_in === true }));
const anonCount = withFlag.filter(x => !x.signed).length;
const all = withFlag.filter(x => INCLUDE_ANON || x.signed).map(x => x.p);
const rows = all.filter(p => INCLUDE_DEBUG || !p.debug);
console.log(`signed-in labels ${withFlag.length - anonCount}, anonymous ${anonCount}${INCLUDE_ANON ? ' (included)' : ' (excluded; --include-anon to add)'}`);
const people = Object.fromEntries((j.views || []).map(v => [v.name, v.people]));
const pct = (a, b) => (b ? ((100 * a) / b).toFixed(1) + '%' : 'n/a');
const VALS = ['fits', 'sort_of', 'not_me'];
const tally = (list, key) => {
  const c = { fits: 0, sort_of: 0, not_me: 0 };
  list.forEach(p => { if (c[p[key]] !== undefined) c[p[key]]++; });
  return c;
};
const fmt = (c, n) => VALS.map(v => `${v.padEnd(7)} ${String(c[v]).padStart(4)} ${pct(c[v], n).padStart(6)}`).join('   ');

console.log(`window ${DAYS}d  ${BASE}`);
console.log(`labels ${rows.length}${INCLUDE_DEBUG ? '' : ` (excluded ${all.length - rows.length} debug)`}   ` +
  `viewed ${people.fit_check_view || 0}  submitted ${people.fit_check_submit || 0} (${pct(people.fit_check_submit || 0, people.fit_check_view || 0)})  skipped ${people.fit_check_dismiss || 0}`);
if (!rows.length) { console.log('\nno labels yet.'); process.exit(0); }

console.log('\nfit rate per slot');
for (const slot of ['primary', 'secondary', 'shadow']) {
  console.log(`  ${slot.padEnd(9)} ${fmt(tally(rows, 'fit_' + slot), rows.length)}`);
}

console.log('\nprimary fit by shown primary');
const byArch = {};
rows.forEach(p => { (byArch[p.primary] = byArch[p.primary] || []).push(p); });
Object.entries(byArch).sort((a, b) => b[1].length - a[1].length).forEach(([a, list]) => {
  console.log(`  ${a.padEnd(10)} n=${String(list.length).padStart(3)}   ${fmt(tally(list, 'fit_primary'), list.length)}`);
});

console.log('\nprimary fit by score-margin quartile (Q1 = smallest margin)');
const withM = rows.filter(p => typeof p.margin === 'number').sort((a, b) => a.margin - b.margin);
if (withM.length < 4) console.log('  fewer than 4 labels with a margin; skipped');
else for (let q = 0; q < 4; q++) {
  const part = withM.slice(Math.floor((q * withM.length) / 4), Math.floor(((q + 1) * withM.length) / 4));
  const lo = part[0].margin, hi = part[part.length - 1].margin;
  console.log(`  Q${q + 1} [${lo.toFixed(3)}..${hi.toFixed(3)}] n=${String(part.length).padStart(3)}   ${fmt(tally(part, 'fit_primary'), part.length)}`);
}

const byScoring = {};
rows.forEach(p => { byScoring[p.scoring] = (byScoring[p.scoring] || 0) + 1; });
console.log('\nby scoring version: ' + Object.entries(byScoring).map(([k, v]) => `${k} ${v}`).join(' | '));

if (j.notes && j.notes.length) {
  console.log(`\n"call yourself instead" notes (${j.notes.length}):`);
  j.notes.slice(0, 50).forEach(n => console.log(`  ${String(n.created_at).slice(0, 10)}  ${n.body}`));
}

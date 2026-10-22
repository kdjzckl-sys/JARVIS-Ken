#!/usr/bin/env node
// Alt. Ego C-Suite scoreboard: the daily read, in code. Class C: no model, $0, read-only.
//   node os/altego/csuite/scoreboard.mjs [--base https://www.alt-ego.org]
// Token: ALTEGO_ADMIN_TOKEN, else ADMIN_TOKEN from the Alt.-Ego- server/.env (never printed).
// Replaces an agent run for maybach's 23:00 read (coo-plan.md section 4). Targets: MEASUREMENT.md.
import fs from 'node:fs';
import os from 'node:os';

const ROOT = new URL('../../../', import.meta.url);           // JARVIS repo root
const at = (p) => new URL(p, ROOT);
const args = process.argv.slice(2);
const BASE = ((i => i >= 0 ? args[i + 1] : null)(args.indexOf('--base')) || 'https://www.alt-ego.org').replace(/\/+$/, '');
let TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) {
  try {
    const env = fs.readFileSync('C:/Users/lionelke/Downloads/Alt.-Ego-/server/.env', 'utf8');
    const m = env.match(/^ADMIN_TOKEN=(.*)$/m); if (m) TOKEN = m[1].trim().replace(/^"|"$/g, '');
  } catch { /* fall through */ }
}
if (!TOKEN) { console.error('No admin token (ALTEGO_ADMIN_TOKEN or server/.env ADMIN_TOKEN).'); process.exit(1); }
const get = async (path) => {
  const r = await fetch(BASE + path, { headers: { 'x-admin-token': TOKEN } });
  if (!r.ok) throw new Error(`${path} -> ${r.status}`);
  return r.json();
};
const funnel = async (days) => {
  const j = await get(`/api/events/funnel?days=${days}`); const by = {};
  for (const row of j.funnel) { const k = row.step ? `${row.name}:${row.step}` : row.name; by[k] = (by[k] || 0) + row.people; }
  return { landing: by.landing_view || 0, cta: by.landing_cta_click || 0, start: by.intake_start || 0, complete: by.intake_complete || 0,
    p1View: by['intake_step_view:p1'] || 0, p1Submit: by['intake_step_submit:p1'] || 0,
    shared: by.share_card_shared || 0, generated: by.share_card_generated || 0 };
};
const pad = (s, n) => String(s).padEnd(n);
const flag = (bad, s) => (bad ? '  !! ' : '     ') + s;

// 0. Box
let diskGB = null;
try { const s = fs.statfsSync('C:/'); diskGB = (s.bavail * s.bsize) / 1e9; } catch { /* older node */ }
const ramGB = os.freemem() / 1e9;
const today = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });
console.log(`ALT. EGO SCOREBOARD  ${today} ET   base ${BASE}`);
console.log(flag(ramGB < 2 || (diskGB !== null && diskGB < 5), `box: RAM ${ramGB.toFixed(1)} GB free, C: ${diskGB === null ? '?' : diskGB.toFixed(1)} GB free (restart line: 2 GB RAM / 5 GB disk)`));

// 1-2. Traffic + finishes, week over week vs the 10-17 baseline
const d1 = await funnel(1), d7 = await funnel(7);
let base7 = null;
try { base7 = JSON.parse(fs.readFileSync(at('os/altego/dashboard/2026-10-17-baseline.json'), 'utf8')).d7; } catch { /* none */ }
console.log('\nTRAFFIC + FINISHES (distinct browsers; includes founder/test sessions until G-2 lands)');
console.log(`     ${pad('', 16)}${pad('today', 8)}${pad('7 days', 8)}${pad('baseline 7d (10-17)', 20)}`);
for (const [k, label] of [['landing', 'landings'], ['start', 'intake starts'], ['complete', 'finishers']]) {
  const b = base7 ? (k === 'landing' ? base7.landing_view : k === 'start' ? base7.intake_start : base7.intake_complete) : null;
  console.log(flag(b !== null && d7[k] < b, `${pad(label, 16)}${pad(d1[k], 8)}${pad(d7[k], 8)}${b === null ? '-' : b}${b !== null ? (d7[k] > b ? '  up' : d7[k] < b ? '  DOWN' : '  flat') : ''}`));
}
const fr = d7.start ? `${d7.complete} of ${d7.start}` : 'no starts';
console.log(flag(d7.start >= 10 && d7.complete / d7.start < 0.5, `finish rate (7d): ${fr}   target 50%+, reported as counts until 50 finishers`));
const d30 = await funnel(30);
console.log(flag(d7.p1View >= 5 && d7.p1Submit / d7.p1View < 0.7, `first prompt (7d): ${d7.p1Submit} of ${d7.p1View} submitted   30d: ${d30.p1Submit} of ${d30.p1View}   (the measured leak: findings/2026-10-18-intake-leak-is-prompt-one.md)`));
console.log(flag(d7.complete >= 4 && d7.shared === 0, `card shares (7d): ${d7.shared} shared / ${d7.generated} generated / ${d7.complete} finishers   target 25%+ of finishers`));

// 3. Channels (first-touch ?via=)
console.log('\nCHANNELS, 7 days (first touch; test-* excluded)');
try {
  const v = await get('/api/events/via?days=7');
  const rows = (v.rows || v.via || []).filter(r => !/^test-/.test(r.via || ''));
  const group = (via) => {
    const m = /^kenneth-ep(\d+)$/.exec(via || '');
    if (m) { const n = +m[1]; return n >= 200 ? 'creators (ep2NN)' : n >= 100 ? 'warm channels (ep1xx)' : 'founder reels'; }
    if (/^altdotego-ep/.test(via || '')) return '@altdotego reels';
    return via ? 'other tag' : 'untagged';
  };
  const agg = {};
  for (const r of rows) {
    const g = group(r.via); agg[g] = agg[g] || { landed: 0, start: 0, complete: 0, tags: [] };
    agg[g].landed += r.landed || 0; agg[g].start += r.intake_start || 0; agg[g].complete += r.intake_complete || 0;
    if (r.via) agg[g].tags.push(`${r.via}:${r.intake_start || 0}/${r.intake_complete || 0}`);
  }
  if (!Object.keys(agg).length) console.log('     no tagged traffic in 7 days');
  for (const [g, a] of Object.entries(agg)) console.log(`     ${pad(g, 24)} landed ${pad(a.landed, 4)} started ${pad(a.start, 4)} finished ${pad(a.complete, 4)} ${a.tags.slice(0, 6).join(' ')}`);
  const nonFriend = Object.entries(agg).filter(([g]) => g !== 'untagged').reduce((s, [, a]) => s + a.complete, 0);
  console.log(flag(false, `finishers on tagged channels (7d): ${nonFriend}   Nov 1 target: 25 from non-friend tags`));

  // ASKED vs UNASKED (VC Council 2026-10-22, gurley). Asked = people Kenneth reached
  // himself (ep1xx sends/QRs, ep2NN creator outreach). Unasked = reels, bio, brand
  // account, and card:<archetype> = an Origin Card link someone else shared.
  // Only Unasked is evidence of pull; report the two separately everywhere (YC too).
  const side = (via) => {
    if (/^card:/.test(via || '')) return 'unasked';
    const m = /^kenneth-ep(\d+)$/.exec(via || '');
    if (m) return +m[1] >= 100 ? 'asked' : 'unasked';
    if (/^altdotego-ep/.test(via || '')) return 'unasked';
    return 'other';
  };
  const sum = { asked: { start: 0, complete: 0 }, unasked: { start: 0, complete: 0 }, card: { start: 0, complete: 0 } };
  for (const r of rows) {
    const s = side(r.via); if (s === 'other') continue;
    sum[s].start += r.intake_start || 0; sum[s].complete += r.intake_complete || 0;
    if (/^card:/.test(r.via || '')) { sum.card.start += r.intake_start || 0; sum.card.complete += r.intake_complete || 0; }
  }
  console.log(`     ASKED    started ${pad(sum.asked.start, 4)} finished ${pad(sum.asked.complete, 4)}   (your sends, QRs, creators)`);
  console.log(`     UNASKED  started ${pad(sum.unasked.start, 4)} finished ${pad(sum.unasked.complete, 4)}   (reels, bio, brand, cards others shared)`);
  console.log(`     card loop (untagged ?c=): started ${sum.card.start}, finished ${sum.card.complete}`);
  console.log(flag(false, `council kill line (needs both fixes live; read 11-01 over the window since deploy, not this 7d view): unasked starts ${sum.unasked.start}/10, card finishers ${sum.card.complete}/3`));
} catch (e) { console.log(flag(true, `via read failed: ${e.message}`)); }

// 4. Reels registered via /posted
let reels = null;
try { reels = fs.readFileSync(at('areas/content/altego/performance.jsonl'), 'utf8').split('\n').filter(l => l.trim()).length; } catch { /* none */ }
console.log('\nREACH');
console.log(flag(reels === 0, `reels registered (/posted): ${reels === null ? 'UNMEASURED (no store)' : reels}`));

// 5-6. Capital + App Store: file presence only (status lives in LEDGER.md)
const has = (p) => fs.existsSync(at(p));
console.log('\nCAPITAL + APP STORE (status of record: os/altego/csuite/LEDGER.md)');
console.log(flag(!has('os/altego/vc-playbook/APPLICATIONS-DRAFT.md'), `application drafts: ${has('os/altego/vc-playbook/APPLICATIONS-DRAFT.md') ? 'present' : 'missing'}   speedrun closes Nov 1 23:59 PT, YC Nov 2 20:00 PT (leave decision first)`));
console.log(flag(false, `token pass gate: node os/altego/brand-system/token-audit.mjs <base>   (must PASS before ultron)`));

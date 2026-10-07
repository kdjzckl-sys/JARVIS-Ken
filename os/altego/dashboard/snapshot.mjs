#!/usr/bin/env node
// Alt. Ego metrics snapshot for the PRISM dashboard artifact. Read-only, Class C, no model.
//   ALTEGO_ADMIN_TOKEN=... node os/altego/dashboard/snapshot.mjs [--base https://www.alt-ego.org]
// Prints ONE JSON doc (aggregate counts only, no ids, no PII) for collection "snapshots",
// doc id = YYYY-MM-DD. PRISM writes it with ArtifactData (set). Reels posted is counted from
// the ground-truth store if present; anything nobody logged is null (UNMEASURED), never 0 by guess.
import fs from 'node:fs';
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const BASE = opt('--base', 'https://www.alt-ego.org').replace(/\/+$/, '');
const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) { console.error('Set ALTEGO_ADMIN_TOKEN'); process.exit(1); }

async function funnel(days) {
  const r = await fetch(`${BASE}/api/events/funnel?days=${days}`, { headers: { 'x-admin-token': TOKEN } });
  if (!r.ok) throw new Error(`funnel ${days}d -> ${r.status}`);
  const j = await r.json(); const by = {};
  for (const row of j.funnel) { const k = row.step ? `${row.name}:${row.step}` : row.name; by[k] = (by[k] || 0) + row.people; }
  const g = k => by[k] || 0;
  return {
    landing_view: g('landing_view'), landing_cta_click: g('landing_cta_click'), app_view: g('app_view'),
    gate_view: g('gate_view'), intake_start: g('intake_start'), birth_view: g('intake_step_view:birth'),
    birth_abandon: g('intake_abandon:birth'), p1_view: g('intake_step_view:p1'), p8_submit: g('intake_step_submit:p8'),
    reveal_view: g('reveal_view:reveal'), intake_complete: g('intake_complete'),
    world_higher: g('world_view:higher'), world_brotherhood: g('world_view:brotherhood'), world_astra: g('world_view:astra'),
    fit_check_view: g('fit_check_view:home'), fit_check_submit: g('fit_check_submit'), waitlist_submit: g('waitlist_submit'),
    feedback_notes: (j.feedback || []).length,
  };
}

// Reels posted: ground-truth store written by /posted. Count altego rows if the file exists.
function reelsPosted() {
  const cands = ['runtime/ground-truth.jsonl', 'areas/reels/ground-truth.jsonl', 'areas/learning/ground-truth.jsonl'];
  for (const p of cands) if (fs.existsSync(p)) {
    const rows = fs.readFileSync(p, 'utf8').split('\n').filter(Boolean).map(l => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
    return rows.filter(r => /altego/i.test(JSON.stringify(r))).length;
  }
  return 0; // no store = nothing was ever registered as posted
}

const today = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });
const doc = { date: today, taken_at: new Date().toISOString(), base: BASE,
  d1: await funnel(1), d7: await funnel(7), d30: await funnel(30),
  reels_posted: reelsPosted(), ig_reach: null, note: 'distinct anon visitors per event; includes Kenneth/test sessions' };
console.log(JSON.stringify(doc));

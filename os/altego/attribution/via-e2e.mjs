#!/usr/bin/env node
// End-to-end check of the ?via= link: land -> CTA -> app -> Begin Initiation (intake_start),
// then read GET /api/events/via and assert the tag's landed + intake_start counts went up by 1.
//   ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-e2e.mjs <base> [tag=test-ep999]
// Use a test-* tag on live so the row is obviously not an episode (and filter it out of readouts).
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');

const base = (process.argv[2] || 'http://localhost:3078').replace(/\/+$/, '');
const tag = process.argv[3] || 'test-ep999';
const TOKEN = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
if (!TOKEN) { console.error('Set ALTEGO_ADMIN_TOKEN'); process.exit(1); }

const read = async () => {
  const r = await fetch(`${base}/api/events/via?days=1`, { headers: { 'x-admin-token': TOKEN } });
  if (!r.ok) throw new Error('via read ' + r.status);
  const row = (await r.json()).rows.find(x => x.via === tag);
  return row || { landed: 0, cta: 0, intake_start: 0, intake_complete: 0 };
};

const before = await read();
const b = await pw.chromium.launch();
const p = await (await b.newContext({ viewport: { width: 390, height: 844 } })).newPage();
const sent = [];
p.on('request', rq => { if (rq.url().endsWith('/api/events') && rq.method() === 'POST') sent.push(rq.postData() || ''); });
try {
  await p.goto(`${base}/?via=${tag}`, { waitUntil: 'networkidle' });
  await p.click('[data-ae-cta]');
  await p.waitForURL(/\/app|alt-ego-app/, { timeout: 20000 });
  await p.waitForLoadState('networkidle');
  await p.evaluate(() => { const g = document.getElementById('auth-gate'); if (g) g.classList.remove('shown'); });
  await p.click('text=Begin Initiation');
  await p.waitForTimeout(4000);   // AE flushes its batch on a timer
} finally {
  await b.close();
}
const landedWithVia = sent.some(s => s.includes('"landing_view"') && s.includes(`"via":"${tag}"`));
const started = sent.some(s => s.includes('"intake_start"'));
await new Promise(r => setTimeout(r, 2000));
const after = await read();
const ok = landedWithVia && started && after.landed === before.landed + 1 && after.intake_start === before.intake_start + 1;
console.log(JSON.stringify({ base, tag, landedWithVia, started, before, after, ok }));
process.exit(ok ? 0 : 3);

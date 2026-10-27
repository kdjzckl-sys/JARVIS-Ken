// IG in-app guest SAVES with the emailed 6-digit code (2026-10-27, PRISM).
// LOCAL ONLY: a server started from the worktree on a smoke DB branch with SERVE_STATIC=1 and
// RESEND_API_KEY empty (dev logs "magic link for <email>: <url>  code NNNNNN" to its stdout).
//   PORT=3077 SERVE_STATIC=1 RESEND_API_KEY= node server.js > <log>
//   node os/altego/beta-launch/ig-code-save.mjs <server-log> [base=http://localhost:3077] [chromium|webkit]
// Proves: guest run in an Instagram UA -> reveal -> save gate -> code form hidden until a send ->
// send -> type the code from the log -> signed in IN THIS TAB -> guest claimed (owner = user id,
// guest flag gone) -> the profile row in the DB carries the guest's archetype.
// Control: a wrong code is refused and leaves the guest unclaimed. Events never leave the box
// (answered 204 locally). The throwaway user is deleted at the end.
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import crypto from 'node:crypto';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
const pg = require('pg');
const dotenv = require('dotenv');

const LOG = process.argv[2];
const BASE = (process.argv[3] || 'http://localhost:3077').replace(/\/+$/, '');
const engine = process.argv[4] || 'chromium';
if (!LOG) { console.error('usage: ig-code-save.mjs <server-log> [base] [engine]'); process.exit(2); }
if (!/^http:\/\/(localhost|127\.0\.0\.1):\d+$/.test(BASE)) { console.error('local servers only'); process.exit(2); }
const env = dotenv.parse(readFileSync('C:/Users/lionelke/Downloads/altego-wt/otp/server/.env'));
if (!/ep-ancient-cherry/.test(env.DATABASE_URL || '')) { console.error('refusing: DATABASE_URL is not the smoke branch'); process.exit(2); }
const IG_UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 340.0.0.0';
const email = `igcode-${crypto.randomBytes(4).toString('hex')}@smoke.invalid`;

const b = await pw[engine].launch();
const ctx = await b.newContext({ userAgent: IG_UA, viewport: { width: 390, height: 844 }, isMobile: engine === 'chromium' ? true : undefined, hasTouch: true });
await ctx.route('**/api/events', r => r.fulfill({ status: 204, body: '' }));
const p = await ctx.newPage();
const errs = [];
p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
const out = { engine, email };
// A fresh connection per use: an idle one is cut while the intake runs (several minutes).
async function withDb(fn) {
  const db = new pg.Client({ connectionString: env.DATABASE_URL, ssl: { rejectUnauthorized: true } });
  db.on('error', () => {});
  await db.connect();
  try { return await fn(db); } finally { await db.end().catch(() => {}); }
}
try {
  await p.goto(`${BASE}/?h=quit&via=test-ep994`, { waitUntil: 'networkidle' });
  await p.click('[data-ae-cta="hero"]');
  await p.waitForURL(/\/app|alt-ego-app/, { timeout: 20000 });
  await p.waitForSelector('#q-textarea', { state: 'visible', timeout: 25000 }).catch(() => {});
  out.guestAtStart = await p.evaluate(() => !!sessionStorage.getItem('altego_guest'));

  // Same driver as live-ig-funnel.mjs (real Playwright clicks on a marked target).
  const FWD = /^(begin|continue|next|submit|confirm|reveal|see|finish|done|i'?m ready|start|enter|proceed|lock|save|that'?s me|yes|compute|calculate|initiate|show|open|go|accept|keep|this is|it fits|correct|onward)/i;
  let last = '', same = 0, steps = 0;
  for (; steps < 900; steps++) {
    const st = await p.evaluate((fwdSrc) => {
      const FWD = new RegExp(fwdSrc, 'i');
      const vis = e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden]'); };
      const scr = document.querySelector('.screen.active'); const id = scr ? scr.id : 'none';
      if (id === 'reveal' || id === 'scoring-error' || id === 'worlds') return { id, done: true };
      const root = scr || document.body;
      const set = (el, v) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype; Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
      const acted = [];
      for (const el of root.querySelectorAll('input, textarea, select')) {
        if (!vis(el) || el.disabled) continue;
        const t = (el.type || '').toLowerCase();
        if (el.tagName === 'SELECT') { if (el.selectedIndex <= 0 && el.options.length > 1) { el.selectedIndex = 1; el.dispatchEvent(new Event('change', { bubbles: true })); acted.push('select'); } continue; }
        if (t === 'radio') { if (el.name && !root.querySelector(`input[name="${el.name}"]:checked`)) { el.click(); acted.push('radio'); } continue; }
        if (t === 'checkbox') continue;
        if (t === 'range') { set(el, String(Math.round((+el.min + +el.max) / 2) + 1)); acted.push('range'); continue; }
        if (el.value) continue;
        if (t === 'date') set(el, '2006-06-15'); else if (t === 'time') set(el, '14:30'); else if (t === 'number') set(el, '5');
        else set(el, 'I keep my promises when someone is watching, and I drift when nobody is. I want to train hard and build something real.');
        acted.push(t || el.tagName);
      }
      const opts = [...root.querySelectorAll('button, [role=button], .option, .choice, [data-value], [data-choice]')].filter(vis);
      const isChoice = e => /option|choice|card|pill|answer|chip|tile|dilemma|scale|likert/i.test(e.className + ' ' + (e.getAttribute('data-value') !== null ? 'option' : ''));
      const isSel = e => /selected|active|chosen|is-on/i.test(e.className) || e.getAttribute('aria-pressed') === 'true';
      const choice = opts.find(e => !FWD.test((e.innerText || '').trim()) && isChoice(e) && !isSel(e));
      document.querySelectorAll('[data-drv]').forEach(e => e.removeAttribute('data-drv'));
      if (choice && !opts.some(e => isChoice(e) && isSel(e))) { choice.setAttribute('data-drv', '1'); return { id, acted: [...acted, 'choice'], real: true, q: (root.innerText || '').replace(/\s+/g, ' ').slice(0, 60) }; }
      const fwd = opts.filter(e => !e.disabled && FWD.test((e.innerText || e.getAttribute('aria-label') || '').trim()));
      const btn = fwd[fwd.length - 1];
      if (btn) { btn.setAttribute('data-drv', '1'); return { id, acted, clicked: (btn.innerText || '').trim().slice(0, 30), real: true, q: (root.innerText || '').replace(/\s+/g, ' ').slice(0, 60) }; }
      return { id, acted, stuck: true };
    }, FWD.source);
    if (st.done) { out.reached = st.id; break; }
    if (st.real) await p.locator('[data-drv="1"]').first().click({ timeout: 8000 }).catch(() => {});
    const sig = JSON.stringify(st); same = sig === last ? same + 1 : 0; last = sig;
    if (same > 12) { out.stuck = sig.slice(0, 200); break; }
    await p.waitForTimeout(250);
    if (st.acted && st.acted.length && !st.clicked) await p.waitForTimeout(700);
  }
  out.steps = steps;
  await p.waitForTimeout(9000);
  const enter = p.locator('button:visible', { hasText: 'Enter Your Worlds' }).first();
  await enter.scrollIntoViewIfNeeded({ timeout: 10000 }).catch(() => {});
  await enter.click({ timeout: 10000 });
  await p.waitForTimeout(2500);
  const pre = await p.evaluate(() => ({
    saveGate: document.getElementById('auth-gate').classList.contains('saving'),
    codeHiddenBeforeSend: document.getElementById('auth-code-form').hidden,
    // email is on (dev server): the in-app note must point at the code, not at "Open in browser"
    inappNoteSaysCode: !!document.getElementById('auth-inapp-email').offsetParent && !document.getElementById('auth-inapp-google').offsetParent,
    codeInputFontPx: parseFloat(getComputedStyle(document.getElementById('auth-code')).fontSize),
    archetype: (typeof state !== 'undefined' && state && state.archetype && state.archetype.primary) || null
  }));
  Object.assign(out, pre);

  // Send the link + code from THIS tab.
  await p.fill('#auth-email', email);
  await p.click('#auth-magic-btn');
  await p.waitForTimeout(3000);
  out.codeShownAfterSend = await p.evaluate(() => !document.getElementById('auth-code-form').hidden);
  const m = [...readFileSync(LOG, 'utf8').matchAll(new RegExp(`magic link for ${email.replace(/[.+]/g, '\\$&')}: \\S+\\s+code (\\d{6})`, 'g'))].pop();
  if (!m) throw new Error('code not found in server log');
  const code = m[1];

  // Control: a wrong code is refused, nothing is claimed.
  await p.fill('#auth-code', String((Number(code) + 1) % 1e6).padStart(6, '0'));
  await p.click('#auth-code-btn');
  await p.waitForTimeout(2000);
  out.wrongCode = await p.evaluate(() => ({ status: (document.getElementById('auth-status').innerText || '').slice(0, 80), owner: localStorage.getItem('altego.owner') }));

  // The real code.
  await p.fill('#auth-code', code.slice(0, 3) + ' ' + code.slice(3));
  await p.click('#auth-code-btn');
  await p.waitForTimeout(6000);
  out.after = await p.evaluate(() => ({
    signedIn: !!(window.__altEgoAuth && window.__altEgoAuth.getUser && window.__altEgoAuth.getUser()),
    owner: localStorage.getItem('altego.owner'),
    guestFlag: sessionStorage.getItem('altego_guest'),
    gateShown: document.getElementById('auth-gate').classList.contains('shown'),
    archetype: (typeof state !== 'undefined' && state && state.archetype && state.archetype.primary) || null
  }));
  await p.waitForTimeout(4000);   // let the debounced profile sync land
  const row = await withDb(db => db.query(
    `select pr.archetype, pr.onboarding_complete, (pr.data ? 'engine' or pr.data ? 'state') as has_state, u.id
       from users u left join profiles pr on pr.user_id = u.id where lower(u.email) = lower($1)`, [email]));
  out.db = row.rows[0] || null;
} finally {
  await b.close();
  await withDb(async db => {
    await db.query('delete from auth_magic_links where lower(email) = lower($1)', [email]);
    await db.query('delete from users where lower(email) = lower($1)', [email]);
  });
}
out.pageErrors = errs;
out.ok = out.guestAtStart && out.reached === 'reveal' && out.saveGate && out.codeHiddenBeforeSend && out.codeShownAfterSend &&
  out.inappNoteSaysCode && out.codeInputFontPx >= 16 &&
  !(out.wrongCode.owner || '').match(/^[0-9a-f-]{36}$/) && out.after.signedIn && out.db && out.after.owner === String(out.db.id) &&
  !out.after.guestFlag && !!out.db.has_state && !errs.length;
console.log(JSON.stringify(out, null, 1));
process.exit(out.ok ? 0 : 3);

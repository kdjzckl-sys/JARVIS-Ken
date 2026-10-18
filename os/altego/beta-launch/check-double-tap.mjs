// Double-tap guard check (run against a local server on :3077): node check-double-tap.mjs [chromium|webkit]. Two submits for the same on-screen prompt must advance exactly one prompt.
import { createRequire } from 'node:module';
const require = createRequire('C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json');
const pw = require('playwright');
const engine = process.argv[2] || 'chromium';
const b = await pw[engine].launch();
const p = await (await b.newContext(engine === 'webkit' ? pw.devices['iPhone 13'] : { viewport: { width: 390, height: 844 } })).newPage();
const errs = [];
p.on('pageerror', e => errs.push(e.message));
await p.route('**/api/events', r => r.abort());
await p.goto('http://localhost:3077/alt-ego-app.html?nologin=1');
const ok = await p.waitForFunction(() => typeof ENGINE !== 'undefined' && ENGINE.PHASE2_PROMPTS && typeof submitPrompt === 'function', null, { timeout: 20000 }).then(() => true).catch(() => false);
if (!ok) {
  console.log('globals', JSON.stringify(await p.evaluate(() => ({ ENGINE: typeof window.ENGINE, prompts: window.ENGINE ? typeof ENGINE.PHASE2_PROMPTS : 'n/a',
    submitPrompt: typeof submitPrompt, state: typeof state, screen: (document.querySelector('.screen.active') || {}).id, url: location.href }))), 'pageErrors', JSON.stringify(errs.slice(0, 3)));
  await b.close(); process.exit(1);
}
const r = await p.evaluate(() => {
  const P = ENGINE.PHASE2_PROMPTS, out = { prompts: P.length };
  state.currentQ = 0;
  renderPrompt();
  const ta = document.getElementById('q-textarea');
  out.textarea = !!ta;
  if (ta) ta.value = 'first answer for the double tap check';
  const id0 = P[0].id;
  submitPrompt(id0); submitPrompt(id0);            // the double tap
  out.afterDoubleTap = state.currentQ;             // expect 1, not 2
  // Last prompt: a double tap must not run past the end.
  state.currentQ = P.length - 1;
  renderPrompt();
  const ta2 = document.getElementById('q-textarea');
  if (ta2) ta2.value = 'last answer for the double tap check';
  const idLast = P[P.length - 1].id;
  let threw = null;
  try { submitPrompt(idLast); submitPrompt(idLast); } catch (e) { threw = e.message; }
  out.afterLastDoubleTap = state.currentQ;         // expect P.length (not P.length + 1)
  out.threw = threw;
  return out;
});
console.log(engine, JSON.stringify(r), 'pageErrors', JSON.stringify(errs.slice(0, 3)));
await b.close();

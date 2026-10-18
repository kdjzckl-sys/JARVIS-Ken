/* ui-libraries recipe harness.
 *
 * Runs every pattern recipe (recipes/*.html) in Playwright Chromium AND WebKit,
 * each twice (normal motion, prefers-reduced-motion: reduce), at a phone
 * viewport. A recipe passes only if, in all four runs:
 *   - every step of its embedded test plan (<script id="recipe-test">) holds,
 *   - no console error or uncaught exception fires,
 *   - every visible interactive target matching plan.targets48 is >= 48x48 CSS px
 *     (checked at load and again after the last step).
 *
 * The step vocabulary is defined in areas/learning/ui-libraries/CONTRACT.md.
 *
 * WHAT A PASS MEANS, and what it does not:
 *   Playwright's WebKit is WebKit trunk + patches. It is NOT iOS WKWebView, and
 *   it is far newer than Alt. Ego's iOS 15.0 floor. A WebKit PASS means "the
 *   engine family implements this and the keyboard contract holds". It does not
 *   prove the recipe works on iOS 15: that is what each recipe's fallback path
 *   is for, and `--floor` exercises it by deleting the modern APIs first.
 *   Nothing here measures frame rate or paint cost.
 *
 * Usage:
 *   node .claude/skills/ui-libraries/recipes/run.mjs [file.html ...] [--engines chromium,webkit] [--floor] [--json]
 *   PW_ROOT overrides where playwright-core is loaded from.
 */
import { pathToFileURL, fileURLToPath } from 'node:url';
import { existsSync, readdirSync, writeFileSync, readFileSync } from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PW_DEFAULT = path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), 'AppData/Local'),
  'jarvis-tools/pw-1.62.1/node_modules/playwright-core');
const PW_ROOT = process.env.PW_ROOT || PW_DEFAULT;
if (!existsSync(path.join(PW_ROOT, 'package.json'))) {
  console.error(`playwright-core not found at ${PW_ROOT}. Install playwright-core@1.62.1 there (matches chromium-1234 / webkit-2336), or set PW_ROOT.`);
  process.exit(2);
}
const PW = await import(pathToFileURL(path.join(PW_ROOT, 'index.js')).href);
const pw = PW.default ?? PW;
const PW_VERSION = JSON.parse(readFileSync(path.join(PW_ROOT, 'package.json'), 'utf8')).version;

const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const engines = opt('--engines', 'chromium,webkit').split(',');
const FLOOR = flag('--floor');
const files = args.filter((a, i) => a.endsWith('.html') && args[i - 1] !== '--engines');
const targets = files.length ? files.map((f) => path.resolve(f))
  : readdirSync(HERE).filter((f) => f.endsWith('.html')).sort().map((f) => path.join(HERE, f));

/* --floor: approximate an old engine by removing the modern APIs before any
   page script runs, so the recipe's fallback path is what gets tested. This is
   a simulation of feature ABSENCE only; it cannot reproduce old-engine bugs.
   LIMIT (found by the menu and combobox agents, 2026-10-18): only the JS
   CSS.supports() is patched. A stylesheet's @supports block still sees the real
   engine, so recipes gate modern CSS with a class JS sets on <html> from the
   same checks (e.g. html.has-anchor). A recipe that gates CSS with @supports
   alone runs BOTH paths under --floor and can pass for the wrong reason. */
const FLOOR_SHIM = () => {
  try { delete HTMLElement.prototype.showPopover; delete HTMLElement.prototype.hidePopover; delete HTMLElement.prototype.togglePopover; } catch (e) {}
  try { Object.defineProperty(HTMLElement.prototype, 'popover', { get() { return undefined; }, set() {}, configurable: true }); } catch (e) {}
  try { delete Document.prototype.startViewTransition; } catch (e) {}
  /* iOS 15.0-15.3 has no <dialog> methods (15.4) and no inert (15.5). Removing the
     IDL members steers feature-detecting recipes onto their fallback. The native
     inert ATTRIBUTE still works in the test engine, so a recipe's own inert
     fallback (aria-hidden + focus trap) is exercised for its code path, not proven. */
  try { delete HTMLDialogElement.prototype.showModal; delete HTMLDialogElement.prototype.show; } catch (e) {}
  try { delete HTMLElement.prototype.inert; } catch (e) {}
  const real = CSS.supports.bind(CSS);
  /* Everything newer than iOS 15.0 that platform-*.md lists, so a JS feature check
     for any of them takes the fallback: 15.4 (:has, :focus-visible, oklch/oklab, dvh/svh/lvh),
     16.0 (container queries), 16.2 (color-mix), 17.2 (linear() springs), 17.5+, 18, 26. */
  const modern = /anchor|position-area|position-try|view-transition|animation-timeline|interpolate-size|calc-size|field-sizing|base-select|light-dark|@starting-style|starting-style|text-wrap|from var\(|from oklch|from #|linear\(|:has\(|focus-visible|oklch|oklab|color-mix|container-type|\bcq[iwhb]\b|\b[dsl]vh\b/;
  CSS.supports = (...a) => (modern.test(a.join(' ')) ? false : real(...a));
};

/* Runs in the page. Is this element something a user can see? */
const SHOWN = (el) => {
  if (!el || !el.isConnected) return false;
  if (el.closest('[hidden]:not([hidden="until-found"])')) return false;
  if (el.closest('[inert]')) return false;
  const d = el.closest('dialog');
  if (d && !d.open) return false;
  for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
    const cs = getComputedStyle(n);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.contentVisibility === 'hidden') return false;
    if (parseFloat(cs.opacity) < 0.02) return false;
  }
  const r = el.getBoundingClientRect();
  return r.width > 0.5 && r.height > 0.5;
};

const sel = (name) => (name.startsWith('css:') ? name.slice(4) : `[data-test="${name}"]`);

async function settle(page) {
  await page.evaluate(() => new Promise((res) => {
    const anims = (document.getAnimations ? document.getAnimations() : []).map((a) => a.finished.catch(() => {}));
    Promise.race([Promise.all(anims), new Promise((r) => setTimeout(r, 450))]).then(() => requestAnimationFrame(() => res()));
  }));
  await page.waitForTimeout(40);
}

async function smallTargets(page, selector) {
  if (!selector) return [];
  return page.evaluate(({ selector, shown }) => {
    const isShown = new Function('return ' + shown)();
    const out = [];
    for (const el of document.querySelectorAll(selector)) {
      if (!isShown(el)) continue;
      if (el.closest('[data-test-exempt48]')) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 47.5 || r.height < 47.5) {
        out.push(`${el.tagName.toLowerCase()}${el.dataset.test ? '[' + el.dataset.test + ']' : ''}${el.id ? '#' + el.id : ''} ${Math.round(r.width)}x${Math.round(r.height)}`);
      }
    }
    return out;
  }, { selector, shown: SHOWN.toString() });
}

async function runStep(page, s) {
  if ('click' in s) { await page.locator(sel(s.click)).first().click({ timeout: 3000 }); await settle(page); return null; }
  if ('press' in s) {
    if (s.on) await page.locator(sel(s.on)).first().press(s.press, { timeout: 3000 });
    else await page.keyboard.press(s.press);
    await settle(page); return null;
  }
  if ('type' in s) { await page.locator(sel(s.on)).first().pressSequentially(s.type, { timeout: 5000 }); await settle(page); return null; }
  if ('wait' in s) { await page.waitForTimeout(Math.min(600, s.wait)); return null; }
  if ('expect' in s) {
    const r = await page.evaluate(({ s, selector, shown }) => {
      const isShown = new Function('return ' + shown)();
      const el = document.querySelector(selector);
      const ae = document.activeElement;
      const desc = (n) => (n ? `${n.tagName.toLowerCase()}${n.dataset && n.dataset.test ? '[' + n.dataset.test + ']' : ''}${n.id ? '#' + n.id : ''}` : 'null');
      switch (s.expect) {
        case 'visible': return isShown(el) ? null : `${s.el} not visible${el ? '' : ' (missing)'}`;
        case 'hidden': return !isShown(el) ? null : `${s.el} still visible`;
        case 'focused': return el && ae === el ? null : `focus on ${desc(ae)}, expected ${s.el}`;
        case 'focusWithin': return el && ae && ae !== document.body && el.contains(ae) ? null : `focus on ${desc(ae)}, not inside ${s.el}`;
        case 'attr': {
          if (!el) return `${s.el} missing`;
          const v = el.getAttribute(s.name);
          return v === (s.value === undefined ? v : s.value) ? null : `${s.el}[${s.name}]=${JSON.stringify(v)}, expected ${JSON.stringify(s.value)}`;
        }
        case 'text': return el && (el.textContent || '').includes(s.contains) ? null : `${s.el} text lacks ${JSON.stringify(s.contains)}`;
        case 'count': {
          if (!el) return `${s.el} missing`;
          const n = el.querySelectorAll(s.selector).length;
          return n === s.n ? null : `${s.el} has ${n} × ${s.selector}, expected ${s.n}`;
        }
        default: return `unknown expect ${s.expect}`;
      }
    }, { s, selector: sel(s.el), shown: SHOWN.toString() });
    return r;
  }
  return `unknown step ${JSON.stringify(s)}`;
}

async function runOne(browser, file, reduced) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: reduced ? 'reduce' : 'no-preference' });
  if (FLOOR) await ctx.addInitScript(FLOOR_SHIM);
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text().slice(0, 200)); });
  page.on('pageerror', (e) => errors.push('uncaught: ' + String(e.message || e).slice(0, 200)));
  const res = { ok: false, step: null, why: null, errors, small: [] };
  try {
    await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
    await settle(page);
    const plan = await page.evaluate(() => { const n = document.getElementById('recipe-test'); return n ? JSON.parse(n.textContent) : null; });
    if (!plan || !Array.isArray(plan.steps) || !plan.steps.length) { res.why = 'no #recipe-test plan'; return res; }
    res.small.push(...(await smallTargets(page, plan.targets48)));
    for (let i = 0; i < plan.steps.length; i++) {
      let why;
      try { why = await runStep(page, plan.steps[i]); } catch (e) { why = String(e.message || e).split('\n')[0].slice(0, 200); }
      /* Targets inside overlays only exist once opened, so size-check after every interaction. */
      if (!('expect' in plan.steps[i]) && !('wait' in plan.steps[i])) res.small.push(...(await smallTargets(page, plan.targets48)));
      if (why) { res.step = i + 1; res.why = `${JSON.stringify(plan.steps[i])}: ${why}`; break; }
    }
    res.small = [...new Set(res.small)];
    res.ok = !res.why && errors.length === 0 && res.small.length === 0;
    return res;
  } catch (e) {
    res.why = 'load: ' + String(e.message || e).split('\n')[0];
    return res;
  } finally {
    await ctx.close();
  }
}

const results = { ran: new Date().toISOString(), playwright: PW_VERSION, floorShim: FLOOR, browsers: {}, recipes: {} };
for (const eng of engines) {
  const browser = await pw[eng].launch();
  results.browsers[eng] = browser.version();
  for (const file of targets) {
    const key = path.basename(file);
    results.recipes[key] ??= {};
    for (const reduced of [false, true]) {
      results.recipes[key][`${eng}${reduced ? '-reduced' : ''}`] = await runOne(browser, file, reduced);
    }
  }
  await browser.close();
}

let failed = 0;
const col = (s, n) => String(s).padEnd(n);
console.log(`playwright-core ${PW_VERSION} · ${Object.entries(results.browsers).map(([k, v]) => `${k} ${v}`).join(' · ')}${FLOOR ? ' · FLOOR SHIM (modern APIs removed)' : ''}`);
for (const [file, runs] of Object.entries(results.recipes)) {
  const bad = Object.entries(runs).filter(([, r]) => !r.ok);
  if (bad.length) failed++;
  console.log(`${bad.length ? 'FAIL' : 'PASS'}  ${col(file, 30)} ${Object.entries(runs).map(([k, r]) => `${k}:${r.ok ? 'ok' : 'x'}`).join('  ')}`);
  for (const [k, r] of bad) {
    if (r.why) console.log(`        ${k} step ${r.step ?? '-'}: ${r.why}`);
    if (r.errors.length) console.log(`        ${k} console: ${r.errors.slice(0, 3).join(' | ')}`);
    if (r.small.length) console.log(`        ${k} <48px: ${r.small.slice(0, 6).join(', ')}`);
  }
}
console.log(`${Object.keys(results.recipes).length - failed}/${Object.keys(results.recipes).length} recipes pass in every run.`);
if (flag('--json') || !files.length) {
  writeFileSync(path.join(HERE, FLOOR ? 'results-floor.json' : 'results.json'), JSON.stringify(results, null, 2) + '\n');
}
process.exit(failed ? 1 : 0);

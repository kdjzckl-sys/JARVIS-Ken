/* Alt. Ego UI — WebKit capability probe.
 *
 * WHY THIS EXISTS. Four lane items were filed as "blocked on an on-device
 * session". One of them — does WebKit support the View Transitions API — is a
 * FEATURE-SUPPORT question, not a performance question, and feature support can
 * be answered by an engine rather than by a phone. Playwright ships a WebKit
 * build that runs on Windows, so this box can answer it after all.
 *
 * WHAT IT DOES NOT ANSWER, and do not let anyone claim otherwise:
 *   - Playwright's WebKit is a build of WebKit trunk with Playwright patches.
 *     It is NOT Safari, and it is NOT iOS WKWebView, which lags trunk and
 *     carries its own quirks. A PASS here means "the engine family implements
 *     this", which is a far stronger signal than a compatibility table but is
 *     still not the shipping target.
 *   - Nothing about PAINT COST. Frame rates from a desktop WebKit on a laptop
 *     say nothing about a mid-tier Android or an iPhone. That half stays
 *     blocked on real hardware, correctly.
 *   - A FAIL here, by contrast, is close to decisive in the negative: if trunk
 *     WebKit lacks it, iOS WKWebView certainly does.
 *
 * Usage:  node areas/learning/altego-ui/webkit-probe.mjs [url]
 *         (defaults to the local static server the lane uses)
 */
/* Playwright is not a dependency of this repo -- it is resolved from wherever
   it already lives on the box (npx cache or a global/local install). ESM
   ignores NODE_PATH, so the path is resolved explicitly and passed as a file
   URL. Override with PW_ROOT if it moves. */
import { pathToFileURL } from 'node:url';
import { existsSync, readdirSync } from 'node:fs';
import path from 'node:path';

function findPlaywright() {
  if (process.env.PW_ROOT) return process.env.PW_ROOT;
  const home = process.env.USERPROFILE || process.env.HOME;
  const cands = [];
  const npx = path.join(home, 'AppData/Local/npm-cache/_npx');
  if (existsSync(npx)) {
    for (const d of readdirSync(npx)) cands.push(path.join(npx, d, 'node_modules/playwright'));
  }
  cands.push(path.join(home, 'AppData/Roaming/npm/node_modules/playwright'));
  cands.push(path.resolve('node_modules/playwright'));
  const hit = cands.find(c => existsSync(path.join(c, 'index.js')) || existsSync(path.join(c, 'package.json')));
  if (!hit) throw new Error('playwright not found. Install it, or set PW_ROOT.');
  return hit;
}

const PW = await import(pathToFileURL(path.join(findPlaywright(), 'index.js')).href);
const { webkit, chromium } = PW.default ?? PW;

const URL_ = process.argv[2] || 'http://127.0.0.1:8901/alt-ego-app.html?demo=1';

const PROBE = () => {
  const out = {};
  // The four capabilities the view-transition work and the scroll item depend on.
  out.startViewTransition = typeof document.startViewTransition === 'function';
  out.viewTransitionName = CSS.supports('view-transition-name', 'foo');
  out.viewTransitionClass = CSS.supports('view-transition-class', 'foo');
  out.animationTimelineView = CSS.supports('animation-timeline', 'view()');
  // @view-transition is an at-rule; CSS.supports cannot see it, so parse it.
  try {
    const s = document.createElement('style');
    s.textContent = '@view-transition { navigation: auto; }';
    document.head.appendChild(s);
    out.atViewTransitionParses = s.sheet.cssRules.length > 0;
    s.remove();
  } catch (e) { out.atViewTransitionParses = 'threw: ' + e.message; }
  // Secondary: things the Roll and the depth stack lean on.
  out.hasSelector = (() => { try { document.querySelector('body:has(div)'); return true; } catch (e) { return false; } })();
  out.backdropFilter = CSS.supports('backdrop-filter', 'blur(4px)') || CSS.supports('-webkit-backdrop-filter', 'blur(4px)');
  out.fontVariantNumeric = CSS.supports('font-variant-numeric', 'tabular-nums');
  out.positionSticky = CSS.supports('position', 'sticky');
  out.cssNesting = CSS.supports('selector(&)');
  return out;
};

// Does a real world crossing actually enter a transition, or silently fall back?
const CROSS = async () => {
  const seen = [];
  const orig = document.startViewTransition;
  if (typeof orig === 'function') {
    document.startViewTransition = function (cb) {
      seen.push(document.documentElement.dataset.vtTo || '(no key)');
      return orig.call(document, cb);
    };
  }
  for (const w of ['astra', 'higher', 'brotherhood']) {
    switchWorld(w);
    await new Promise(r => setTimeout(r, 700));
  }
  return {
    entered: seen,
    landedOn: document.querySelector('.world-content.active')?.dataset.world,
    rollRows: document.querySelectorAll('#bh-rank-list .bh-row').length,
    carriers: document.querySelectorAll('#bh-carry-list .bh-row--carrier').length,
  };
};

async function run(engine, name) {
  const b = await engine.launch();
  const page = await b.newPage({ viewport: { width: 1280, height: 860 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e.message)));
  await page.goto(URL_, { waitUntil: 'load' });
  await page.waitForTimeout(1200);
  const caps = await page.evaluate(PROBE);
  const cross = await page.evaluate(CROSS);
  await b.close();
  return { engine: name, version: b.version ? undefined : undefined, caps, cross, pageErrors: errors };
}

const wk = await run(webkit, 'webkit');
const ch = await run(chromium, 'chromium');

const diff = Object.keys(wk.caps).filter(k => String(wk.caps[k]) !== String(ch.caps[k]));
console.log(JSON.stringify({ url: URL_, webkit: wk, chromium: ch, capabilityDifferences: diff }, null, 2));

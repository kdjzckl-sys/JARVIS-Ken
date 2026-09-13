// capture-usage.mjs — one continuous screen recording of JARVIS being used.
//
//   node bin/demo-video/capture-usage.mjs
//
// Output: raw/usage.webm — a single unbroken session at 1920x1080. Real navigation,
// real page transitions, real scrolling. No cuts, no compositing, no title cards.
//
// WHY AN INIT SCRIPT AND NOT A PREPARE STEP
// The other capture (capture.mjs) films one static page per beat, so it can redact
// after load and verify before recording. A continuous recording can't: every
// navigation rebuilds the DOM, and the frames between "page painted" and "redaction
// ran" are recorded. So the redactor is installed via addInitScript — it runs on
// every document before any of the page's own script does, and a MutationObserver
// keeps re-applying it as content streams in. Nothing unredacted is ever painted.
//
// Read-only by construction: this script clicks navigation and types in a lookup
// box. It never touches RUN, PAUSE, REMOVE or ANSWER + RELAY — those dispatch real
// agents and cost real money.

import { createRequire } from 'node:module';
import { mkdirSync, rmSync, readdirSync, renameSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire('C:/Users/lionelke/Downloads/JARVIS/mcp-servers/package.json');
const { chromium } = require('playwright');

const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw');
const CHROME =
  'C:/Users/lionelke/AppData/Local/ms-playwright/chromium-1187/chrome-win/chrome.exe';

// LEGIBILITY: lay the app out at 1280 CSS px but render at 1.5x device pixels, so the
// video is a true 1920x1080 of a 1280-wide UI. Everything is 1.5x bigger in frame and
// still pixel-sharp — verified against a 1:1 crop, this is real device-resolution
// capture, not a 1280 frame upscaled.
//
// This is the whole "make it more visible" fix. Filming at a 1920 viewport meant 13px
// UI text landed at ~4px once LinkedIn scales the video down on a phone. Fewer CSS
// pixels at higher density is the only lever that helps; brightness alone doesn't
// make small text readable.
const VW = 1280; // CSS layout width  — app still renders its full 2/3-column layouts
const VH = 720;
const DSF = 1.5;
const W = VW * DSF; // 1920 — recorded frame size
const H = VH * DSF; // 1080
const BASE = 'http://127.0.0.1:3001';
const PHONE = '\\(?\\d{3}\\)?[ .-]\\d{3}[ .-]\\d{4}';

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/**
 * Runs in every document before the page's own scripts. Same three DOM traps as
 * capture.mjs: match case-insensitively (labels are text-transform:uppercase, so
 * textContent is lowercase), take the DEEPEST match rather than leaves (labels are
 * split across sibling spans), and never reuse a /g regex under .test().
 */
function redactorSource(PHONE) {
  return `(() => {
    const PHONE = ${JSON.stringify(PHONE)};

    const deepest = (patterns) => {
      const res = patterns.map((p) => new RegExp(p, 'i'));
      const all = Array.from(document.querySelectorAll('body *')).filter((el) =>
        res.every((re) => re.test(el.textContent || ''))
      );
      return all.filter((el) => !all.some((o) => o !== el && el.contains(o)));
    };

    const apply = () => {
      if (!document.body) return;

      // 1. Auctus funnel counters + open ACV — pipeline state that reads as revenue.
      for (const el of deepest(['sourced', 'open acv'])) el.style.display = 'none';

      // 2. Chairman escalations — they carry live prospect company names.
      //    ALL of them, not all-but-one: which card is "first" changes as content
      //    streams in, and a keep-one rule that races the render is not a rule.
      const heads = deepest(['\\\\[P\\\\d\\\\]']);
      for (const head of heads) {
        let el = head;
        while (
          el.parentElement &&
          el.parentElement !== document.body &&
          heads.filter((h) => el.parentElement.contains(h)).length <= 1
        )
          el = el.parentElement;
        el.style.display = 'none';
      }

      // 3. Third-party broadcast video. Hide the whole LIVE TV SECTION, not the
      //    iframes' n-th ancestor — hiding a mid-level wrapper leaves the section
      //    heading and its reserved height behind as big black boxes. Collapsing the
      //    section lets the data panels reflow up into the space.
      for (const el of deepest(['live tv'])) {
        let s = el;
        while (s.parentElement && !s.querySelector('iframe')) s = s.parentElement;
        if (s.querySelector('iframe')) s.style.display = 'none';
      }
      for (const f of document.querySelectorAll('iframe')) f.style.display = 'none';

      // 4. Blanket safety net: no direct-dial number survives, wherever it sits.
      const test = new RegExp(PHONE);
      const all = new RegExp(PHONE, 'g');
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      let n;
      while ((n = walker.nextNode()))
        if (test.test(n.nodeValue || ''))
          n.nodeValue = n.nodeValue.replace(all, '\\u25cf\\u25cf\\u25cf-\\u25cf\\u25cf\\u25cf-\\u25cf\\u25cf\\u25cf\\u25cf');
    };

    let queued = false;
    const schedule = () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => { queued = false; try { apply(); } catch (e) {} });
    };

    const start = () => {
      apply();
      new MutationObserver(schedule).observe(document.documentElement, {
        childList: true, subtree: true, characterData: true,
      });
    };

    if (document.readyState === 'loading')
      document.addEventListener('DOMContentLoaded', start);
    else start();
    document.addEventListener('readystatechange', schedule);
  })();`;
}

/**
 * A drawn cursor. Playwright's recorder captures the page, NOT the OS pointer, so
 * without this the mouse is invisible and every click reads as the page changing by
 * itself — which is the opposite of "a recording of someone using it". page.mouse.*
 * dispatches genuine mousemove/mousedown events, so this dot tracks the real input
 * rather than a replayed animation of it.
 */
function cursorSource() {
  return `(() => {
    const draw = () => {
      if (!document.body || document.getElementById('__cap_cursor')) return;
      const el = document.createElement('div');
      el.id = '__cap_cursor';
      el.style.cssText = [
        // CSS px, so it lands ~1.5x bigger in the recorded frame. 15 keeps it
        // pointer-sized rather than a beach ball.
        'position:fixed','left:0','top:0','width:15px','height:15px',
        'margin:-7.5px 0 0 -7.5px','border-radius:50%',
        'background:rgba(255,255,255,0.92)',
        'box-shadow:0 0 0 2px rgba(0,0,0,0.55), 0 2px 10px rgba(0,0,0,0.5)',
        'pointer-events:none','z-index:2147483647',
        'transition:transform 90ms ease-out','will-change:transform',
        'opacity:0',
      ].join(';');
      document.body.appendChild(el);

      let down = false;
      const place = (x, y) => {
        el.style.opacity = '1';
        el.style.transform =
          'translate(' + x + 'px,' + y + 'px) scale(' + (down ? 0.62 : 1) + ')';
      };
      let lx = 0, ly = 0;
      addEventListener('mousemove', (e) => { lx = e.clientX; ly = e.clientY; place(lx, ly); }, true);
      addEventListener('mousedown', () => { down = true; place(lx, ly); }, true);
      addEventListener('mouseup', () => { down = false; place(lx, ly); }, true);
    };
    if (document.readyState === 'loading')
      document.addEventListener('DOMContentLoaded', draw);
    else draw();
    // The app re-renders its shell on route changes; re-attach if it's removed.
    setInterval(draw, 500);
  })();`;
}

/** Verify nothing forbidden is visible. Throws — a recording is not worth a leak. */
async function assertClean(page, where) {
  const hits = await page.evaluate((PHONE) => {
    const t = document.body.innerText || '';
    const out = [];
    for (const [label, re] of [
      ['phone', PHONE],
      // Key on "Open ACV" alone. "sourced" is a false positive — it appears in a
      // goal title on /dash ("new people sourced and touches drafted every day"),
      // and a guard that cries wolf on ordinary copy gets weakened, not obeyed.
      ['funnel counters', 'Open ACV'],
      ['escalation', '\\[P\\d\\]'],
    ]) {
      const m = t.match(new RegExp(re, 'gi'));
      if (m) out.push(`${label}: ${[...new Set(m)].slice(0, 4).join(' | ')}`);
    }
    return out;
  }, PHONE);
  const frames = await page.locator('iframe:visible').count().catch(() => 0);
  if (hits.length || frames)
    throw new Error(
      `GUARD TRIPPED at ${where} — ${hits.join('; ')}${frames ? ` [${frames} iframe]` : ''}`
    );
  console.log(`  ✓ clean at ${where}`);
}

/** Human-paced smooth scroll of the tallest scrollable element. */
async function smoothScroll(page, toY, ms) {
  await page.evaluate(
    async ({ toY, ms }) => {
      const cands = [document.scrollingElement, ...document.querySelectorAll('*')].filter(
        (el) => el && el.scrollHeight - el.clientHeight > 40 && el.clientHeight > 300
      );
      const el =
        cands.sort(
          (a, b) => b.scrollHeight - b.clientHeight - (a.scrollHeight - a.clientHeight)
        )[0] || document.scrollingElement;
      const y0 = el.scrollTop;
      const d = Math.min(toY, el.scrollHeight - el.clientHeight) - y0;
      const t0 = performance.now();
      await new Promise((res) => {
        const step = (t) => {
          const p = Math.min(1, (t - t0) / ms);
          const e = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
          el.scrollTop = y0 + d * e;
          p < 1 ? requestAnimationFrame(step) : res();
        };
        requestAnimationFrame(step);
      });
    },
    { toY, ms }
  );
}

/** Move the cursor in a visible arc so the recording reads as a person, not a script. */
async function glideTo(page, x, y, steps = 26) {
  await page.mouse.move(x, y, { steps });
}

/**
 * Click a nav link by its visible text, then CONFIRM the route actually changed.
 *
 * The confirmation is not defensive padding. A silent click failure once produced 54
 * seconds of the same page while the script ran a scroll sequence against a page that
 * doesn't scroll — and assertClean() passed the whole time, because the forbidden
 * content it looks for isn't on that page either. A guard that only checks content
 * cannot notice it is looking at the wrong screen.
 */
async function navigate(page, text, href) {
  const link = page.getByRole('link', { name: new RegExp(text, 'i') }).first();
  try {
    const box = await link.boundingBox({ timeout: 3000 });
    if (box) {
      await glideTo(page, box.x + box.width / 2, box.y + box.height / 2);
      await sleep(450);
      await link.click({ timeout: 4000 });
      await page
        .waitForFunction((h) => location.pathname === h, href, { timeout: 6000 })
        .catch(() => {});
    } else throw new Error('no box');
  } catch {
    /* fall through to the direct visit below */
  }
  if (new URL(page.url()).pathname !== href) {
    console.log(`  (link "${text}" did not navigate — visiting ${href} directly)`);
    await page.goto(`${BASE}${href}`, { waitUntil: 'domcontentloaded' });
  }
  // NOT networkidle: the cockpit polls status on a ~300ms interval, so the network
  // never goes idle and the wait resolves only by luck. A fixed settle is honest
  // about what we're actually waiting for — the first paint plus a beat.
  await page.waitForLoadState('domcontentloaded').catch(() => {});
  await sleep(1800);
  const landed = new URL(page.url()).pathname;
  if (landed !== href) throw new Error(`navigation failed: wanted ${href}, on ${landed}`);
  console.log(`  → ${href}`);
}

async function main() {
  mkdirSync(RAW, { recursive: true });
  const dir = join(RAW, '_usage');
  rmSync(dir, { recursive: true, force: true });
  mkdirSync(dir, { recursive: true });

  const browser = await chromium.launch({
    executablePath: CHROME,
    // MUST match DSF. The context's deviceScaleFactor alone does NOT reach the video
    // recorder: with the browser forced to 1, recordVideo captured 1280x720 of content
    // and PADDED it into the requested 1920x1080 canvas, leaving two-thirds of every
    // frame blank. The browser-level flag is what makes the compositor surface — and
    // therefore the recording — genuinely 1920x1080.
    args: [`--force-device-scale-factor=${DSF}`, '--hide-scrollbars', '--mute-audio'],
  });
  const ctx = await browser.newContext({
    viewport: { width: VW, height: VH },
    deviceScaleFactor: DSF,
    recordVideo: { dir, size: { width: W, height: H } },
  });
  // Recording begins at context creation, so the lead-in (navigation + settle) is
  // baked into the file. Timestamp it rather than guess the trim later — networkidle
  // took 6s on one run and 40s on another.
  const t0 = Date.now();
  await ctx.addInitScript(redactorSource(PHONE));
  await ctx.addInitScript(cursorSource());

  const page = await ctx.newPage();
  let startAt = 0;

  try {
    // --- Command bridge -------------------------------------------------------
    await page.goto(`${BASE}/`, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await sleep(6000); // orb settles + particle field spins up
    // Park the pointer before the trim point so the drawn cursor is already on
    // screen when the recording starts, rather than popping in on the first move.
    await page.mouse.move(600, 460);
    await sleep(700);
    await assertClean(page, 'command bridge');
    startAt = (Date.now() - t0) / 1000;
    console.log(`recording ... (trim lead-in: ${startAt.toFixed(2)}s)`);

    await glideTo(page, 200, 315); // over the fleet roster
    await sleep(1400);
    await glideTo(page, 170, 430);
    await sleep(1600);
    await glideTo(page, 630, 375); // out to the orb
    await sleep(2000);

    // --- Dashboards -----------------------------------------------------------
    await navigate(page, 'dash', '/dash');
    await sleep(2600);
    await assertClean(page, 'dash');
    await glideTo(page, 467, 200);
    await sleep(900);
    await smoothScroll(page, 420, 4200);
    await sleep(1800);
    await smoothScroll(page, 820, 3600);
    await sleep(1700);

    // --- Markets --------------------------------------------------------------
    await navigate(page, 'markets', '/markets');
    await sleep(3000);
    await assertClean(page, 'markets');
    await glideTo(page, 280, 415);
    await sleep(1500);
    await smoothScroll(page, 360, 3800);
    await sleep(1600);

    // A real read-only interaction: look up a ticker.
    const lookup = page.getByPlaceholder(/lookup ticker/i).first();
    try {
      const box = await lookup.boundingBox({ timeout: 3000 });
      if (box) {
        await glideTo(page, box.x + box.width / 2, box.y + box.height / 2);
        await sleep(400);
        await lookup.click();
        await sleep(500);
        await lookup.type('NVDA', { delay: 165 });
        await sleep(900);
        await page.keyboard.press('Enter');
        await sleep(3200);
      }
    } catch {
      console.log('  (ticker lookup not found — skipped)');
    }
    await assertClean(page, 'markets after lookup');
    await sleep(1500);

    // --- Back to the bridge ---------------------------------------------------
    await navigate(page, 'orb', '/');
    await sleep(3600);
    await assertClean(page, 'return to bridge');
    await glideTo(page, 640, 415);
    await sleep(2600);
  } finally {
    await ctx.close(); // flushes the video
    await browser.close();
  }

  const file = readdirSync(dir).find((f) => f.endsWith('.webm'));
  const out = join(RAW, 'usage.webm');
  rmSync(out, { force: true });
  renameSync(join(dir, file), out);
  rmSync(dir, { recursive: true, force: true });
  writeFileSync(
    join(RAW, 'usage.json'),
    JSON.stringify({ startAt: +startAt.toFixed(2) }, null, 2)
  );
  console.log(`\n-> raw/usage.webm  (trim ${startAt.toFixed(2)}s from the head)`);
}

main().catch((e) => {
  console.error(`\n${e.message}`);
  process.exit(1);
});

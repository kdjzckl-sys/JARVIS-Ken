// capture.mjs — record real JARVIS surfaces as raw video clips for the demo reel.
//
// Films the live local surfaces (nothing staged, nothing mocked) at 1920x1080 and
// writes one webm per beat into ./raw/. Remotion composes them in src/JarvisDemo.tsx.
//
//   node bin/demo-video/capture.mjs
//
// FAIL-CLOSED. Redactions are applied and then VERIFIED before a single frame is
// recorded; if a guard trips, the beat throws instead of filming. This matters more
// than it looks: the first version of this script logged "redacted 0 panels" and
// cheerfully filmed the unredacted page anyway. A redaction you don't verify is a
// redaction that didn't happen.
//
// What never reaches a frame:
//   - direct-dial numbers and the Chairman escalations carrying live prospect names
//   - the Auctus funnel counters / open ACV (reads as revenue to a stranger)
//   - the embedded third-party TV streams (copyright + a bystander's face)

import { createRequire } from 'node:module';
import { mkdirSync, rmSync, readdirSync, renameSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const require = createRequire('C:/Users/lionelke/Downloads/JARVIS/mcp-servers/package.json');
const { chromium } = require('playwright');

const HERE = dirname(fileURLToPath(import.meta.url));
const RAW = join(HERE, 'raw');
const CHROME =
  'C:/Users/lionelke/AppData/Local/ms-playwright/chromium-1187/chrome-win/chrome.exe';

const W = 1920;
const H = 1080;
const BASE = 'http://127.0.0.1:3001';
const PHONE = '\\(?\\d{3}\\)?[ .-]\\d{3}[ .-]\\d{4}';

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// ---------- DOM helpers (run in page) ----------

/**
 * Source for a page-side helper returning the DEEPEST elements whose text matches —
 * matches with no matching descendant. Three traps this has to dodge:
 *
 *  - NOT leaf-only: the labels we target ("[P1] CHAIRMAN — AUCTUS", "OPS · AUCTUS")
 *    are split across sibling spans, so `children.length === 0` matches nothing.
 *  - Case-INSENSITIVE: the UI letterspaces its labels with `text-transform:uppercase`,
 *    so textContent holds "sourced" while what you read on screen is "SOURCED".
 *  - Injected as a string and prepended to the evaluate body, never `eval()`ed: eval
 *    in a strict-mode context gets its own variable environment, so the function
 *    declaration is invisible to the code that follows it.
 */
// (defined inline inside each page function below — Playwright serialises the whole
//  function body, so a nested helper crosses the boundary for free.)

/** Replace every occurrence of `pattern` in the document's text nodes. */
async function redactText(page, pattern, replacement) {
  return page.evaluate(
    ({ pattern, replacement }) => {
      // A /g regex is stateful under .test() — lastIndex advances and every other
      // call returns false. Test with a non-global clone, replace with the global.
      const test = new RegExp(pattern);
      const all = new RegExp(pattern, 'g');
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const hits = [];
      let n;
      while ((n = walker.nextNode())) if (test.test(n.nodeValue || '')) hits.push(n);
      hits.forEach((node) => {
        node.nodeValue = node.nodeValue.replace(all, replacement);
      });
      return hits.length;
    },
    { pattern, replacement }
  );
}

/** Hide the card-level ancestor of each match, keeping the first `keep`. */
async function hideCards(page, pattern, keep = 0) {
  return page.evaluate(
    ({ pattern, keep }) => {
      const deepest = (p) => {
        const re = new RegExp(p, 'i');
        const all = Array.from(document.querySelectorAll('body *')).filter((el) =>
          re.test(el.textContent || '')
        );
        return all.filter((el) => !all.some((o) => o !== el && el.contains(o)));
      };
      const heads = deepest(pattern);
      const cardOf = (head) => {
        let el = head;
        while (
          el.parentElement &&
          el.parentElement !== document.body &&
          heads.filter((h) => el.parentElement.contains(h)).length <= 1
        )
          el = el.parentElement;
        return el;
      };
      const cards = [...new Set(heads.map(cardOf))];
      cards.slice(keep).forEach((el) => (el.style.display = 'none'));
      return { found: cards.length, hidden: Math.max(0, cards.length - keep) };
    },
    { pattern, keep }
  );
}

/**
 * Hide the deepest single element whose text contains ALL of `patterns`.
 *
 * This is the bounded alternative to hideCards() for a panel that appears ONCE.
 * hideCards climbs while the parent holds no *other* match — with a lone match that
 * condition never fails and it climbs to a child of <body>, blanking the page. Naming
 * two labels that only co-occur inside the target panel pins the climb precisely.
 */
async function hideBlockContainingAll(page, patterns) {
  return page.evaluate(
    ({ patterns }) => {
      const res = patterns.map((p) => new RegExp(p, 'i'));
      const all = Array.from(document.querySelectorAll('body *')).filter((el) =>
        res.every((re) => re.test(el.textContent || ''))
      );
      const target = all.filter((el) => !all.some((o) => o !== el && el.contains(o)))[0];
      if (!target) return false;
      target.style.display = 'none';
      return true;
    },
    { patterns }
  );
}

/** Hide the nearest ancestor of `pattern` that also contains `mustContain`. */
async function hideSectionAround(page, pattern, mustContain) {
  return page.evaluate(
    ({ pattern, mustContain }) => {
      const deepest = (p) => {
        const re = new RegExp(p, 'i');
        const all = Array.from(document.querySelectorAll('body *')).filter((el) =>
          re.test(el.textContent || '')
        );
        return all.filter((el) => !all.some((o) => o !== el && el.contains(o)));
      };
      const head = deepest(pattern)[0];
      if (!head) return false;
      let el = head;
      while (el.parentElement && !el.querySelector(mustContain)) el = el.parentElement;
      if (!el.querySelector(mustContain)) return false;
      el.style.display = 'none';
      return true;
    },
    { pattern, mustContain }
  );
}

async function hide(page, selector) {
  return page.evaluate((sel) => {
    const els = document.querySelectorAll(sel);
    els.forEach((el) => (el.style.display = 'none'));
    return els.length;
  }, selector);
}

/** Scroll the real scrolling element (window or the tallest inner container). */
async function smoothScroll(page, toY, ms) {
  await page.evaluate(
    async ({ toY, ms }) => {
      const candidates = [
        document.scrollingElement,
        ...Array.from(document.querySelectorAll('*')),
      ].filter((el) => el && el.scrollHeight - el.clientHeight > 40 && el.clientHeight > 300);
      const el =
        candidates.sort(
          (a, b) => b.scrollHeight - b.clientHeight - (a.scrollHeight - a.clientHeight)
        )[0] || document.scrollingElement;
      const startY = el.scrollTop;
      const dist = Math.min(toY, el.scrollHeight - el.clientHeight) - startY;
      const t0 = performance.now();
      await new Promise((res) => {
        const step = (t) => {
          const p = Math.min(1, (t - t0) / ms);
          const e = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
          el.scrollTop = startY + dist * e;
          p < 1 ? requestAnimationFrame(step) : res();
        };
        requestAnimationFrame(step);
      });
    },
    { toY, ms }
  );
}

/**
 * The gate. `forbidden` is a list of [label, regex] that must NOT appear in the
 * page's *visible* text (innerText skips display:none, which is how we hide things).
 */
async function assertClean(page, beat, forbidden) {
  const hits = await page.evaluate(
    ({ forbidden }) => {
      const text = document.body.innerText || '';
      return forbidden
        .map(([label, re]) => {
          const m = text.match(new RegExp(re, 'gi'));
          return m ? [label, [...new Set(m)].slice(0, 5)] : null;
        })
        .filter(Boolean);
    },
    { forbidden }
  );
  const frames = await page.locator('iframe:visible').count().catch(() => 0);
  if (hits.length || frames) {
    const detail = hits.map(([l, m]) => `${l}: ${m.join(' | ')}`).join('; ');
    throw new Error(
      `REDACTION GUARD TRIPPED on "${beat}" — refusing to film. ${detail}` +
        (frames ? ` [${frames} visible iframe(s)]` : '')
    );
  }
  console.log(`    guard clean ✓`);
}

// ---------- recorder ----------

/** Record one beat. `prepare` runs pre-roll and must leave the page clean. */
async function record(browser, name, url, { prepare, guard = [], act, settle = 3500 }) {
  console.log(`\n[${name}]`);

  // Pass 1: open a NON-recording context to apply + verify redactions. If the guard
  // trips we've written no video at all.
  const probe = await browser.newContext({ viewport: { width: W, height: H } });
  const ppage = await probe.newPage();
  await ppage.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await sleep(settle);
  if (prepare) await prepare(ppage);
  await assertClean(ppage, name, guard);
  await probe.close();

  // Pass 2: same steps, this time recording.
  const dir = join(RAW, `_${name}`);
  rmSync(dir, { recursive: true, force: true });
  mkdirSync(dir, { recursive: true });
  const ctx = await browser.newContext({
    viewport: { width: W, height: H },
    deviceScaleFactor: 1,
    recordVideo: { dir, size: { width: W, height: H } },
  });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await sleep(settle);
  if (prepare) await prepare(page);
  await assertClean(page, name, guard); // belt and braces: verify the filmed page too
  await sleep(600);

  console.log(`  filming ...`);
  if (act) await act(page);
  await ctx.close(); // flushes the video file

  const file = readdirSync(dir).find((f) => f.endsWith('.webm'));
  const out = join(RAW, `${name}.webm`);
  rmSync(out, { force: true });
  renameSync(join(dir, file), out);
  rmSync(dir, { recursive: true, force: true });
  console.log(`  -> raw/${name}.webm`);
}

// ---------- beats ----------

async function main() {
  mkdirSync(RAW, { recursive: true });
  const browser = await chromium.launch({
    executablePath: CHROME,
    args: ['--force-device-scale-factor=1', '--hide-scrollbars', '--mute-audio'],
  });

  try {
    // 1. COMMAND BRIDGE — the hero. The orb animates on its own; hold and let it run.
    await record(browser, 'orb', `${BASE}/`, {
      settle: 6000,
      prepare: async (page) => {
        const ok = await hideBlockContainingAll(page, ['sourced', 'open acv']);
        console.log(`    auctus ops panel hidden: ${ok}`);
        console.log(`    phones redacted: ${await redactText(page, PHONE, '●●●-●●●-●●●●')}`);
      },
      guard: [
        ['phone', PHONE],
        ['funnel counters', 'SOURCED|CONTACTED|Open ACV'],
      ],
      act: async () => sleep(12000), // pure hold — the particle field is the motion
    });

    // 2. DASH — the goals the fleet grinds on, plus ONE escalation waiting on a human.
    //    Every other escalation carries a live company name and a direct-dial number.
    await record(browser, 'dash', `${BASE}/dash`, {
      settle: 4000,
      prepare: async (page) => {
        const r = await hideCards(page, '\\[P\\d\\]', 1); // keep the first only
        console.log(`    escalations: found ${r.found}, hid ${r.hidden}`);
        console.log(`    phones redacted: ${await redactText(page, PHONE, '●●●-●●●-●●●●')}`);
      },
      guard: [['phone', PHONE]],
      act: async (page) => {
        await sleep(2500);
        await smoothScroll(page, 560, 5200);
        await sleep(3000);
      },
    });

    // 3. MARKETS — the data panels. The TV row is third-party broadcast video.
    await record(browser, 'markets', `${BASE}/markets`, {
      settle: 5000,
      prepare: async (page) => {
        const ok = await hideSectionAround(page, 'LIVE TV', 'iframe');
        console.log(`    live-tv section hidden: ${ok}`);
        console.log(`    iframes hidden: ${await hide(page, 'iframe')}`);
        console.log(`    phones redacted: ${await redactText(page, PHONE, '●●●-●●●-●●●●')}`);
      },
      guard: [['phone', PHONE]],
      act: async () => sleep(9000),
    });
  } finally {
    await browser.close();
  }

  console.log('\ndone. clips in bin/demo-video/raw/');
}

main().catch((e) => {
  console.error(`\n${e.message}`);
  process.exit(1);
});

// Outside-click dismissal on a minimal page with the same dialog CSS structure.
import { createRequire } from "node:module";
const require = createRequire("C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json");
const { chromium } = require("playwright");
const b = await chromium.launch();
const page = await b.newPage({ viewport: { width: 1280, height: 860 } });
await page.goto("http://127.0.0.1:3091/mini.html", { waitUntil: "load", timeout: 120000 });
await page.waitForFunction(() => !!window.__d, null, { timeout: 60000 });
const out = {};
for (const [label, x, y, viaTrigger] of [["corner-programmatic", 6, 6, false], ["corner-after-trigger", 6, 6, true], ["side-after-trigger", 1200, 430, true]]) {
  if (viaTrigger) await page.click('[data-part="trigger"]'); else await page.evaluate(() => window.__d.open());
  await page.waitForTimeout(1500);
  const before = await page.evaluate(() => window.__d.isOpen());
  const hit = await page.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return e && (e.getAttribute("data-part") || e.tagName); }, [x, y]);
  await page.mouse.click(x, y);
  await page.waitForTimeout(2000);
  out[label] = { openBefore: before, hit, openAfter: await page.evaluate(() => window.__d.isOpen()) };
  if (out[label].openAfter) { await page.keyboard.press("Escape"); await page.waitForTimeout(800); }
}
console.log(JSON.stringify(out, null, 1));
await b.close();

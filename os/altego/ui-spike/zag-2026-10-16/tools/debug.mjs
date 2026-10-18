// Focused debug: (a) why the carry select has 1 option, (b) why an outside click
// does not dismiss. node tools/debug.mjs
import { createRequire } from "node:module";
const require = createRequire("C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json");
const { chromium } = require("playwright");
const b = await chromium.launch();
const page = await b.newPage({ viewport: { width: 1280, height: 860 } });
await page.goto("http://127.0.0.1:3091/app?demo=1", { waitUntil: "load" });
await page.waitForTimeout(1500);
await page.evaluate(() => { enterApp("brotherhood"); });
await page.waitForTimeout(1200);
await page.evaluate(() => switchBrotherhoodScreen && switchBrotherhoodScreen("roll"));
await page.waitForTimeout(500);
console.log("members", await page.evaluate(() => ({
  total: typeof HOUSE_MEMBERS !== "undefined" ? HOUSE_MEMBERS.length : "undef",
  nonSelf: typeof HOUSE_MEMBERS !== "undefined" ? HOUSE_MEMBERS.filter((m) => m.group !== 0).length : "undef",
  rollRows: document.querySelectorAll("#bh-rank-list .bh-row").length,
})));
await page.evaluate(() => {
  window.__ev = [];
  for (const t of ["pointerdown", "click"]) document.addEventListener(t, (e) => window.__ev.push(t + ":" + (e.target.getAttribute && (e.target.getAttribute("data-part") || e.target.tagName))), true);
  window.__carryDialog.setOpen(true);
});
await page.waitForTimeout(500);
console.log("after open, options", await page.evaluate(() => document.getElementById("carry-attest-who").options.length));
for (const [x, y] of [[6, 6], [640, 40], [1270, 430]]) {
  const info = await page.evaluate(([x, y]) => {
    const el = document.elementFromPoint(x, y);
    return { el: el && (el.getAttribute("data-part") || el.tagName + "." + el.className), pe: el && getComputedStyle(el).pointerEvents };
  }, [x, y]);
  await page.mouse.click(x, y);
  await page.waitForTimeout(400);
  console.log(`click ${x},${y}`, info, "open now:", await page.evaluate(() => window.__carryDialog.isOpen()), await page.evaluate(() => window.__ev.splice(0)));
  await page.evaluate(() => window.__carryDialog.setOpen(true));
  await page.waitForTimeout(300);
}
const pos = await page.evaluate(() => { const p = document.querySelector('[data-part="positioner"]'); return { style: p.getAttribute("style"), pe: getComputedStyle(p).pointerEvents, bodyPE: getComputedStyle(document.body).pointerEvents }; });
console.log("positioner", pos);
await b.close();

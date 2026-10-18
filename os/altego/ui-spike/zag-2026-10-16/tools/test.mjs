// Behaviour harness for the Zag carry-attestation dialog in the scratch copy.
//   node tools/serve.mjs 3091   (separate process)
//   node tools/test.mjs [base]
// Profiles: chromium desktop, chromium 390 phone, webkit iPhone 13, and webkit
// iPhone 13 with navigator.platform forced to "iPhone" so Zag takes its iOS
// scroll-lock branch (Playwright WebKit on Windows reports Win32 otherwise).
// What this CANNOT tell you: real WKWebView keyboard behaviour, VoiceOver /
// TalkBack reading order, or Android hardware back. Those are device checks.
import { createRequire } from "node:module";
import { writeFileSync, mkdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire("C:/Users/lionelke/Downloads/Alt.-Ego-/server/package.json");
const { chromium, webkit, devices } = require("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const EVID = path.join(root, "evidence");
mkdirSync(EVID, { recursive: true });
const BASE = process.argv[2] || "http://127.0.0.1:3091";
const GOLD = "232, 184, 75";

const profiles = [
  { name: "chromium-desktop", engine: chromium, ctx: { viewport: { width: 1280, height: 860 } } },
  { name: "chromium-390", engine: chromium, ctx: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } },
  { name: "webkit-iphone13", engine: webkit, ctx: { ...devices["iPhone 13"] } },
  { name: "webkit-iphone13-iosbranch", engine: webkit, ctx: { ...devices["iPhone 13"] }, forceIos: true },
];

const SNAP = () => {
  const c = document.querySelector('[data-zag-part="content"]');
  const t = document.querySelector('[data-zag-part="trigger"]');
  const pos = document.querySelector('[data-zag-part="positioner"]');
  const a = document.activeElement;
  const lab = c && c.getAttribute("aria-labelledby");
  const des = c && c.getAttribute("aria-describedby");
  const shell = document.getElementById("app-shell");
  const bodyKids = [...document.body.children].filter((e) => e.tagName !== "SCRIPT");
  return {
    open: !!(window.__carryDialog && window.__carryDialog.isOpen()),
    contentHidden: c ? c.hidden : null,
    contentState: c && c.getAttribute("data-state"),
    contentId: c && c.id,
    role: c && c.getAttribute("role"),
    ariaModal: c && c.getAttribute("aria-modal"),
    labelledbyText: lab ? (document.getElementById(lab) || {}).textContent : null,
    describedbyOk: des ? !!document.getElementById(des) : false,
    triggerExpanded: t && t.getAttribute("aria-expanded"),
    triggerControlsResolves: t ? !!document.getElementById(t.getAttribute("aria-controls") || "") : false,
    triggerId: t && t.id,
    positionerPE: pos && pos.style.pointerEvents,
    active: a ? (a.tagName + (a.id ? "#" + a.id : "") + (a.className && typeof a.className === "string" ? "." + a.className.split(" ")[0] : "")) : null,
    activeInside: !!(c && a && c.contains(a)),
    activeIsTrigger: a === t,
    shellAriaHidden: shell && shell.getAttribute("aria-hidden"),
    shellInert: shell ? shell.hasAttribute("inert") : null,
    bodyKidsHidden: bodyKids.filter((e) => e.getAttribute("aria-hidden") === "true").length,
    bodyKidsTotal: bodyKids.length,
    bodyStyle: document.body.getAttribute("style") || "",
    htmlStyle: document.documentElement.getAttribute("style") || "",
    scrollY: Math.round(window.scrollY),
    selectOptions: (document.getElementById("carry-attest-who") || { options: [] }).options.length,
    accent: c ? getComputedStyle(c).getPropertyValue("--w-accent-rgb").trim() : null,
    eyebrowColor: c ? getComputedStyle(c.querySelector(".modal-eyebrow")).color : null,
    btnBg: c ? getComputedStyle(c.querySelector(".btn-primary")).backgroundColor : null,
    contentVisible: c ? c.getBoundingClientRect().height > 0 : false,
  };
};

async function run(p, R) {
  const browser = await p.engine.launch();
  try { return await body(p, R, browser); } finally { await browser.close().catch(() => {}); }
}

async function body(p, R, browser) {
  const ctx = await browser.newContext(p.ctx);
  if (p.forceIos) {
    await ctx.addInitScript(() => {
      Object.defineProperty(Navigator.prototype, "platform", { get: () => "iPhone" });
      Object.defineProperty(Navigator.prototype, "maxTouchPoints", { get: () => 5 });
    });
  }
  await ctx.addInitScript(() => {
    window.__csp = [];
    document.addEventListener("securitypolicyviolation", (e) => window.__csp.push(e.violatedDirective + " " + e.blockedURI));
  });
  const page = await ctx.newPage();
  const errors = [], consoleErr = [];
  page.on("pageerror", (e) => errors.push(String(e.message)));
  page.on("console", (m) => { if (m.type() === "error") consoleErr.push(m.text().slice(0, 160)); });
  const ok = (k, v, detail) => { R.checks[k] = { pass: !!v, ...(detail !== undefined ? { detail } : {}) }; R.lastCheck = k; };
  const snap = () => page.evaluate(SNAP);
  const wait = (ms) => page.waitForTimeout(ms);

  await page.goto(BASE + "/app?demo=1", { waitUntil: "load" });
  await wait(1500);
  await page.evaluate(() => { if (typeof enterApp === "function") enterApp("brotherhood"); else switchWorld("brotherhood"); });
  await wait(1500);
  await page.evaluate(() => { if (typeof switchBrotherhoodScreen === "function") switchBrotherhoodScreen("roll"); });
  await wait(800);

  ok("module_loaded", await page.evaluate(() => !!window.__carryDialog));
  const s0 = await snap();
  R.closed = s0;
  ok("closed_hidden", s0.contentHidden === true && s0.contentState === "closed" && s0.positionerPE === "none");
  ok("closed_aria_wired", s0.role === "dialog" && s0.ariaModal === "true" && s0.labelledbyText === "Who carried you?" && s0.describedbyOk && s0.triggerExpanded === "false" && s0.triggerControlsResolves, s0);
  ok("ids_rewritten_as_documented", s0.contentId === "dialog:carry-attest:content" && s0.triggerId === "dialog:carry-attest:trigger", { content: s0.contentId, trigger: s0.triggerId });

  // Scroll so the trigger is in view; record the page offset for the lock checks.
  await page.evaluate(() => {
    const t = document.querySelector('[data-zag-part="trigger"]');
    const y = t.getBoundingClientRect().top + window.scrollY - 200;
    window.scrollTo({ top: Math.max(0, y), behavior: "instant" });
  });
  await wait(300);
  const yBefore = await page.evaluate(() => Math.round(window.scrollY));
  R.yBefore = yBefore;
  const docScrollable = await page.evaluate(() => document.scrollingElement.scrollHeight > innerHeight + 50);
  R.docScrollable = docScrollable;

  // 1. Open with a real click (tap on touch profiles).
  const trig = page.locator('[data-zag-part="trigger"]');
  if (p.ctx.hasTouch) await trig.tap(); else await trig.click();
  await wait(600);
  const s1 = await snap();
  R.open1 = s1;
  ok("open_visible", s1.open && !s1.contentHidden && s1.contentState === "open" && s1.contentVisible && s1.triggerExpanded === "true");
  ok("select_populated_via_onOpenChange", s1.selectOptions > 1, s1.selectOptions);
  ok("initial_focus_inside", s1.activeInside, s1.active);
  ok("outside_hidden_from_AT", s1.shellAriaHidden === "true" || s1.shellInert === true, { shellAriaHidden: s1.shellAriaHidden, shellInert: s1.shellInert, bodyKidsHidden: `${s1.bodyKidsHidden}/${s1.bodyKidsTotal}` });
  ok("world_accent_gold", s1.accent === GOLD && s1.eyebrowColor === `rgb(${GOLD})` && s1.btnBg === `rgb(${GOLD})`, { accent: s1.accent, eyebrow: s1.eyebrowColor, btn: s1.btnBg });
  if (p.forceIos) ok("ios_branch_body_fixed", /position:\s*fixed/.test(s1.bodyStyle) && new RegExp(`top:\\s*-${yBefore}px`).test(s1.bodyStyle), s1.bodyStyle);
  else ok("scroll_lock_style", /overflow:\s*hidden/.test(s1.bodyStyle + s1.htmlStyle), s1.bodyStyle + " | " + s1.htmlStyle);
  await page.screenshot({ path: path.join(EVID, `${p.name}-open.png`) });

  // Wheel over the dialog must not move the page behind it (desktop only; touch has no wheel).
  if (!p.ctx.hasTouch && docScrollable) {
    await page.mouse.move(20, 20);
    await page.mouse.wheel(0, 600);
    await wait(400);
    const yAfterWheel = await page.evaluate(() => Math.round(window.scrollY));
    ok("wheel_does_not_scroll_page", yAfterWheel === yBefore, { yBefore, yAfterWheel });
  }

  // 2. Focus trap: 14 Tabs forward and 6 back never leave the content.
  let escaped = 0;
  for (let i = 0; i < 14; i++) { await page.keyboard.press("Tab"); if (!(await page.evaluate(SNAP)).activeInside) escaped++; }
  for (let i = 0; i < 6; i++) { await page.keyboard.press("Shift+Tab"); if (!(await page.evaluate(SNAP)).activeInside) escaped++; }
  ok("focus_trapped", escaped === 0, { escapedPresses: escaped });

  // 3. Escape closes and returns focus to the trigger; page offset restored.
  await page.keyboard.press("Escape");
  await wait(500);
  const s2 = await snap();
  ok("escape_closes", !s2.open && s2.contentHidden === true);
  ok("escape_focus_returns_to_trigger", s2.activeIsTrigger, s2.active);
  ok("lock_released", !/overflow:\s*hidden|position:\s*fixed/.test(s2.bodyStyle + s2.htmlStyle) && s2.shellAriaHidden !== "true", { body: s2.bodyStyle, html: s2.htmlStyle, shell: s2.shellAriaHidden });
  ok("scroll_restored", Math.abs(s2.scrollY - yBefore) <= 1, { yBefore, after: s2.scrollY });

  // 4. Outside tap closes (top-left corner is positioner, not content).
  await page.evaluate(() => window.__carryDialog.setOpen(true));
  await wait(500);
  if (p.ctx.hasTouch) await page.touchscreen.tap(6, 6); else await page.mouse.click(6, 6);
  await wait(500);
  ok("outside_click_closes", !(await snap()).open);

  // 5. Cancel button closes and returns focus.
  await trig.scrollIntoViewIfNeeded();
  if (p.ctx.hasTouch) await trig.tap(); else await trig.click();
  await wait(500);
  await page.locator('[data-zag-part="closeTrigger"]').click();
  await wait(500);
  const s5 = await snap();
  ok("cancel_closes_focus_returns", !s5.open && s5.activeIsTrigger, s5.active);

  // 6. Android back path: altEgoHandleBack must close the dialog FIRST.
  await page.evaluate(() => window.__carryDialog.setOpen(true));
  await wait(500);
  const backRet = await page.evaluate(() => { const r = altEgoHandleBack(); return { r, world: document.querySelector(".world-content.active")?.dataset.world }; });
  await wait(400);
  ok("back_closes_dialog_not_screen", backRet.r === true && !(await snap()).open && backRet.world === "brotherhood", backRet);

  // 7. Full submit: floor gate, write, close, re-render, reopen shows him disabled.
  if (p.ctx.hasTouch) await trig.tap(); else await trig.click();
  await wait(500);
  const who = await page.evaluate(() => { const s = document.getElementById("carry-attest-who"); const o = [...s.options].find((x) => x.value && !x.disabled); return o && o.value; });
  await page.selectOption("#carry-attest-who", who);
  await page.locator("#carry-attest-note").click();
  await page.keyboard.type("He covered my shift on the night my father went into hospital.");
  await wait(200);
  const gateMet = await page.evaluate(() => !document.getElementById("carry-attest-submit").disabled);
  ok("gate_unlocks_at_40", gateMet);
  await page.locator("#carry-attest-submit").click();
  await wait(700);
  const after = await page.evaluate((w) => ({
    n: (state.brotherhood && state.brotherhood.attestations || []).filter((a) => a.to === w).length,
    open: window.__carryDialog.isOpen(),
    toast: (document.querySelector(".toast.show, .toast.shown, #toast") || {}).textContent || null,
  }), who);
  ok("submit_writes_and_closes", after.n === 1 && !after.open, after);
  if (p.ctx.hasTouch) await trig.tap(); else await trig.click();
  await wait(500);
  const disabled = await page.evaluate((w) => { const o = [...document.getElementById("carry-attest-who").options].find((x) => x.value === w); return o && o.disabled; }, who);
  ok("reopen_marks_attested_disabled", disabled === true);
  await page.keyboard.press("Escape");
  await wait(300);

  // 8. A legacy modal still works beside it (council modal via its own class toggle + global Escape).
  const legacy = await page.evaluate(() => {
    const m = document.getElementById("council-modal"); if (!m) return "no council-modal";
    m.classList.add("shown");
    document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
    return m.classList.contains("shown") ? "still shown" : "closed";
  });
  ok("legacy_modal_unaffected", legacy === "closed", legacy);

  R.csp = await page.evaluate(() => window.__csp);
  ok("no_csp_violation_from_vendor", !R.csp.some((v) => /vendor|zag/.test(v)), R.csp);
  R.pageErrors = errors;
  R.consoleErrors = consoleErr.filter((t) => !/404|Failed to load resource/.test(t)).slice(0, 8);
  ok("no_page_errors", errors.length === 0, errors.slice(0, 5));
  return R;
}

const only = process.argv[3];
const results = [];
for (const p of profiles.filter((x) => !only || x.name === only)) {
  const R = { profile: p.name, checks: {} };
  try { await run(p, R); } catch (e) { R.crashed = String(e && e.message || e).split("\n")[0].slice(0, 300); }
  results.push(R);
}
writeFileSync(path.join(EVID, `results${only ? "-" + only : ""}.json`), JSON.stringify(results, null, 2));
for (const r of results) {
  if (r.crashed) console.log(`\n${r.profile}: CRASHED after '${r.lastCheck}': ${r.crashed}`);
  const c = Object.entries(r.checks);
  console.log(`\n${r.profile}: ${c.filter(([, v]) => v.pass).length}/${c.length}`);
  for (const [k, v] of c) if (!v.pass) console.log("  FAIL", k, JSON.stringify(v.detail ?? ""));
}

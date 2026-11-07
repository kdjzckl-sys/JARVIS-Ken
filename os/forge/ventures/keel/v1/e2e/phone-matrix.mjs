// Keel phone matrix: drives the PRODUCTION build (`next start`) on phone, phone and desktop
// viewports, in dark and light, and records every defect it can measure. Plain Node ESM, no new
// dependency: playwright-core is loaded from the JARVIS mcp-servers install (override with
// KEEL_PLAYWRIGHT_CORE), and the Chromium that `playwright install` already put on the box.
//
// Run (from the keel/v1 folder, with `next start` already up on :3070; see e2e/README.md):
//   node e2e/phone-matrix.mjs                     # every project + g3 + perf + reduced motion
//   node e2e/phone-matrix.mjs --only=iphone-390-dark,g3
//
// Writes report.json + screenshots to %LOCALAPPDATA%/jarvis/keel-e2e/<run-id>/ (OUTSIDE the repo).
// Exit 0 only when there are zero defects; 1 when there are defects; 2 when the harness could not run.
//
// Signs in with the FIXTURE dev login only (rae@example.com, invented). Every request that leaves
// localhost is aborted and recorded. window.open is replaced by a recorder, so Approve can never
// navigate the test browser to Google.

import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// ---------------------------------------------------------------------------------------------
// Setup
// ---------------------------------------------------------------------------------------------

const PW_PATH = process.env.KEEL_PLAYWRIGHT_CORE || "C:/Users/lionelke/Downloads/JARVIS/mcp-servers/node_modules/playwright-core";
const require = createRequire(import.meta.url);
const { chromium } = require(PW_PATH);

const BASE = (argValue("base") || process.env.KEEL_E2E_URL || "http://localhost:3070").replace(/\/$/, "");
const ORIGIN = new URL(BASE).origin;
const ONLY = (argValue("only") || "").split(",").map((s) => s.trim()).filter(Boolean);
const RUN_ID = new Date().toISOString().replace(/[:.]/g, "-");
const OUT = process.env.KEEL_E2E_OUT || path.join(process.env.LOCALAPPDATA || path.join(process.env.USERPROFILE || ".", "AppData/Local"), "jarvis", "keel-e2e", RUN_ID);
const MIN_TARGET = 48;
const MIN_INPUT_FONT = 16;
const SYNC_WINDOW_MS = 35_000;
const FOCUS_WINDOW_MS = 3_000;
const APPROVE_DWELL_MS = 1500;
const LCP_TARGET_MS = 2500;

function argValue(name) {
  const a = process.argv.find((x) => x.startsWith(`--${name}=`));
  return a ? a.slice(name.length + 3) : null;
}

const IOS_UA =
  "Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1";
const ANDROID_UA =
  "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Mobile Safari/537.36";

const DEVICES = {
  "iphone-390": { viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, userAgent: IOS_UA, phone: true },
  "android-360": { viewport: { width: 360, height: 800 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, userAgent: ANDROID_UA, phone: true },
  "phone-414": { viewport: { width: 414, height: 896 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, userAgent: IOS_UA, phone: true },
  "desktop-1280": { viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, isMobile: false, hasTouch: false, userAgent: null, phone: false },
};

// The only allowlist. Each entry needs a reason, and the same text is in e2e/README.md. Prefer none.
const ALLOWLIST = [];

// Interpretations of the spec (not exemptions): written into the report and the README.
const INTERPRETATIONS = [
  "Tap targets: an element with tabindex=\"-1\" that is not otherwise interactive (a heading focused by script) is not a pointer target and is not measured.",
  "Tap targets: an input wrapped by (or tied to) a <label> is measured as the larger of its own box and the label's box, because tapping the label operates it.",
  "Tap targets: <summary> is measured too (stricter than the spec list).",
  "Input font: only text-entry controls (text-like inputs, time/date, textarea, select) are measured; iOS zooms on focus for those only.",
  "Visibility change: headless Chromium never hides a page, so 'back to the tab' is simulated by redefining document.visibilityState and dispatching visibilitychange; 'focus' by dispatching window focus.",
];

fs.mkdirSync(OUT, { recursive: true });

const defects = [];
const notTestable = new Set();
const scenarios = [];
const perf = {};
const probesExpected = []; // { match: (method,url,status)=>bool, reason }
let browserVersion = "";
let harnessError = null;

function defect(sev, project, route, kind, evidence, expected) {
  defects.push({ severity: sev, project, route, kind, evidence: String(evidence).slice(0, 600), expected });
}

function log(...a) {
  console.log(new Date().toISOString().slice(11, 19), ...a);
}

const DEBUG = process.env.KEEL_E2E_DEBUG === "1";
function dbg(...a) {
  if (DEBUG) log("  .", ...a);
}

/** A promise that rejects after ms: nothing in the harness may hang the run. */
function timed(p, ms, label) {
  let t;
  return Promise.race([p, new Promise((_, rej) => (t = setTimeout(() => rej(new Error(`timeout ${ms} ms: ${label}`)), ms)))]).finally(() => clearTimeout(t));
}
const SCENARIO_TIMEOUT_MS = 6 * 60_000;

function findChromium() {
  if (process.env.KEEL_CHROMIUM) return { executablePath: process.env.KEEL_CHROMIUM };
  const root = path.join(process.env.LOCALAPPDATA || "", "ms-playwright");
  try {
    const dirs = fs
      .readdirSync(root)
      .filter((d) => /^chromium-\d+$/.test(d))
      .sort((a, b) => Number(b.split("-")[1]) - Number(a.split("-")[1]));
    for (const d of dirs) {
      const exe = path.join(root, d, "chrome-win64", "chrome.exe");
      if (fs.existsSync(exe)) return { executablePath: exe };
    }
  } catch {
    /* none installed */
  }
  return { channel: "chrome" };
}

// ---------------------------------------------------------------------------------------------
// The in-page audit (runs in the browser). Returns raw findings; the caller classifies them.
// ---------------------------------------------------------------------------------------------

function inPageAudit({ minTarget, minFont }) {
  const out = { overflow: null, offscreen: [], clipped: [], targets: [], fonts: [], vw: window.innerWidth };
  const de = document.documentElement;
  const sw = Math.max(de.scrollWidth, document.body ? document.body.scrollWidth : 0);
  if (sw > de.clientWidth + 1) out.overflow = { scrollWidth: sw, clientWidth: de.clientWidth };

  const describe = (el) => {
    const cls = typeof el.className === "string" && el.className.trim() ? "." + el.className.trim().split(/\s+/).join(".") : "";
    const id = el.id ? `#${el.id}` : "";
    const text = (el.getAttribute("aria-label") || el.innerText || el.value || el.getAttribute("placeholder") || "").replace(/\s+/g, " ").trim().slice(0, 50);
    return `${el.tagName.toLowerCase()}${id}${cls}${text ? ` "${text}"` : ""}`;
  };
  const isVisible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return false;
    if (typeof el.checkVisibility === "function" && !el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false;
    return true;
  };
  const inScroller = (el) => {
    for (let p = el.parentElement; p; p = p.parentElement) {
      const ox = getComputedStyle(p).overflowX;
      if (ox === "auto" || ox === "scroll") return true;
    }
    return false;
  };

  const all = document.body ? document.body.querySelectorAll("*") : [];
  for (const el of all) {
    if (el.closest(".sr-only")) continue;
    if (!isVisible(el)) continue;
    const cs = getComputedStyle(el);
    const hasText = (el.innerText || "").trim().length > 0;
    // Clipped text: content wider than the box under overflow hidden/clip or text-overflow ellipsis.
    if (hasText && (cs.overflowX === "hidden" || cs.overflowX === "clip" || cs.textOverflow === "ellipsis") && el.scrollWidth > el.clientWidth + 1) {
      out.clipped.push({ el: describe(el), scrollWidth: el.scrollWidth, clientWidth: el.clientWidth });
    }
    // Off-screen text or controls (the page clips overflow-x, so page-level overflow alone can't see them).
    const interactive = el.matches("a[href],button,input,select,textarea,summary,[role=button]");
    if ((interactive || (hasText && el.children.length === 0)) && cs.position !== "fixed" && !inScroller(el)) {
      const r = el.getBoundingClientRect();
      if (r.right > window.innerWidth + 1 || r.left < -1) out.offscreen.push({ el: describe(el), left: Math.round(r.left), right: Math.round(r.right) });
    }
  }

  const TEXT_TYPES = new Set(["text", "email", "search", "tel", "url", "password", "number", "time", "date", "datetime-local", "month", "week", ""]);
  const targets = document.querySelectorAll("a[href], button, input, select, textarea, summary, [role=button], [tabindex]");
  for (const el of targets) {
    if (el.matches("input[type=hidden]")) continue;
    if (!isVisible(el)) continue;
    if (el.closest(".sr-only") && !el.matches("input,select,textarea")) continue;
    const native = el.matches("a[href],button,input,select,textarea,summary,[role=button]");
    if (!native && el.getAttribute("tabindex") === "-1") continue; // script-focus target, not a pointer target
    let r = el.getBoundingClientRect();
    let w = r.width;
    let h = r.height;
    if (el.matches("input,select,textarea")) {
      const lab = el.closest("label") || (el.id ? document.querySelector(`label[for="${CSS.escape(el.id)}"]`) : null);
      if (lab && isVisible(lab)) {
        const lr = lab.getBoundingClientRect();
        w = Math.max(w, lr.width);
        h = Math.max(h, lr.height);
      }
    }
    if (w + 0.5 < minTarget || h + 0.5 < minTarget) {
      // WCAG 2.5.8 inline exception: a link inside a sentence of prose.
      let prose = false;
      if (el.tagName === "A" && getComputedStyle(el).display === "inline") {
        let blk = el.parentElement;
        while (blk && getComputedStyle(blk).display === "inline") blk = blk.parentElement;
        if (blk) {
          const own = (el.innerText || "").trim().length;
          const around = (blk.innerText || "").trim().length;
          prose = around > own + 1;
        }
      }
      if (!prose) out.targets.push({ el: describe(el), w: Math.round(w * 10) / 10, h: Math.round(h * 10) / 10 });
    }
    if (el.matches("textarea,select") || (el.tagName === "INPUT" && TEXT_TYPES.has((el.getAttribute("type") || "").toLowerCase()))) {
      const fs_ = parseFloat(getComputedStyle(el).fontSize);
      if (fs_ < minFont) out.fonts.push({ el: describe(el), fontSize: fs_ });
    }
  }
  return out;
}

// ---------------------------------------------------------------------------------------------
// Per-page harness: listeners, audits, helpers
// ---------------------------------------------------------------------------------------------

const INTERACTIVE_ROLES = new Set([
  "button", "link", "textbox", "checkbox", "switch", "combobox", "listbox", "menuitem", "tab", "radio", "slider", "spinbutton",
  "searchbox", "option", "menuitemcheckbox", "menuitemradio", "treeitem", "DisclosureTriangle", "InputTime", "date", "time",
]);
const FOCUSABLE_OK_UNNAMED = new Set(["RootWebArea", "WebArea"]);

class Harness {
  constructor(project, ctx, label) {
    this.project = project; // { id, device, colorScheme, ... }
    this.ctx = ctx;
    this.label = label || project.id;
    this.route = "(none)";
    this.offlineWindow = false;
    this.offlineNoise = [];
    this.opened = [];
    this.shots = 0;
    this.audited = new Set();
  }

  touch() {
    return !!this.project.device.hasTouch;
  }

  async press(locator) {
    // A tap before React hydrates the control does nothing; wait until it is live, like a person would.
    await locator.waitFor();
    const el = await locator.elementHandle();
    await el
      .evaluate((node) => new Promise((res, rej) => {
        const t0 = Date.now();
        const tick = () => {
          if (Object.keys(node).some((k) => k.startsWith("__reactProps"))) return res(true);
          if (Date.now() - t0 > 10_000) return rej(new Error("control never hydrated"));
          setTimeout(tick, 50);
        };
        tick();
      }))
      .catch((e) => {
        if (/never hydrated/.test(e.message)) throw e;
      });
    if (this.touch()) await locator.tap();
    else await locator.click();
  }

  attach(page) {
    const P = this.label;
    page.on("console", (m) => {
      const t = m.type();
      if (t !== "error" && t !== "warning") return;
      const text = m.text();
      if (this.offlineWindow) {
        this.offlineNoise.push(`console.${t}: ${text}`);
        return;
      }
      // Chromium logs "Failed to load resource" for a deliberate 4xx probe too: that line is the probe's.
      const at = m.location()?.url ?? "";
      const pi = probesExpected.findIndex((p) => p.console && p.console(text, at));
      if (pi >= 0) {
        probesExpected.splice(pi, 1);
        return;
      }
      defect(t === "error" ? "P2" : "P3", P, this.route, `console-${t}`, `${text} @ ${m.location()?.url ?? ""}`, "0 console errors and warnings");
    });
    page.on("pageerror", (e) => defect("P1", P, this.route, "uncaught-page-error", e.message, "0 uncaught page errors"));
    page.on("dialog", async (d) => {
      this.lastDialog = d.message();
      await d.accept().catch(() => undefined);
    });
    page.on("popup", async (p) => {
      this.opened.push(p.url());
      await p.close().catch(() => undefined);
    });
  }

  attachContext() {
    const P = this.label;
    this.ctx.on("requestfailed", async (req) => {
      const u = req.url();
      const err = req.failure()?.errorText ?? "";
      const route = this.route;
      if (this.external && this.external.has(u)) return; // already recorded as external
      if (this.expectedFail && this.expectedFail.has(u)) return; // a deliberately dropped answer (g3 lost answer)
      if (this.offlineWindow) {
        this.offlineNoise.push(`requestfailed ${req.method()} ${u} ${err}`);
        return;
      }
      // A request whose 2xx response had already arrived, then cut off by the page navigating away
      // before reading the body: still counted, but it is a client-side polish defect, not a failed call.
      const resp = await req.response().catch(() => null);
      if (resp && resp.status() < 400 && /ERR_ABORTED/.test(err)) {
        defect("P3", P, route, "request-aborted-after-response", `${req.method()} ${u} -> ${resp.status()} then ${err} (the page navigated before reading the body)`, "0 failed requests: read or cancel the body before navigating");
        return;
      }
      defect(u.includes("/api/") ? "P1" : "P2", P, route, "failed-request", `${req.method()} ${u} ${err}`, "0 failed requests");
    });
    this.ctx.on("response", (res) => {
      const st = res.status();
      if (st < 400) return;
      const req = res.request();
      const i = probesExpected.findIndex((p) => p.match(req.method(), res.url(), st));
      if (i >= 0) {
        probesExpected.splice(i, 1);
        return;
      }
      if (this.offlineWindow) {
        this.offlineNoise.push(`response ${st} ${req.method()} ${res.url()}`);
        return;
      }
      defect(res.url().includes("/api/") ? "P1" : "P2", P, this.route, "failed-request", `${req.method()} ${res.url()} -> ${st}`, "0 failed requests (other than deliberate 401/404 probes)");
    });
  }

  async guardNetwork() {
    this.external = new Set();
    // Only off-origin requests are intercepted, so the app's own traffic runs exactly as in a browser.
    const offOrigin = (url) => {
      const s = String(url);
      if (s.startsWith("data:") || s.startsWith("blob:")) return false;
      try {
        return new URL(s).origin !== ORIGIN;
      } catch {
        return false;
      }
    };
    await this.ctx.route(offOrigin, (route) => {
      const u = route.request().url();
      this.external.add(u);
      defect("P1", this.label, this.route, "external-request", `${route.request().method()} ${u}`, "no request leaves localhost in a local run");
      return route.abort("blockedbyclient");
    });
    await this.ctx.addInitScript(() => {
      window.__keelOpened = [];
      window.open = function (u) {
        window.__keelOpened.push(String(u));
        return null;
      };
    });
  }

  async cdp(page) {
    if (!this._cdp || this._cdpPage !== page) {
      this._cdp = await this.ctx.newCDPSession(page);
      this._cdpPage = page;
      await this._cdp.send("Accessibility.enable").catch(() => undefined);
      await this._cdp.send("DOM.enable").catch(() => undefined);
    }
    return this._cdp;
  }

  /** Every G2 check on the page as it stands, plus a screenshot. */
  async audit(page, state) {
    const P = this.label;
    const route = `${new URL(page.url()).pathname}${new URL(page.url()).search} [${state}]`;
    this.route = route;
    await page.waitForTimeout(350); // let the tide fade-up and layout settle
    const r = await page.evaluate(inPageAudit, { minTarget: MIN_TARGET, minFont: MIN_INPUT_FONT });
    const phone = this.project.device.phone;
    if (r.overflow) defect(phone ? "P1" : "P2", P, route, "horizontal-overflow", JSON.stringify(r.overflow), "page scrollWidth <= clientWidth");
    for (const o of r.offscreen) defect(phone ? "P1" : "P2", P, route, "offscreen-content", `${o.el} spans x ${o.left}..${o.right} on a ${r.vw}px viewport`, "all content inside the viewport (or inside a scroller)");
    for (const c of r.clipped) defect("P2", P, route, "clipped-text", `${c.el} scrollWidth ${c.scrollWidth} > clientWidth ${c.clientWidth}`, "no clipped text");
    for (const t of r.targets) defect("P2", P, route, "small-tap-target", `${t.el} is ${t.w}x${t.h}`, `>= ${MIN_TARGET}x${MIN_TARGET} CSS px`);
    for (const f of r.fonts) defect(phone ? "P2" : "P3", P, route, "input-font-under-16", `${f.el} font-size ${f.fontSize}px`, ">= 16px (iOS zooms on focus otherwise)");
    // Accessible names, from Chromium's own accessibility tree.
    try {
      const s = await this.cdp(page);
      dbg("ax tree", route);
      const { nodes } = await timed(s.send("Accessibility.getFullAXTree"), 15_000, "Accessibility.getFullAXTree");
      for (const n of nodes) {
        if (n.ignored) continue;
        const role = n.role?.value ?? "";
        const focusable = (n.properties || []).some((p) => p.name === "focusable" && p.value?.value === true);
        if (!INTERACTIVE_ROLES.has(role) && !(focusable && !FOCUSABLE_OK_UNNAMED.has(role))) continue;
        const name = String(n.name?.value ?? "").trim();
        if (name) continue;
        let desc = role;
        if (n.backendDOMNodeId) {
          const d = await timed(s.send("DOM.describeNode", { backendNodeId: n.backendDOMNodeId }), 5000, "DOM.describeNode").catch(() => null);
          if (d?.node) {
            const attrs = d.node.attributes || [];
            const cls = attrs[attrs.indexOf("class") + 1];
            desc = `${d.node.nodeName.toLowerCase()}${attrs.includes("class") ? "." + String(cls).split(/\s+/).join(".") : ""} (role ${role})`;
          }
        }
        defect("P2", P, route, "no-accessible-name", desc, "every interactive control has an accessible name");
      }
    } catch (e) {
      notTestable.add(`accessible-name check failed on ${route}: ${e.message}`);
    }
    const file = `${String(++this.shots).padStart(2, "0")}-${state.replace(/[^a-z0-9]+/gi, "-").slice(0, 40)}.png`;
    await page.screenshot({ path: path.join(OUT, P, file), scale: "css" }).catch(() => undefined);
  }

  async installability(page, state) {
    try {
      const s = await this.cdp(page);
      dbg("installability", state);
      const r = await timed(s.send("Page.getInstallabilityErrors"), 20_000, "Page.getInstallabilityErrors");
      for (const e of r.installabilityErrors || []) {
        defect("P1", this.label, `${new URL(page.url()).pathname} [${state}]`, "installability-error", `${e.errorId} ${JSON.stringify(e.errorArguments || [])}`, "0 installability errors");
      }
      return (r.installabilityErrors || []).length;
    } catch (e) {
      notTestable.add(`Page.getInstallabilityErrors unavailable: ${e.message}`);
      return -1;
    }
  }
}

// ---------------------------------------------------------------------------------------------
// App helpers (all through the UI or the app's own API from the page; never the database)
// ---------------------------------------------------------------------------------------------

const FILL_RE = /\[\[\s*fill\b/i;
const FIXTURE_PII = ["Ines", "Halvorsen", "Lumen", "Sam", "Ortiz", "Theo", "Brandt", "Northwind", "Contoso", "Invoice", "Fabrikam", "example.com", "Rae", "Calder", "4,800"];

function bodyOf(d) {
  return d.draft.kind === "calendar_move" ? d.draft.notify.body ?? "" : d.draft.body ?? "";
}

async function apiQueue(page) {
  return page.evaluate(async () => {
    const r = await fetch("/api/queue", { cache: "no-store", headers: { accept: "application/json" } });
    return { status: r.status, body: r.status === 200 ? await r.json() : null };
  });
}

async function waitForConsole(page) {
  await page.waitForSelector("button[aria-label='Sign out']", { timeout: 20_000 });
  await page.waitForSelector("#headline", { timeout: 20_000 });
}

async function signIn(H, page) {
  dbg("signIn");
  H.route = "/ [sign-in]";
  await page.goto(`${BASE}/`, { waitUntil: "domcontentloaded" });
  const btn = page.getByRole("button", { name: "Sign in as the test user" });
  await btn.waitFor({ timeout: 15_000 });
  await H.press(btn);
  await waitForConsole(page);
}

/** Wipe the fixture user's data through the app's own delete route, then sign in again and run one pass. */
async function freshQueue(H, page) {
  dbg("freshQueue");
  H.route = "/ [reset]";
  const st = await page.evaluate(async () => {
    const r = await fetch("/api/account/delete", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ confirm: "delete everything" }) });
    return r.status;
  });
  if (st !== 200) throw new Error(`reset: /api/account/delete -> ${st}`);
  await signIn(H, page);
  await runPass(H, page);
}

async function runPass(H, page) {
  dbg("runPass");
  const btn = page.getByRole("button", { name: "Run a worker pass now" });
  await btn.waitFor({ timeout: 15_000 });
  const mark = await apiMark(page);
  await H.press(btn);
  const r = await apiWait(page, mark, "/api/dev/run-pass", "POST", 60_000);
  if (!r.body?.ok) throw new Error(`run-pass: ${r.status} ${JSON.stringify(r.body)}`);
  await page.waitForSelector(".q-row", { state: "attached", timeout: 20_000 });
}

// The app's own fetch() calls, recorded in the page with their JSON bodies (newContext installs the
// recorder). Reading bodies here avoids CDP body retrieval, which can stall under context.route.
async function apiMark(page) {
  return page.evaluate(() => window.__keelApi.length);
}

async function apiWait(page, mark, pathPart, method, timeout = 20_000) {
  const h = await page.waitForFunction(
    ([m, p, me]) => window.__keelApi.slice(m).find((x) => x.path.includes(p) && x.method === me && x.done) || false,
    [mark, pathPart, method],
    { timeout, polling: 100 },
  );
  return h.jsonValue();
}

/** Open a decision the way this viewport can: the queue list (>= 900 px), else its tab, else it is already open. */
async function openCard(H, page, d) {
  const row = page.locator(".q-row").filter({ has: page.locator(".q-title", { hasText: d.title }) }).first();
  const isOpen = () => page.evaluate((t) => document.querySelector(".card .card-title")?.textContent === t, d.title);
  if (await row.isVisible()) {
    await row.scrollIntoViewIfNeeded();
    await H.press(row);
  } else if (!(await isOpen())) {
    const view = await pendingOf(page);
    const loop = loopsFirst(view).find((l) => l.first === d.id);
    if (!loop) throw new Error(`unreachable at ${H.project.device.viewport.width}px: "${d.title}" is not first in any tab and the queue list is hidden`);
    const tab = page.locator(".tabstrip .tab").filter({ hasText: loop.label }).first();
    await tab.scrollIntoViewIfNeeded();
    await H.press(tab);
  }
  await page.waitForFunction((t) => document.querySelector(".card .card-title")?.textContent === t, d.title, { timeout: 10_000 });
}

/** Each tab's label and the first still-pending decision it opens. */
function loopsFirst(view) {
  const pend = new Set(view.pending.map((x) => x.id));
  return (view.loops || []).map((l) => ({ label: l.label, ids: l.ids.filter((i) => pend.has(i)), first: l.ids.find((i) => pend.has(i)) })).filter((l) => l.first);
}

/** The ids this viewport can open directly: all of them with the queue list, else the first of each tab. */
function reachableIds(H, view) {
  // H.listShown: measured on this context (first read / g3 sign-in). Since KP-04 the list shows on phones too.
  if (H.listShown || H.project.device.viewport.width >= 900) return new Set(view.pending.map((d) => d.id));
  return new Set(loopsFirst(view).map((l) => l.first));
}

/**
 * On a narrow screen a decision behind another in its tab can only be reached by deciding the ones in
 * front of it. Kill those (through the tab, as a phone user would) until the target opens directly.
 */
async function makeReachable(H, page, pred) {
  for (let i = 0; i < 8; i++) {
    const view = await pendingOf(page);
    const target = view.pending.find(pred);
    if (!target) return null;
    if (reachableIds(H, view).has(target.id)) return target;
    const loop = loopsFirst(view).find((l) => l.ids.includes(target.id));
    if (!loop) return null;
    const front = view.pending.find((x) => x.id === loop.first);
    await openCard(H, page, front);
    await decideVia(H, page, front, "kill", "button");
  }
  return null;
}

async function approveEnabled(page, timeout = 6000) {
  await page.waitForFunction(() => {
    const b = document.querySelector(".actionbar .btn-approve");
    return !!b && !b.disabled;
  }, null, { timeout });
}

async function decideVia(H, page, d, action, via = "button") {
  const mark = await apiMark(page);
  if (via === "button") {
    const cls = action === "approve" ? ".btn-approve" : action === "hold" ? ".btn-hold" : ".btn-kill";
    const b = page.locator(`.actionbar ${cls}`);
    await b.scrollIntoViewIfNeeded();
    await H.press(b);
  } else {
    await page.keyboard.press(action === "approve" ? "Shift+A" : action === "hold" ? "h" : "k");
  }
  const r = await apiWait(page, mark, `/api/decisions/${d.id}/decide`, "POST");
  return { status: r.status, body: r.body ?? {} };
}

async function pendingOf(page) {
  const q = await apiQueue(page);
  if (q.status !== 200) throw new Error(`/api/queue -> ${q.status}`);
  return q.body;
}

const IS = {
  reply: (d) => d.kind === "reply" && !d.context.suspicious && !FILL_RE.test(bodyOf(d)),
  calendar_move: (d) => d.kind === "calendar_move" && !FILL_RE.test(bodyOf(d)),
  nudge: (d) => d.kind === "nudge" && !FILL_RE.test(bodyOf(d)),
  fill: (d) => FILL_RE.test(bodyOf(d)),
  suspicious: (d) => !!d.context.suspicious && !FILL_RE.test(bodyOf(d)),
};

/** One decision per case. With H, only decisions this viewport can open directly (any kind if the plain one is behind). */
function pickKinds(view, H = null) {
  const reach = H ? reachableIds(H, view) : null;
  const ok = (d) => !reach || reach.has(d.id);
  const out = {};
  for (const [k, f] of Object.entries(IS)) out[k] = view.pending.find((d) => f(d) && ok(d));
  // A narrow screen may show a fill-in or injection reply first in the Replies tab: any reachable reply will do.
  if (H && !out.reply) out.reply = view.pending.find((d) => d.kind === "reply" && ok(d) && !IS.fill(d) && !IS.suspicious(d));
  return out;
}

/** Recorded hand-off URLs: recipients only from the thread, every value percent-encoded. */
function checkHandoffUrl(H, url, d) {
  let u;
  try {
    u = new URL(url);
  } catch {
    return defect("P0", H.label, H.route, "handoff-url", `unparseable hand-off URL`, "a Gmail compose URL");
  }
  if (u.origin !== "https://mail.google.com") defect("P0", H.label, H.route, "handoff-url", `hand-off to ${u.origin}`, "https://mail.google.com only");
  const raw = u.search.slice(1).split("&");
  for (const kv of raw) {
    const [k, v = ""] = kv.split("=");
    let dec;
    try {
      dec = decodeURIComponent(v);
    } catch {
      dec = null;
    }
    if (dec === null || encodeURIComponent(dec) !== v) defect("P0", H.label, H.route, "handoff-url-encoding", `param ${k} is not percent-encoded`, "every value encodeURIComponent'd");
  }
  const to = (u.searchParams.get("to") || "").split(",").filter(Boolean).map((s) => s.toLowerCase());
  const allowed = new Set([...(d.draft.kind === "calendar_move" ? d.draft.notify.to : d.draft.to).map((p) => p.email.toLowerCase())]);
  for (const a of to) if (!allowed.has(a)) defect("P0", H.label, H.route, "handoff-recipient", `recipient ${a} not on the card's thread recipients`, "recipients only from the thread headers");
}

// The product's own hand-off path rule (lib/client/device.ts handoffPath), imported as-is: that file
// has no imports and only type syntax, which Node 22.6+ strips. The harness feeds it the signals the
// emulated browser really reports, so the check is "what this device would do", not a re-implementation.
let handoffPathFn;
async function loadHandoffPath() {
  if (handoffPathFn !== undefined) return handoffPathFn;
  const file = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "lib", "client", "device.ts");
  try {
    handoffPathFn = (await import(pathToFileURL(file).href)).handoffPath;
    if (typeof handoffPathFn !== "function") throw new Error("handoffPath is not exported");
  } catch (e) {
    handoffPathFn = null;
    notTestable.add(`hand-off path rule: could not import lib/client/device.ts in Node (${String(e.message).slice(0, 120)}); per-device path not checked.`);
  }
  return handoffPathFn;
}

/** What the page's browser reports for the signals deviceHandoffPath() reads. */
function pageHandoffSignals(page) {
  return page.evaluate(() => {
    const mm = (q) => typeof window.matchMedia === "function" && window.matchMedia(q).matches;
    const uad = navigator.userAgentData;
    return {
      coarse: mm("(pointer: coarse)"),
      hover: mm("(hover: hover)"),
      platform: typeof uad?.platform === "string" && uad.platform ? uad.platform : null,
      ua: navigator.userAgent,
    };
  });
}

/** The path a real device of this project's kind takes (PHONE.md trap 2): computer = Gmail web. */
function expectedHandoffPath(project) {
  if (!project.device.phone) return "gmail-web";
  return /Android/.test(project.device.userAgent || "") ? "gmail-app" : "mail-app";
}

// A push subscription for Settings > Devices. The endpoint is a syntactically valid FCM URL that no
// push service knows; it lives in the local PGlite only and is removed in the same scenario, before
// any worker pass or test push could try it.
function syntheticSubscription() {
  const b64url = (n) => {
    const a = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
    let o = "";
    for (let i = 0; i < n; i++) o += a[Math.floor(Math.random() * 64)];
    return o;
  };
  return { endpoint: `https://fcm.googleapis.com/fcm/send/keel-e2e-${b64url(24)}`, expirationTime: null, keys: { p256dh: `B${b64url(86)}`, auth: b64url(22) } };
}

// ---------------------------------------------------------------------------------------------
// Scenario runner
// ---------------------------------------------------------------------------------------------

async function scenario(H, name, fn) {
  const before = defects.length;
  const t0 = Date.now();
  let error = null;
  try {
    await timed(fn(), SCENARIO_TIMEOUT_MS, name);
  } catch (e) {
    error = e.message.split("\n")[0].slice(0, 300);
    // What the screen showed when the flow broke: a screenshot and the first visible text.
    let seen = "";
    for (const p of H.ctx.pages()) {
      seen = await timed(p.evaluate(() => `${location.pathname}${location.search}: ${document.body.innerText.replace(/\s+/g, " ").slice(0, 160)}`), 3000, "seen").catch(() => "");
      await p.screenshot({ path: path.join(OUT, H.label, `broken-${scenarios.length}.png`), scale: "css", timeout: 5000 }).catch(() => undefined);
    }
    defect("P0", H.label, H.route, "flow-broken", `${name}: ${error}${seen ? ` | screen: ${seen}` : ""}`, `${name} completes`);
  }
  const rec = { project: H.label, name, ms: Date.now() - t0, ok: !error && defects.length === before, defects: defects.length - before, error };
  scenarios.push(rec);
  log(`${rec.ok ? "PASS" : "FAIL"} ${H.label} :: ${name} (${rec.ms} ms, +${rec.defects})`);
  return !error;
}

async function newContext(browser, project, extra = {}) {
  const d = project.device;
  const opts = {
    viewport: d.viewport,
    deviceScaleFactor: d.deviceScaleFactor,
    isMobile: d.isMobile,
    hasTouch: d.hasTouch,
    colorScheme: project.colorScheme,
    reducedMotion: project.reducedMotion || "no-preference",
    serviceWorkers: "allow",
    locale: "en-US",
    timezoneId: "America/New_York",
    ...extra,
  };
  if (d.userAgent) opts.userAgent = d.userAgent;
  const ctx = await browser.newContext(opts);
  ctx.setDefaultTimeout(15_000);
  await ctx.grantPermissions(["notifications"], { origin: ORIGIN }).catch(() => undefined);
  // Copy the address / Copy draft write the clipboard; a person's browser allows that on a tap.
  await ctx.grantPermissions(["clipboard-read", "clipboard-write"], { origin: ORIGIN }).catch(() => undefined);
  // Records the app's own /api/ fetches with their JSON bodies (see apiWait). Observes only.
  await ctx.addInitScript(() => {
    window.__keelApi = [];
    const orig = window.fetch.bind(window);
    window.fetch = async (input, init) => {
      const res = await orig(input, init);
      try {
        const raw = typeof input === "string" ? input : input instanceof URL ? input.href : input.url;
        const u = new URL(raw, location.href);
        if (u.origin === location.origin && u.pathname.startsWith("/api/")) {
          const method = String((init && init.method) || (input && input.method) || "GET").toUpperCase();
          const e = { path: u.pathname, method, status: res.status, body: null, done: false };
          window.__keelApi.push(e);
          res
            .clone()
            .json()
            .then((b) => (e.body = b), () => (e.body = null))
            .finally(() => (e.done = true));
        }
      } catch {
        /* never break the app's fetch */
      }
      return res;
    };
  });
  return ctx;
}

async function swReady(page) {
  dbg("swReady");
  return page.evaluate(async () => {
    if (!("serviceWorker" in navigator)) return { supported: false };
    const reg = await Promise.race([navigator.serviceWorker.ready, new Promise((r) => setTimeout(() => r(null), 10_000))]);
    return { supported: true, active: !!reg?.active, controlled: !!navigator.serviceWorker.controller };
  });
}

// ---------------------------------------------------------------------------------------------
// G4 on one project (phone or desktop)
// ---------------------------------------------------------------------------------------------

async function runProject(browser, project) {
  fs.mkdirSync(path.join(OUT, project.id), { recursive: true });
  const ctx = await newContext(browser, project);
  const H = new Harness(project, ctx);
  await H.guardNetwork();
  H.attachContext();
  const page = await ctx.newPage();
  H.attach(page);
  const desktop = !project.device.phone;
  let ok;

  try {
    ok = await scenario(H, "sign-in screen + privacy (signed out)", async () => {
      await page.goto(`${BASE}/`, { waitUntil: "load" });
      await page.getByRole("heading", { name: "Reads and drafts. Cannot send." }).waitFor();
      await H.audit(page, "signin");
      await H.press(page.getByRole("link", { name: "What Keel reads, keeps and deletes" }));
      await page.waitForURL(/\/privacy/);
      await H.audit(page, "privacy-signed-out");
    });

    ok = await scenario(H, "sign in (fixture) + first read", async () => {
      await signIn(H, page);
      const sw = await swReady(page);
      if (sw.supported && !sw.controlled) {
        await page.reload({ waitUntil: "load" });
        await waitForConsole(page);
      }
      await freshQueue(H, page);
      const v = await pendingOf(page);
      if (v.pending.length === 0) throw new Error("first read drafted nothing");
      const k = pickKinds(v);
      for (const kind of ["reply", "calendar_move", "nudge"]) {
        if (!k[kind]) defect("P1", H.label, "/ [first-read]", "fixture-coverage", `no pending ${kind} after a pass`, `a pending ${kind}`);
      }
      // Can this viewport open any pending decision, or only the first of each tab?
      const listShown = await page.locator(".q-row").first().isVisible();
      H.listShown = listShown;
      const reach = reachableIds(H, v);
      const hidden = v.pending.filter((d) => !reach.has(d.id));
      if (!listShown && hidden.length) {
        defect(
          "P1",
          H.label,
          "/ [queue navigation]",
          "phone-navigation",
          `the queue list is display:none under 900px; only the first decision of each tab opens, so ${hidden.length} of ${v.pending.length} (e.g. "${hidden[0].title}") can't be opened until the one in front is decided`,
          "every pending decision can be opened on a phone, as on the computer",
        );
      }
      await H.audit(page, "queue-first-card");
    });
    if (!ok) return;

    await scenario(H, "queue list + Previous / Next (any decision opens)", async () => {
      H.route = "/ [queue list]";
      const v = await pendingOf(page);
      const n = v.pending.length;
      const headEl = page.locator("#queue-head");
      const head = ((await headEl.textContent().catch(() => "")) || "").replace(/\s+/g, " ").trim();
      const want = `All ${n} ${n === 1 ? "decision" : "decisions"}`;
      if (!desktop && !(await headEl.isVisible().catch(() => false))) {
        defect("P1", H.label, H.route, "queue-list-heading", `#queue-head not visible ("${head}")`, `a visible "${want}" heading over the phone list`);
      } else if (head !== want) defect("P2", H.label, H.route, "queue-list-heading", `heading "${head}" with ${n} pending`, want);
      const rows = await page.locator(".q-row .q-title").allTextContents();
      if (rows.length !== n) defect("P1", H.label, H.route, "queue-list-rows", `${rows.length} rows for ${n} pending`, "one row per pending decision");
      if (!desktop) {
        // Under 900 px the list follows the card.
        const geo = await page.evaluate(() => {
          const q = document.querySelector(".queue")?.getBoundingClientRect();
          const c = document.querySelector(".stage")?.getBoundingClientRect();
          return q && c ? { qTop: Math.round(q.top + scrollY), cBottom: Math.round(c.bottom + scrollY) } : null;
        });
        if (!geo || geo.qTop < geo.cBottom - 1) defect("P2", H.label, H.route, "queue-list-order", `list top ${geo?.qTop} vs card bottom ${geo?.cBottom}`, "the list sits below the card on a phone");
      }
      if (n < 2) return notTestable.add("Previous / Next: fewer than 2 pending decisions after the first read.");
      // The LAST decision opens straight from the list, as on the computer.
      const lastTitle = rows[rows.length - 1];
      await openCard(H, page, { title: lastTitle });
      await page.locator(".queue").scrollIntoViewIfNeeded();
      await H.audit(page, "queue-list");
      // Previous / Next are the phone's thumb controls (display:none at >= 900 px by design: the
      // computer has the list beside the card and the keys).
      if (desktop) return;
      await page.locator(".card").scrollIntoViewIfNeeded();
      const prev = page.getByRole("button", { name: "Previous decision" });
      const next = page.getByRole("button", { name: "Next decision" });
      if (!(await next.isDisabled())) defect("P2", H.label, H.route, "card-step", "Next enabled on the last decision", "Next disabled at the end");
      const pos = () => page.evaluate(() => (document.querySelector(".card .card-count")?.textContent || "").replace(/\s+/g, " ").trim());
      const p0 = await pos();
      if (p0 !== `${n} of ${n}`) defect("P2", H.label, H.route, "card-step", `count "${p0}" on the last decision`, `${n} of ${n}`);
      await H.press(prev);
      const ok1 = await page.waitForFunction((t) => document.querySelector(".card .card-title")?.textContent === t, rows[rows.length - 2], { timeout: 5000 }).then(() => true, () => false);
      if (!ok1) defect("P1", H.label, H.route, "card-step", `Previous did not open "${rows[rows.length - 2]}"`, "Previous opens the decision before");
      await H.press(next);
      const ok2 = await page.waitForFunction((t) => document.querySelector(".card .card-title")?.textContent === t, lastTitle, { timeout: 5000 }).then(() => true, () => false);
      if (!ok2) defect("P1", H.label, H.route, "card-step", `Next did not open "${lastTitle}"`, "Next opens the decision after");
      await H.audit(page, "card-step");
      // Back to the first, through the list.
      await openCard(H, page, { title: rows[0] });
      if (!(await prev.isDisabled())) defect("P2", H.label, H.route, "card-step", "Previous enabled on the first decision", "Previous disabled at the start");
    });

    await scenario(H, `hand-off path + "Use Keel on your phone" (${desktop ? "shown" : "absent"})`, async () => {
      H.route = "/ [device path]";
      const fn = await loadHandoffPath();
      const sig = await pageHandoffSignals(page);
      perf[`handoffSignals-${project.id}`] = { coarse: sig.coarse, hover: sig.hover, platform: sig.platform };
      if (fn) {
        const got = fn(sig);
        const want = expectedHandoffPath(project);
        perf[`handoffPath-${project.id}`] = got;
        if (got !== want) defect("P1", H.label, H.route, "handoff-path", `handoffPath(coarse ${sig.coarse}, hover ${sig.hover}, platform ${sig.platform}) = ${got}`, `${want} on this kind of device`);
      }
      const card = page.locator("section.use-phone");
      const shown = await card.isVisible().catch(() => false);
      if (!desktop) {
        if (shown) defect("P2", H.label, H.route, "use-on-phone", "the 'Use Keel on your phone' card shows on a phone", "computers only");
        return;
      }
      if (!shown) return defect("P1", H.label, H.route, "use-on-phone", "no 'Use Keel on your phone' card on the computer", "the card with the address and the iPhone / Android steps");
      await card.scrollIntoViewIfNeeded();
      const addr = ((await card.locator(".use-phone-url code").textContent().catch(() => "")) || "").trim();
      if (addr !== ORIGIN) defect("P1", H.label, H.route, "use-on-phone", `address shown "${addr}"`, ORIGIN);
      for (const h of ["iPhone", "Android"]) {
        if (!(await card.locator("h3", { hasText: h }).count())) defect("P2", H.label, H.route, "use-on-phone", `no ${h} steps`, `${h} install steps`);
      }
      await H.press(card.getByRole("button", { name: "Copy the address" }));
      const copied = await card
        .getByRole("button", { name: /Address copied|Couldn't copy/ })
        .textContent({ timeout: 5000 })
        .catch(() => null);
      if (!copied) defect("P2", H.label, H.route, "use-on-phone-copy", "Copy the address gave no feedback", "Address copied");
      else if (!/Address copied/.test(copied)) defect("P2", H.label, H.route, "use-on-phone-copy", `"${copied}" with clipboard permission granted`, "Address copied");
      else {
        const clip = await page.evaluate(() => navigator.clipboard.readText()).catch(() => null);
        if (clip !== null && clip !== ORIGIN) defect("P2", H.label, H.route, "use-on-phone-copy", `clipboard holds "${String(clip).slice(0, 60)}"`, ORIGIN);
      }
      await H.audit(page, "use-on-phone");
      await H.press(card.getByRole("button", { name: "Hide" }));
      await card.waitFor({ state: "detached", timeout: 5000 }).catch(() => defect("P2", H.label, H.route, "use-on-phone-hide", "Hide left the card on screen", "Hide removes it"));
      await page.reload({ waitUntil: "load" });
      await waitForConsole(page);
      await page.waitForTimeout(500);
      if (await card.isVisible().catch(() => false)) defect("P2", H.label, H.route, "use-on-phone-hide", "the card came back after a reload", "Hide is remembered on this device");
      await page.evaluate(() => {
        try {
          localStorage.removeItem("keel.use-on-phone.hidden");
        } catch {
          /* per-device convenience only */
        }
      });
    });

    await scenario(H, "push (CDP) counts-only + deep link opens the follow-up", async () => {
      await pushScenario(H, page);
    });

    // Round 1: Approve. Calendar move and nudge through their tabs; then every reply in tab order,
    // each by its own flow (plain approve, the fill-in lock, the injection confirm), as a phone reaches them.
    const keyChecks = async (d) => {
      // Straight after the card opens: Shift+A before the dwell only explains; a bare A only explains.
      let fired = false;
      const onReq = (req) => {
        if (req.url().includes(`/api/decisions/${d.id}/decide`)) fired = true;
      };
      page.on("request", onReq);
      const early = await page.evaluate(() => document.querySelector(".actionbar .btn-approve")?.disabled);
      await page.keyboard.press("Shift+A");
      const h1 = await page
        .waitForFunction(() => /Read the draft first/.test(document.querySelector("#decide-status")?.textContent || ""), null, { timeout: 1200 })
        .then(() => true, () => false);
      await page.keyboard.press("a");
      const h2 = await page
        .waitForFunction(() => /Shift\+A/.test(document.querySelector("#decide-status")?.textContent || ""), null, { timeout: 3000 })
        .then(() => true, () => false);
      page.off("request", onReq);
      if (!early) defect("P1", H.label, H.route, "approve-dwell", "Approve enabled the moment the card opened", `Approve locked for ${APPROVE_DWELL_MS} ms`);
      if (fired) defect("P0", H.label, H.route, "approve-dwell", "Shift+A before the dwell (or a bare A) sent a decide request", "no decide before the dwell; bare A never approves");
      if (!h1) defect("P2", H.label, H.route, "approve-dwell", "no 'Read the draft first' hint for an early Shift+A", "the status line explains");
      if (!h2) defect("P2", H.label, H.route, "approve-key", "no 'Approve is Shift+A' hint for a bare A", "the status line explains");
    };

    const afterApprove = async (d, r, label, auditParked) => {
      if (!r.body.ok || !["executed", "handed_off"].includes(r.body.status)) {
        defect("P0", H.label, H.route, "approve", `${label}: ${r.status} ${JSON.stringify(r.body).slice(0, 200)}`, "approve executes (fixture) or hands off (real)");
      }
      if (r.body.handoff?.composeUrl) checkHandoffUrl(H, r.body.handoff.composeUrl, d);
      const opened = await page.evaluate(() => (window.__keelOpened || []).splice(0));
      for (const u of opened) if (/^https:\/\/mail\.google\.com\//.test(u)) checkHandoffUrl(H, u, d);
      // Never auto-advance after an approve.
      await page.waitForSelector(".parked, .ledger", { timeout: 10_000 });
      if (await page.locator(".card").count()) defect("P1", H.label, H.route, "approve-auto-advance", "a card opened by itself after Approve", "no card opens after Approve");
      if (auditParked) await H.audit(page, "parked-after-approve");
    };

    const flowPlain = async (d, label, first) => {
      await openCard(H, page, d);
      if (desktop && first) await keyChecks(d);
      await H.audit(page, `card-${label}`);
      await approveEnabled(page);
      const r = await decideVia(H, page, d, "approve", desktop ? "key" : "button");
      await afterApprove(d, r, label, label === "reply");
    };

    const flowFill = async (d) => {
      await openCard(H, page, d);
      await page.waitForTimeout(APPROVE_DWELL_MS + 500);
      const st = await page.evaluate(() => ({
        disabled: document.querySelector(".actionbar .btn-approve")?.disabled,
        status: document.querySelector("#decide-status")?.textContent || "",
        mark: !!document.querySelector(".draft-body mark.fill-in"),
      }));
      if (!st.disabled) defect("P0", H.label, H.route, "fill-in-lock", "Approve enabled while the draft has a blank", "Approve locked until the blank is filled");
      if (!/Fill in the highlighted blank/.test(st.status)) defect("P1", H.label, H.route, "fill-in-lock", `status line: "${st.status}"`, "the status line says why Approve is locked");
      if (!st.mark) defect("P2", H.label, H.route, "fill-in-lock", "the blank is not highlighted", "mark.fill-in on the blank");
      if (desktop) {
        const mark = await apiMark(page);
        await page.keyboard.press("Shift+A");
        await page.waitForTimeout(500);
        const sent = await page.evaluate((m) => window.__keelApi.slice(m).some((x) => x.path.includes("/decide")), mark);
        if (sent) defect("P0", H.label, H.route, "fill-in-lock", "Shift+A sent a decide request for a draft with a blank", "no request");
      }
      await H.audit(page, "card-fill-in-locked");
      await H.press(page.locator(".edit-btn"));
      const ta = page.locator("textarea.draft-edit");
      await ta.waitFor();
      await H.audit(page, "card-editing");
      const body = await ta.inputValue();
      await ta.fill(body.replace(/\[\[\s*fill\b[^\n]*?(\]\]|$)/gim, "Thursday at 2 PM"));
      const mark = await apiMark(page);
      await H.press(page.locator(".edit-btn"));
      const pr = await apiWait(page, mark, `/api/decisions/${d.id}`, "PATCH", 15_000);
      if (pr.status !== 200) throw new Error(`save edit -> ${pr.status} ${JSON.stringify(pr.body)}`);
      await approveEnabled(page, 8000);
      const r = await decideVia(H, page, d, "approve", "button");
      await afterApprove(d, r, "filled draft", false);
    };

    const flowSuspicious = async (d) => {
      await openCard(H, page, d);
      await approveEnabled(page);
      const mark0 = await apiMark(page);
      await H.press(page.locator(".actionbar .btn-approve"));
      await page.waitForFunction(() => /Confirm approve/.test(document.querySelector(".actionbar .btn-approve")?.textContent || ""), null, { timeout: 5000 });
      if (desktop) {
        await approveEnabled(page);
        await page.keyboard.press("Shift+A");
        await page.waitForTimeout(500);
      }
      const early = await page.evaluate((m) => window.__keelApi.slice(m).some((x) => x.path.includes("/decide")), mark0);
      if (early) defect("P0", H.label, H.route, "injection-confirm", "the first Approve (or Shift+A) on a suspicious card sent a decide request", "first tap only arms the confirm");
      await H.audit(page, "card-injection-confirm");
      await approveEnabled(page);
      const r = await decideVia(H, page, d, "approve", "button");
      await afterApprove(d, r, "confirm approve", false);
    };

    await scenario(H, `approve: calendar move + nudge (${desktop ? "keys" : "buttons"})`, async () => {
      const k = pickKinds(await pendingOf(page), H);
      let first = true;
      for (const kind of ["calendar_move", "nudge"]) {
        if (!k[kind]) {
          defect("P1", H.label, "/ [approve]", "fixture-coverage", `no reachable pending ${kind}`, `a ${kind} to approve`);
          continue;
        }
        await flowPlain(k[kind], kind, first);
        first = false;
      }
    });

    await scenario(H, "replies in tab order: approve, fill-in lock, injection confirm", async () => {
      const seen = { plain: 0, fill: 0, suspicious: 0 };
      for (let i = 0; i < 10; i++) {
        const v = await pendingOf(page);
        const reach = reachableIds(H, v);
        const replies = v.pending.filter((d) => d.kind === "reply" && reach.has(d.id));
        if (!replies.length) break;
        const typeOf = (d) => (IS.fill(d) ? "fill" : IS.suspicious(d) ? "suspicious" : "plain");
        // Desktop can pick: an unseen type first. A phone takes what its Replies tab opens.
        const d = desktop ? replies.find((x) => !seen[typeOf(x)]) || replies[0] : replies[0];
        const t = typeOf(d);
        if (desktop && seen.plain && seen.fill && seen.suspicious) break;
        if (t === "fill") await flowFill(d);
        else if (t === "suspicious") await flowSuspicious(d);
        else await flowPlain(d, "reply", !seen.plain);
        seen[t]++;
      }
      if (!seen.plain) defect("P1", H.label, "/ [replies]", "fixture-coverage", "no plain reply reached", "a reply to approve");
      if (!seen.fill) defect("P1", H.label, "/ [fill-in]", "fixture-coverage", "no decision with a [[fill: ...]] blank reached", "the fixture drafts one fill-in");
      if (!seen.suspicious) notTestable.add("injection confirm: the fixture drafted no suspicious decision on this pass");
    });

    // Round 2 and 3: Hold and Kill each kind on a fresh queue.
    for (const action of ["hold", "kill"]) {
      await scenario(H, `${action} round (${desktop ? "keys" : "buttons"})`, async () => {
        await freshQueue(H, page);
        const v = await pendingOf(page);
        const k = pickKinds(v, H);
        for (const kind of ["reply", "calendar_move", "nudge"]) {
          const d = k[kind];
          if (!d) continue;
          await openCard(H, page, d);
          let r;
          if (!desktop && action === "hold" && kind === "reply") {
            // An impatient thumb: two taps on Hold before the answer. Exactly one decide for this card.
            const mark = await apiMark(page);
            const b = page.locator(".actionbar .btn-hold");
            await b.scrollIntoViewIfNeeded();
            await H.press(page.locator(".card .card-title")); // hydration wait (a harmless tap on the title)
            // Both taps land in one task, before React re-renders: only the ref guard can stop the second.
            await page.evaluate(() => {
              const el = document.querySelector(".actionbar .btn-hold");
              el.click();
              el.click();
            });
            r = await apiWait(page, mark, `/api/decisions/${d.id}/decide`, "POST");
            r = { status: r.status, body: r.body ?? {} };
            await page.waitForTimeout(800);
            const sent = await page.evaluate(([m, id]) => window.__keelApi.slice(m).filter((x) => x.path === `/api/decisions/${id}/decide`).length, [mark, d.id]);
            if (sent !== 1) defect("P0", H.label, H.route, "double-decide", `${sent} decide requests for one card after a double tap`, "exactly one (the ref guard)");
          } else r = await decideVia(H, page, d, action, desktop ? "key" : "button");
          const want = action === "hold" ? "held" : "killed";
          if (!r.body.ok || r.body.status !== want) defect("P0", H.label, H.route, action, `${kind}: ${r.status} ${JSON.stringify(r.body).slice(0, 200)}`, `status ${want}`);
          await page.waitForFunction((t) => ![...document.querySelectorAll(".q-title")].some((e) => e.textContent === t), d.title, { timeout: 10_000 }).catch(() =>
            defect("P1", H.label, H.route, action, `${kind} still in the queue after ${action}`, "the decided card leaves the queue"),
          );
          if (kind === "reply") await H.audit(page, `after-${action}`);
        }
        if (action === "kill") {
          // Clear the rest (each through a tab or the list, as this viewport allows), then the empty ledger.
          for (let i = 0; i < 20; i++) {
            const left = await pendingOf(page);
            if (!left.pending.length) break;
            const reach = reachableIds(H, left);
            const d = left.pending.find((x) => reach.has(x.id)) || left.pending[0];
            await openCard(H, page, d);
            await decideVia(H, page, d, "kill", desktop ? "key" : "button");
          }
          await page.waitForSelector(".ledger", { timeout: 10_000 });
          await H.audit(page, "queue-empty-ledger");
        }
      });
    }

    await scenario(H, "settings: switches, quiet hours, test push", async () => {
      await page.goto(`${BASE}/settings`, { waitUntil: "load" });
      await page.getByRole("heading", { name: "Notifications" }).waitFor();
      await page.waitForFunction(() => !/Checking this device/.test(document.querySelector(".set-line")?.textContent || ""), null, { timeout: 8000 });
      await H.audit(page, "settings");
      const sw = page.getByRole("switch").first();
      const before = await sw.isChecked();
      const put = page.waitForResponse((r) => r.url().endsWith("/api/notifications/prefs") && r.request().method() === "PUT");
      await H.press(sw);
      if ((await put).status() !== 200) throw new Error("prefs PUT failed");
      if ((await sw.isChecked()) === before) defect("P1", H.label, H.route, "settings-switch", "switch state did not change", "the switch toggles and saves");
      const put2 = page.waitForResponse((r) => r.url().endsWith("/api/notifications/prefs") && r.request().method() === "PUT");
      await H.press(sw);
      await put2;
      const quiet = page.locator("label.switch-row", { hasText: "Quiet hours" }).locator("input");
      if (await quiet.count()) {
        const wasOn = await quiet.isChecked();
        if (!wasOn) {
          await H.press(page.locator("label.switch-row", { hasText: "Quiet hours" }));
          await page.locator("input[type=time]").first().waitFor({ timeout: 5000 });
          await H.audit(page, "settings-quiet-on");
          await H.press(page.locator("label.switch-row", { hasText: "Quiet hours" }));
        }
      }
      // Test push through the app's own route. No subscription exists (subscribing needs a real push
      // service), so the honest answer is "no device accepted"; nothing leaves the box.
      const tp = await page.evaluate(async () => {
        const r = await fetch("/api/push/test", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
        return { status: r.status, body: await r.json().catch(() => null) };
      });
      if (tp.status !== 200 || !tp.body || typeof tp.body.message !== "string") defect("P1", H.label, H.route, "test-push", `POST /api/push/test -> ${tp.status} ${JSON.stringify(tp.body)}`, "200 with a message");
      notTestable.add("Settings 'Send a test push' button: appears only after pushManager.subscribe, which needs a real push service (FCM/APNs). Route checked with no subscription only.");
    });

    await scenario(H, "settings > Devices: list, no endpoint shown, Remove", async () => {
      H.route = "/settings [devices]";
      const api = (method, url, body) =>
        page.evaluate(
          async ([m, u, b]) => {
            const r = await fetch(u, { method: m, headers: { "content-type": "application/json", accept: "application/json" }, body: b === null ? undefined : JSON.stringify(b) });
            return { status: r.status, cc: r.headers.get("cache-control"), body: await r.json().catch(() => null) };
          },
          [method, url, body ?? null],
        );
      const sub = syntheticSubscription();
      let added = [];
      try {
        const l0 = await api("GET", "/api/push/devices");
        if (l0.status !== 200 || !Array.isArray(l0.body?.devices)) throw new Error(`GET /api/push/devices -> ${l0.status}`);
        if (!/no-store/.test(l0.cc || "")) defect("P2", H.label, H.route, "devices-cache", `cache-control "${l0.cc}"`, "private, no-store");
        for (const d of l0.body.devices) await api("DELETE", `/api/push/devices/${encodeURIComponent(d.id)}`);
        const reg = await api("POST", "/api/push/subscribe", sub);
        if (reg.status !== 200 && reg.status !== 201) throw new Error(`register a device -> ${reg.status} ${JSON.stringify(reg.body).slice(0, 120)}`);
        const l1 = await api("GET", "/api/push/devices");
        added = l1.body?.devices || [];
        if (added.length !== 1) defect("P1", H.label, H.route, "devices-list", `${added.length} devices after one registration`, "exactly one");
        const raw = JSON.stringify(l1.body);
        if (raw.includes(sub.endpoint) || raw.includes("fcm.googleapis.com") || added.some((d) => "endpoint" in d || "p256dh" in d || "auth" in d))
          defect("P0", H.label, "/api/push/devices", "devices-endpoint-leak", "the device list carries the endpoint or keys", "label, dates and a 16-character tag only");
        for (const d of added) if (typeof d.tag !== "string" || d.tag.length !== 16) defect("P2", H.label, "/api/push/devices", "devices-tag", `tag "${d.tag}"`, "16 characters");
        const wantLabel = !project.device.phone ? / on Windows$/ : /Android/.test(project.device.userAgent) ? /^Chrome on Android$/ : /^Safari on iPhone$/;
        if (added[0] && !wantLabel.test(added[0].label)) defect("P2", H.label, H.route, "devices-label", `label "${added[0].label}"`, String(wantLabel));
        await page.goto(`${BASE}/settings`, { waitUntil: "load" });
        await page.getByRole("heading", { name: "Devices" }).waitFor();
        await page.waitForFunction(() => !/Checking this device/.test(document.querySelector(".set-line")?.textContent || ""), null, { timeout: 8000 }).catch(() => undefined);
        const rowsN = await page.locator(".dev-row").count();
        if (rowsN !== 1) defect("P1", H.label, H.route, "devices-list", `${rowsN} rows on screen`, "one row per device");
        const html = await page.evaluate(() => document.documentElement.outerHTML);
        if (html.includes(sub.endpoint) || html.includes("fcm.googleapis.com/fcm/send")) defect("P0", H.label, H.route, "devices-endpoint-leak", "the settings page HTML holds the push endpoint", "never the endpoint");
        await page.locator("#devices-title").scrollIntoViewIfNeeded();
        await H.audit(page, "settings-devices-one");
        const isDel = (r) => r.request().method() === "DELETE" && new URL(r.url()).pathname.startsWith("/api/push/devices/");
        const del = page.waitForResponse(isDel);
        await H.press(page.locator(".dev-row").first().getByRole("button", { name: /^Remove / }));
        const dr = await del;
        if (dr.status() !== 200) defect("P1", H.label, H.route, "devices-remove", `DELETE -> ${dr.status()}`, "200");
        const gone = await page
          .waitForFunction(() => document.querySelectorAll(".dev-row").length === 0 && /No device gets Keel's pushes yet/.test(document.body.innerText), null, { timeout: 8000 })
          .then(() => true, () => false);
        if (!gone) defect("P1", H.label, H.route, "devices-remove", "the row stayed (or the empty line never showed) after Remove", "the list empties");
        const note = await page.evaluate(() => document.querySelector("#devices-title")?.parentElement?.querySelector(".set-note")?.textContent || "");
        if (!/Removed/.test(note)) defect("P3", H.label, H.route, "devices-remove", `note "${note}"`, "a Removed confirmation");
        await H.audit(page, "settings-devices-removed");
        // Deliberate probe: the same id again is gone (404).
        if (added[0]) {
          const id = added[0].id;
          probesExpected.push({ match: (m, u, s) => m === "DELETE" && u.includes(`/api/push/devices/${id}`) && s === 404, reason: "removing an already-removed device must 404" });
          probesExpected.push({ console: (t, at) => /status of 404/.test(t) && at.includes(`/api/push/devices/${id}`), reason: "Chromium's log line for that 404 probe" });
          const again = await api("DELETE", `/api/push/devices/${encodeURIComponent(id)}`);
          if (again.status !== 404) defect("P2", H.label, "/api/push/devices/[id]", "devices-remove", `second DELETE -> ${again.status}`, "404 not_found");
        }
      } finally {
        // Never leave the synthetic endpoint behind for a pass or a test push to try.
        const left = await api("GET", "/api/push/devices").catch(() => null);
        for (const d of left?.body?.devices || []) await api("DELETE", `/api/push/devices/${encodeURIComponent(d.id)}`).catch(() => undefined);
      }
    });

    await scenario(H, "connections + permissions", async () => {
      await page.goto(`${BASE}/connections`, { waitUntil: "load" });
      await page.getByRole("heading", { name: "Connections", level: 1 }).waitFor();
      await H.audit(page, "connections");
      notTestable.add("Permissions panel + Google connection card: the fixture account has no Google grant, so they never render locally.");
    });

    await scenario(H, "profile view / edit / delete", async () => {
      // Profile facts come from the pass; take a fresh queue so the fixture profile exists.
      await freshQueue(H, page);
      await page.goto(`${BASE}/profile`, { waitUntil: "load" });
      await page.getByRole("heading", { name: "What Keel knows about you" }).waitFor();
      await page.waitForFunction(() => !/Loading what Keel has learned/.test(document.body.innerText), null, { timeout: 10_000 });
      await H.audit(page, "profile");
      const facts = page.locator("li.fact");
      const n = await facts.count();
      if (!n) {
        // lib/profile/derive.ts needs sent mail (sentMeta/sentSamples) or 2+ inbound per person, and the
        // fixture carries neither, so the test account can never hold a profile fact.
        defect("P2", H.label, H.route, "fixture-coverage", "the fixture account derives 0 profile facts after a pass (no sentMeta/sentSamples, 1 inbound per person), so profile edit/delete cannot be exercised on any device", "a fixture profile to edit and delete");
        notTestable.add("Profile edit / delete: the fixture account derives no profile facts, so only the empty profile view is checked.");
        return;
      }
      const first = facts.first();
      await H.press(first.getByRole("button", { name: "Edit" }));
      const input = first.locator("form.fact-edit input, form.fact-edit textarea").first();
      await input.waitFor();
      await H.audit(page, "profile-edit");
      await input.fill("Edited by e2e");
      const patch = page.waitForResponse((r) => r.url().includes("/api/profile/") && r.request().method() === "PATCH");
      await H.press(first.getByRole("button", { name: "Save" }));
      const pr = await patch;
      if (pr.status() !== 200) defect("P1", H.label, H.route, "profile-edit", `PATCH -> ${pr.status()}`, "the edit saves");
      await page.waitForFunction(() => /Edited by e2e/.test(document.body.innerText), null, { timeout: 8000 }).catch(() =>
        defect("P1", H.label, H.route, "profile-edit", "edited value not shown after save", "the edited value shows"),
      );
      const n1 = await facts.count();
      const del = page.waitForResponse((r) => r.url().includes("/api/profile/") && r.request().method() === "DELETE");
      await H.press(facts.last().getByRole("button", { name: /^Delete/ }));
      const dr = await del;
      if (dr.status() !== 200) defect("P1", H.label, H.route, "profile-delete", `DELETE -> ${dr.status()}`, "the fact deletes");
      await page.waitForFunction((c) => document.querySelectorAll("li.fact").length === c - 1, n1, { timeout: 8000 }).catch(() =>
        defect("P1", H.label, H.route, "profile-delete", "fact count unchanged after delete", "the fact disappears"),
      );
    });

    await scenario(H, "weekly receipt + privacy (signed in)", async () => {
      await page.goto(`${BASE}/receipt`, { waitUntil: "load" });
      await page.locator("h1").first().waitFor();
      await H.audit(page, "receipt");
      await page.goto(`${BASE}/privacy`, { waitUntil: "load" });
      await page.locator("h1").first().waitFor();
      await H.audit(page, "privacy");
    });

    await scenario(H, "offline: console banner + offline shell holds no account data", async () => {
      await page.goto(`${BASE}/`, { waitUntil: "load" });
      await waitForConsole(page);
      const sw = await swReady(page);
      if (!sw.controlled) {
        await page.reload({ waitUntil: "load" });
        await waitForConsole(page);
      }
      if (!(await swReady(page)).controlled) throw new Error("service worker never controlled the page");
      H.offlineWindow = true;
      await ctx.setOffline(true);
      const banner = await page.waitForFunction(() => /Offline\./.test(document.body.innerText), null, { timeout: 5000 }).then(() => true, () => false);
      if (!banner) {
        if (await page.evaluate(() => navigator.onLine)) notTestable.add("Console offline banner: this Chromium did not report navigator.onLine=false under setOffline, so the 'offline' event never fired.");
        else defect("P1", H.label, "/ [offline]", "offline-banner", "no Offline banner after the network dropped (navigator.onLine false)", "the console says it is offline");
      }
      const offState = await page.evaluate(() => [...document.querySelectorAll(".actionbar .btn")].map((b) => b.disabled));
      if (offState.some((x) => x === false)) defect("P1", H.label, "/ [offline]", "offline-actions", "an action button stayed enabled offline", "Approve / Hold / Kill disabled offline");
      H.offlineWindow = false;
      await H.audit(page, "console-offline");
      H.offlineWindow = true;
      const resp = await page.goto(`${BASE}/settings`, { waitUntil: "load" }).catch((e) => ({ error: e.message }));
      const text = await page.evaluate(() => document.body.innerText).catch(() => "");
      if (!/Keel is offline\./.test(text)) defect("P1", H.label, "/settings [offline]", "offline-shell", `navigation offline showed: ${text.slice(0, 120)} ${resp?.error ?? ""}`, "the offline shell");
      for (const s of FIXTURE_PII) if (text.includes(s)) defect("P0", H.label, "/settings [offline]", "offline-shell-data", `offline shell contains "${s}"`, "no account data offline");
      // KP-09: the shell answers 200, no-store, X-Keel-Offline: 1 (so nothing caches it as the page).
      if (resp && typeof resp.status === "function") {
        const hdr = await resp.allHeaders().catch(() => ({}));
        if (resp.status() !== 200) defect("P2", H.label, "/settings [offline]", "offline-shell-status", `status ${resp.status()}`, "200");
        if (hdr["x-keel-offline"] !== "1") defect("P2", H.label, "/settings [offline]", "offline-shell-header", `x-keel-offline "${hdr["x-keel-offline"]}"`, "1");
        if (!/no-store/.test(hdr["cache-control"] || "")) defect("P2", H.label, "/settings [offline]", "offline-shell-cache", `cache-control "${hdr["cache-control"]}"`, "no-store");
      }
      H.offlineWindow = false;
      await H.audit(page, "offline-shell");
      H.offlineWindow = true;
      await ctx.setOffline(false);
      await page.waitForTimeout(500);
      H.offlineWindow = false;
      if (H.offlineNoise.length) {
        for (const n of H.offlineNoise) {
          if (/console\.(error|warning)/.test(n)) defect("P3", H.label, "[offline window]", "console-error-offline", n, "0 console errors (offline is deliberate; recorded, not exempt)");
        }
      }
      H.offlineNoise = [];
    });

    await scenario(H, "Delete everything (UI) then sign in again", async () => {
      await page.goto(`${BASE}/profile`, { waitUntil: "load" });
      const inp = page.locator("#delete-confirm");
      await inp.scrollIntoViewIfNeeded();
      await H.press(inp);
      await inp.fill("delete everything");
      await H.audit(page, "delete-typed");
      const nav = page.waitForURL(`${BASE}/`, { timeout: 15_000 });
      const del = page.waitForResponse((r) => r.url().endsWith("/api/account/delete"));
      await H.press(page.locator("section.danger").getByRole("button", { name: "Delete everything" }));
      const dr = await del;
      if (dr.status() !== 200) throw new Error(`delete -> ${dr.status()}`);
      await nav;
      await page.getByRole("button", { name: "Sign in as the test user" }).waitFor();
      if (!/Everything is deleted/.test(H.lastDialog || "")) defect("P2", H.label, "/profile [delete]", "delete-confirmation", `dialog: ${H.lastDialog}`, "a confirmation of what was deleted");
      // Deliberate probe: the old session must be gone.
      probesExpected.push({ match: (m, u, s) => m === "GET" && u.endsWith("/api/queue") && s === 401, reason: "after Delete everything the old session must 401" });
      probesExpected.push({ console: (t, at) => /status of 401/.test(t) && at.endsWith("/api/queue"), reason: "Chromium's log line for that 401 probe" });
      const q = await apiQueue(page);
      if (q.status !== 401) defect("P0", H.label, "/api/queue [after delete]", "delete-session", `queue -> ${q.status}`, "401 after Delete everything");
      await signIn(H, page);
      const v = await pendingOf(page);
      if (v.pending.length || v.recent.length) defect("P0", H.label, "/ [after delete]", "delete-data", `${v.pending.length} pending, ${v.recent.length} recent after delete`, "an empty queue");
      await H.audit(page, "after-delete-signed-in");
      await H.press(page.getByRole("button", { name: "Sign out" }));
      await page.getByRole("button", { name: "Sign in as the test user" }).waitFor();
    });
  } finally {
    await ctx.close().catch(() => undefined);
  }
}

// ---------------------------------------------------------------------------------------------
// Push via CDP (no push service, no network)
// ---------------------------------------------------------------------------------------------

async function pushScenario(H, page) {
  const cdp = await H.ctx.newCDPSession(page);
  const regs = new Map();
  cdp.on("ServiceWorker.workerRegistrationUpdated", (e) => {
    for (const r of e.registrations) if (!r.isDeleted) regs.set(r.scopeURL, r.registrationId);
  });
  await cdp.send("ServiceWorker.enable");
  for (let i = 0; i < 20 && !regs.get(`${ORIGIN}/`); i++) await page.waitForTimeout(250);
  const registrationId = regs.get(`${ORIGIN}/`);
  if (!registrationId) throw new Error("no service worker registration at /");
  const getNotes = () =>
    page.evaluate(async () => {
      const reg = await navigator.serviceWorker.ready;
      return (await reg.getNotifications()).map((n) => ({ title: n.title, body: n.body, tag: n.tag, url: n.data && n.data.url }));
    });
  // The server's own follow-up payload shape (lib/push/notify.ts): counts only.
  const payload = { title: "Keel", body: "1 thread you sent still has no reply. Follow-ups drafted, nothing sent.", tag: "keel-awaiting", url: "/?focus=nudge" };
  await cdp.send("ServiceWorker.deliverPushMessage", { origin: ORIGIN, registrationId, data: JSON.stringify(payload) });
  let notes = [];
  for (let i = 0; i < 20; i++) {
    notes = await getNotes();
    if (notes.some((n) => n.tag === "keel-awaiting")) break;
    await page.waitForTimeout(250);
  }
  const n = notes.find((x) => x.tag === "keel-awaiting");
  if (!n) throw new Error("push delivered but no notification shown");
  if (n.title !== payload.title || n.body !== payload.body) defect("P1", H.label, "sw.js [push]", "push-text", `shown "${n.title}: ${n.body}"`, "the payload text as sent");
  for (const s of FIXTURE_PII) if (`${n.title} ${n.body}`.includes(s)) defect("P0", H.label, "sw.js [push]", "push-content", `notification contains "${s}"`, "counts only");
  if (!/\d|^No |One /.test(n.body)) defect("P2", H.label, "sw.js [push]", "push-text", `no count in "${n.body}"`, "a count");
  if (n.url !== "/?focus=nudge") defect("P1", H.label, "sw.js [push]", "push-deeplink", `stored url ${n.url}`, "/?focus=nudge");
  // A hostile payload: the deep link must fall back to "/".
  await cdp.send("ServiceWorker.deliverPushMessage", { origin: ORIGIN, registrationId, data: JSON.stringify({ title: "Keel", body: "2 decisions drafted. Nothing sent.", tag: "keel-evil", url: "https://evil.example/x" }) });
  for (let i = 0; i < 20; i++) {
    notes = await getNotes();
    if (notes.some((x) => x.tag === "keel-evil")) break;
    await page.waitForTimeout(250);
  }
  const evil = notes.find((x) => x.tag === "keel-evil");
  if (!evil) defect("P2", H.label, "sw.js [push]", "push-hostile", "hostile payload showed no notification", "a notification with url /");
  else if (evil.url !== "/") defect("P0", H.label, "sw.js [push]", "push-deeplink", `hostile url stored as ${evil.url}`, "/");
  await page.evaluate(async () => {
    const reg = await navigator.serviceWorker.ready;
    for (const x of await reg.getNotifications()) x.close();
  });
  await cdp.detach().catch(() => undefined);
  notTestable.add("notificationclick: CDP cannot click a notification; the click handler's target is checked by opening the stored deep link.");
  // The deep link the click would open.
  await page.goto(`${BASE}${payload.url}`, { waitUntil: "load" });
  await page.waitForSelector(".card", { timeout: 15_000 });
  const kind = await page.evaluate(() => document.querySelector(".card .kind")?.textContent);
  if (kind !== "Nudge") defect("P1", H.label, "/?focus=nudge", "push-deeplink-card", `opened a "${kind}" card`, "the Nudge card");
  const search = await page.evaluate(() => location.search);
  if (search.includes("focus")) defect("P3", H.label, "/?focus=nudge", "push-deeplink", "focus param left in the URL", "dropped after use");
  await H.audit(page, "deeplink-nudge");
}

// ---------------------------------------------------------------------------------------------
// G3: phone + computer on the same account
// ---------------------------------------------------------------------------------------------

async function runG3(browser) {
  const phoneP = { id: "g3-phone", device: DEVICES["iphone-390"], colorScheme: "light" };
  const deskP = { id: "g3-desktop", device: DEVICES["desktop-1280"], colorScheme: "dark" };
  fs.mkdirSync(path.join(OUT, "g3-phone"), { recursive: true });
  fs.mkdirSync(path.join(OUT, "g3-desktop"), { recursive: true });
  const pc = await newContext(browser, phoneP);
  const dc = await newContext(browser, deskP);
  const HP = new Harness(phoneP, pc, "g3-phone");
  const HD = new Harness(deskP, dc, "g3-desktop");
  for (const H of [HP, HD]) {
    await H.guardNetwork();
    H.attachContext();
  }
  const pp = await pc.newPage();
  const dp = await dc.newPage();
  HP.attach(pp);
  HD.attach(dp);
  const g3 = { syncVisibleMs: null, syncOnVisibilityMs: null, syncOnFocusMs: null, raceOk: null };
  perf.g3 = g3;
  const titles = (page) => page.evaluate(() => [...document.querySelectorAll(".q-title")].map((e) => e.textContent));
  const waitGone = async (page, title, ms) => {
    const t0 = Date.now();
    try {
      await page.waitForFunction((t) => ![...document.querySelectorAll(".q-title")].some((e) => e.textContent === t), title, { timeout: ms, polling: 250 });
      return Date.now() - t0;
    } catch {
      return null;
    }
  };
  const simulateReturn = (page) =>
    page.evaluate(() => {
      Object.defineProperty(document, "visibilityState", { configurable: true, get: () => "hidden" });
      document.dispatchEvent(new Event("visibilitychange"));
      Object.defineProperty(document, "visibilityState", { configurable: true, get: () => "visible" });
      document.dispatchEvent(new Event("visibilitychange"));
    });

  try {
    const ready = await scenario(HD, "g3: both devices signed in on one account", async () => {
      await signIn(HD, dp);
      await freshQueue(HD, dp);
      await signIn(HP, pp);
      const a = await titles(pp);
      const b = await titles(dp);
      if (a.length === 0 || a.join("|") !== b.join("|")) throw new Error(`phone sees ${a.length}, desktop ${b.length}`);
      HP.listShown = await pp.locator(".q-row").first().isVisible();
      HD.listShown = await dp.locator(".q-row").first().isVisible();
    });
    if (!ready) return;

    await scenario(HP, "g3: /api/queue/version is a bare hash, no-store, 401 signed out", async () => {
      HP.route = "/api/queue/version";
      const r = await pp.request.get(`${BASE}/api/queue/version`, { headers: { accept: "application/json" } });
      const body = await r.json().catch(() => null);
      if (r.status() !== 200 || !body || typeof body.version !== "string" || !body.version) defect("P1", "g3-phone", HP.route, "queue-version", `${r.status()} ${JSON.stringify(body).slice(0, 120)}`, "200 { version }");
      else if (Object.keys(body).length !== 1) defect("P2", "g3-phone", HP.route, "queue-version", `extra fields ${Object.keys(body).join(",")}`, "the hash and nothing else");
      if (!/no-store/.test(r.headers()["cache-control"] || "")) defect("P2", "g3-phone", HP.route, "queue-version-cache", `cache-control "${r.headers()["cache-control"]}"`, "private, no-store");
      const anon = await fetch(`${BASE}/api/queue/version`, { headers: { accept: "application/json" } });
      await anon.text().catch(() => "");
      if (anon.status !== 401) defect("P0", "g3", HP.route, "queue-version-auth", `signed out -> ${anon.status}`, "401");
    });

    await scenario(HP, "g3: kill on the computer shows on the phone while visible (<= 35 s, no reload)", async () => {
      const v = await pendingOf(dp);
      const d = pickKinds(v).reply || v.pending[0];
      // The phone has the same card open: it must park with the calm line, never jump to another card.
      await openCard(HP, pp, d);
      const vBefore = (await (await pp.request.get(`${BASE}/api/queue/version`)).json().catch(() => ({}))).version;
      const markP = await apiMark(pp);
      await pp.evaluate(() => (window.__keelNavs = performance.getEntriesByType("navigation").length));
      await openCard(HD, dp, d);
      await decideVia(HD, dp, d, "kill", "button");
      const vAfter = (await (await pp.request.get(`${BASE}/api/queue/version`)).json().catch(() => ({}))).version;
      if (!vBefore || vBefore === vAfter) defect("P1", "g3", "/api/queue/version", "queue-version", `version ${vBefore ? "unchanged" : "missing"} after a kill`, "the version changes when the queue does");
      const ms = await waitGone(pp, d.title, SYNC_WINDOW_MS);
      g3.syncVisibleMs = ms;
      if (ms === null) defect("P1", "g3-phone", "/ [g3 visible]", "cross-device-sync", `a decision killed on the computer was still on the phone after ${SYNC_WINDOW_MS / 1000} s with no reload`, "the phone shows it within 35 s while visible");
      else {
        const calls = await pp.evaluate((m) => window.__keelApi.slice(m).map((x) => `${x.method} ${x.path}`), markP);
        g3.visibleCalls = { version: calls.filter((c) => c === "GET /api/queue/version").length, queue: calls.filter((c) => c === "GET /api/queue").length };
        if (g3.visibleCalls.version < 1) defect("P2", "g3-phone", "/ [g3 visible]", "sync-mechanism", `no GET /api/queue/version before the change showed (${calls.join(", ")})`, "the cheap version poll");
        if (g3.visibleCalls.queue > 1) defect("P3", "g3-phone", "/ [g3 visible]", "sync-cost", `${g3.visibleCalls.queue} full /api/queue loads for one change`, "one reload per version change");
        const reloaded = await pp.evaluate(() => window.__keelNavs === undefined);
        if (reloaded) defect("P1", "g3-phone", "/ [g3 visible]", "cross-device-sync", "the page reloaded to show the change", "no reload");
        const st = await pp.evaluate(() => ({
          card: !!document.querySelector(".card"),
          line: document.querySelector(".parked .status")?.textContent?.trim() || "",
        }));
        if (st.card) defect("P1", "g3-phone", "/ [g3 decided elsewhere]", "decided-elsewhere", "another card opened by itself after the open one was decided on the computer", "park; never jump ahead");
        if (st.line !== "Decided on another device or window: Killed. Nothing was sent from here.")
          defect("P2", "g3-phone", "/ [g3 decided elsewhere]", "decided-elsewhere", `line "${st.line}"`, "Decided on another device or window: Killed. Nothing was sent from here.");
        await HP.audit(pp, "g3-phone-decided-elsewhere");
      }
      const back = await (async () => {
        await simulateReturn(pp);
        return waitGone(pp, d.title, FOCUS_WINDOW_MS);
      })();
      g3.syncOnVisibilityMs = back;
      if (back === null) defect("P1", "g3-phone", "/ [g3 visibilitychange]", "cross-device-sync", "still shown after returning to the tab", "immediately on return");
    });

    await scenario(HD, "g3: hold on the phone shows on the computer on focus", async () => {
      const v = await pendingOf(pp);
      const pk = pickKinds(v, HP); const d = pk.calendar_move || pk.nudge || v.pending.find((x) => reachableIds(HP, v).has(x.id));
      await openCard(HP, pp, d);
      await decideVia(HP, pp, d, "hold", "button");
      await dp.evaluate(() => window.dispatchEvent(new Event("focus")));
      const ms = await waitGone(dp, d.title, FOCUS_WINDOW_MS);
      g3.syncOnFocusMs = ms;
      if (ms === null) defect("P1", "g3-desktop", "/ [g3 focus]", "cross-device-sync", `a decision held on the phone was still on the computer ${FOCUS_WINDOW_MS / 1000} s after window focus`, "immediately on focus");
      await HD.audit(dp, "g3-desktop-after-phone-hold");
    });

    await scenario(HP, "g3: Approve racing on two devices hands off exactly once", async () => {
      // Both devices reload so both show the same open card.
      await pp.reload({ waitUntil: "load" });
      await dp.reload({ waitUntil: "load" });
      await waitForConsole(pp);
      await waitForConsole(dp);
      const v = await pendingOf(dp);
      const reachP = reachableIds(HP, v); const d = v.pending.find((x) => reachP.has(x.id) && !x.context.suspicious && !FILL_RE.test(bodyOf(x)));
      if (!d) throw new Error("no approvable decision left for the race");
      await openCard(HP, pp, d);
      await openCard(HD, dp, d);
      await approveEnabled(pp);
      await approveEnabled(dp);
      const mp = await apiMark(pp);
      const md = await apiMark(dp);
      // The loser's 409 is the point of the race: expected, not a failed request.
      probesExpected.push({ match: (m, u, s) => m === "POST" && u.includes(`/api/decisions/${d.id}/decide`) && s === 409, reason: "the losing side of the Approve race" });
      probesExpected.push({ console: (t, at) => /status of 409/.test(t) && at.includes(`/api/decisions/${d.id}/decide`), reason: "Chromium's log line for the race loser's 409" });
      await Promise.all([pp.locator(".actionbar .btn-approve").tap(), dp.locator(".actionbar .btn-approve").click()]);
      const [a, b] = await Promise.all([apiWait(pp, mp, `/api/decisions/${d.id}/decide`, "POST"), apiWait(dp, md, `/api/decisions/${d.id}/decide`, "POST")]);
      const ja = a.body ?? {};
      const jb = b.body ?? {};
      const wins = [ja, jb].filter((j) => j.ok && ["executed", "handed_off"].includes(j.status)).length;
      g3.raceOk = wins === 1;
      g3.race = { phone: `${a.status} ${ja.status ?? ja.code}`, desktop: `${b.status} ${jb.status ?? jb.code}` };
      if (wins !== 1) defect("P0", "g3", "/api/decisions/[id]/decide [race]", "approve-race", `wins=${wins}: phone ${a.status} ${JSON.stringify(ja).slice(0, 120)}; desktop ${b.status} ${JSON.stringify(jb).slice(0, 120)}`, "exactly one hand-off");
      const after = await pendingOf(pp);
      if (after.pending.some((x) => x.id === d.id)) defect("P0", "g3", "/api/queue [race]", "approve-race", "the raced decision is still pending", "decided once");
      const rec = after.recent.filter((x) => x.id === d.id);
      if (rec.length !== 1) defect("P0", "g3", "/api/queue [race]", "approve-race", `${rec.length} recent rows for the raced decision`, "exactly one");
      if (wins === 1) {
        const loser = ja.ok ? { page: dp, H: HD, j: jb, r: b } : { page: pp, H: HP, j: ja, r: a };
        if (loser.r.status !== 409 || loser.j.code !== "already_decided") defect("P1", loser.H.label, "/api/decisions/[id]/decide [race]", "approve-race-loser", `${loser.r.status} ${loser.j.code}`, "409 already_decided");
        if (loser.j.handoff) defect("P0", loser.H.label, "/api/decisions/[id]/decide [race]", "approve-race-loser", "the losing Approve carried hand-off links", "no hand-off on the loser");
        const line = await loser.page
          .waitForFunction(() => document.querySelector(".parked .status")?.textContent?.trim() || "", null, { timeout: 5000 })
          .then((h) => h.jsonValue(), () => "");
        if (!/^Already decided on another device or window: /.test(line)) defect("P2", loser.H.label, "/ [race loser]", "approve-race-loser", `line "${line}"`, "Already decided on another device or window: ...");
        const opened = await loser.page.evaluate(() => (window.__keelOpened || []).length);
        if (opened) defect("P0", loser.H.label, "/ [race loser]", "approve-race-loser", `the loser opened ${opened} window(s)`, "nothing opens on the loser");
        if (loser.page.locator && (await loser.page.locator(".handoff-actions").count())) defect("P0", loser.H.label, "/ [race loser]", "approve-race-loser", "hand-off buttons on the loser", "none");
        await loser.H.audit(loser.page, "g3-race-loser");
      }
    });

    await scenario(HP, "g3: a lost answer (decide landed, response dropped) never decides twice", async () => {
      // The server decides; the network drops the answer on the way back. The phone must say so,
      // show the truth after its reload, and a second tap must not hand off again.
      await pp.reload({ waitUntil: "load" });
      await waitForConsole(pp);
      const v = await pendingOf(pp);
      const d = v.pending.find((x) => !x.context.suspicious && !FILL_RE.test(bodyOf(x)));
      if (!d) return notTestable.add("lost answer: no approvable decision left after the race");
      await openCard(HP, pp, d);
      await approveEnabled(pp);
      const url = `${BASE}/api/decisions/${d.id}/decide`;
      let upstream = null;
      HP.expectedFail = new Set([url]);
      probesExpected.push({ console: (t, at) => /Failed to load resource|ERR_FAILED|ERR_CONNECTION/.test(t) && at.includes(`/api/decisions/${d.id}/decide`), reason: "Chromium's log line for the deliberately dropped answer" });
      await pc.route(url, async (route) => {
        const resp = await route.fetch();
        upstream = { status: resp.status(), body: await resp.json().catch(() => null) };
        await route.abort("connectionreset");
      });
      const mark = await apiMark(pp);
      await HP.press(pp.locator(".actionbar .btn-approve"));
      const line = await pp
        .waitForFunction(() => /Couldn't reach Keel\. Nothing was sent from here\./.test(document.body.innerText), null, { timeout: 10_000 })
        .then(() => true, () => false);
      await pc.unroute(url);
      if (!upstream) throw new Error("the decide request never reached the server");
      if (!line) defect("P2", "g3-phone", "/ [lost answer]", "lost-answer", "no retry message after the answer was lost", "Couldn't reach Keel. Nothing was sent from here. Check the queue, then try again.");
      const gone = await waitGone(pp, d.title, 8000);
      if (gone === null) defect("P1", "g3-phone", "/ [lost answer]", "lost-answer", "the decided card is still in the list after the reload", "the reload shows what the server has");
      // After the reload settles: what does the person see? Approve never moves on by itself (Console
      // rule), and the screen must still say what happened to the card they tapped.
      await pp.waitForTimeout(1500);
      const end = await pp.evaluate(() => ({
        card: document.querySelector(".card .card-title")?.textContent || null,
        status: (document.querySelector(".parked .status")?.textContent || document.querySelector("#decide-status")?.textContent || "").trim(),
        body: document.body.innerText.replace(/\s+/g, " "),
      }));
      if (end.card) defect("P1", "g3-phone", "/ [lost answer]", "lost-answer-auto-advance", `after the lost answer's reload a different card opened by itself ("${end.card}"); the status line now reads "${end.status}"`, "park on the tapped card's result, as after any Approve; never open the next card by itself");
      if (!end.body.includes(d.title) || !/Couldn't reach Keel|Approved|Decided|already/i.test(end.status)) {
        defect("P2", "g3-phone", "/ [lost answer]", "lost-answer-explained", `once the reload landed the screen no longer says what happened to "${d.title}" (status "${end.status.slice(0, 100)}")`, "the tapped card's title with its result (or the retry message) stays on screen");
      }
      const after = await pendingOf(pp);
      const rec = after.recent.filter((x) => x.id === d.id);
      if (rec.length !== 1) defect("P0", "g3", "/api/queue [lost answer]", "lost-answer", `${rec.length} recent rows`, "exactly one");
      // The retry a person would make: the same decide again answers already_decided, no hand-off.
      probesExpected.push({ match: (m, u, s) => m === "POST" && u.includes(`/api/decisions/${d.id}/decide`) && s === 409, reason: "the retry after a lost answer" });
      probesExpected.push({ console: (t, at) => /status of 409/.test(t) && at.includes(`/api/decisions/${d.id}/decide`), reason: "Chromium's log line for that retry's 409" });
      const retry = await pp.evaluate(async ([id, ver]) => {
        const r = await fetch(`/api/decisions/${id}/decide`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ action: "approve", draftVersion: ver }) });
        return { status: r.status, body: await r.json().catch(() => null) };
      }, [d.id, d.draftVersion]);
      if (retry.status !== 409 || retry.body?.code !== "already_decided" || retry.body?.handoff) defect("P0", "g3", "/api/decisions/[id]/decide [retry]", "lost-answer", `${retry.status} ${JSON.stringify(retry.body).slice(0, 160)}`, "409 already_decided with no hand-off");
      g3.lostAnswer = { upstream: `${upstream.status} ${upstream.body?.status ?? upstream.body?.code}`, retry: `${retry.status} ${retry.body?.code}` };
      void mark;
      HP.expectedFail = null;
      await HP.audit(pp, "g3-lost-answer");
    });

    await scenario(HP, "g3: a lost Kill with the editor open parks on the tapped card and closes the editor", async () => {
      // r2 (KQ-R1-01, lib/client/after-decide.ts): a lost answer parks for EVERY action, not only
      // Approve. A Kill the server answered steps to the next card; a lost one must not, because
      // the founder can't tell whether it landed. The catch path also closes the editor.
      await pp.reload({ waitUntil: "load" });
      await waitForConsole(pp);
      const v = await pendingOf(pp);
      if (v.pending.length < 2) return notTestable.add("lost Kill: fewer than 2 pending decisions left, so 'no other card opened' cannot be told apart from 'nothing left'");
      const d = v.pending.find((x) => x.kind === "reply" && !x.context.suspicious);
      if (!d) return notTestable.add("lost Kill: no non-suspicious reply decision left");
      await openCard(HP, pp, d);
      await HP.press(pp.locator(".edit-btn"));
      await pp.locator("textarea.draft-edit").waitFor({ timeout: 5000 });
      const url = `${BASE}/api/decisions/${d.id}/decide`;
      let upstream = null;
      HP.expectedFail = new Set([url]);
      probesExpected.push({ console: (t, at) => /Failed to load resource|ERR_FAILED|ERR_CONNECTION/.test(t) && at.includes(`/api/decisions/${d.id}/decide`), reason: "Chromium's log line for the deliberately dropped Kill answer" });
      await pc.route(url, async (route) => {
        const resp = await route.fetch();
        upstream = { status: resp.status(), body: await resp.json().catch(() => null) };
        await route.abort("connectionreset");
      });
      const kill = pp.locator(".actionbar .btn-kill");
      await kill.scrollIntoViewIfNeeded();
      await HP.press(kill);
      const line = await pp
        .waitForFunction(() => /Couldn't reach Keel\. Nothing was sent from here\./.test(document.body.innerText), null, { timeout: 10_000 })
        .then(() => true, () => false);
      await pc.unroute(url);
      if (!upstream) throw new Error("the Kill request never reached the server");
      if (!line) defect("P2", "g3-phone", "/ [lost kill]", "lost-answer", "no retry message after the Kill answer was lost", "Couldn't reach Keel. Nothing was sent from here. Check the queue, then try again.");
      await waitGone(pp, d.title, 8000);
      await pp.waitForTimeout(1500);
      const end = await pp.evaluate(() => ({
        card: document.querySelector(".card .card-title")?.textContent || null,
        editor: !!document.querySelector("textarea.draft-edit"),
        status: (document.querySelector(".parked .status")?.textContent || document.querySelector("#decide-status")?.textContent || "").trim(),
        body: document.body.innerText.replace(/\s+/g, " "),
      }));
      if (end.card) defect("P1", "g3-phone", "/ [lost kill]", "lost-answer-auto-advance", `after a lost Kill a different card opened by itself ("${end.card}")`, "a lost answer parks for every action (afterDecide 'lost'); never open the next card by itself");
      if (end.editor) defect("P2", "g3-phone", "/ [lost kill]", "lost-answer-editor", "the draft editor is still open after the lost answer", "the catch path closes the editor");
      if (!end.body.includes(d.title) || !/Couldn't reach Keel|Killed|Decided|already/i.test(end.status)) {
        defect("P2", "g3-phone", "/ [lost kill]", "lost-answer-explained", `the screen no longer says what happened to "${d.title}" (status "${end.status.slice(0, 100)}")`, "the tapped card's title with the retry message stays on screen");
      }
      const after = await pendingOf(pp);
      const rec = after.recent.filter((x) => x.id === d.id);
      if (rec.length !== 1) defect("P0", "g3", "/api/queue [lost kill]", "lost-answer", `${rec.length} recent rows`, "exactly one");
      g3.lostKill = { upstream: `${upstream.status} ${upstream.body?.status ?? upstream.body?.code}`, parked: !end.card, editorClosed: !end.editor };
      HP.expectedFail = null;
      await HP.audit(pp, "g3-lost-kill");
    });
  } finally {
    await pc.close().catch(() => undefined);
    await dc.close().catch(() => undefined);
  }
}

// ---------------------------------------------------------------------------------------------
// Perf: one phone under CDP 4x CPU + slow 4G
// ---------------------------------------------------------------------------------------------

const SLOW_4G = { offline: false, latency: 562.5, downloadThroughput: (1.6 * 1024 * 1024 * 0.9) / 8, uploadThroughput: (750 * 1024 * 0.9) / 8 };

async function runPerf(browser) {
  const project = { id: "perf-iphone-390", device: DEVICES["iphone-390"], colorScheme: "dark" };
  fs.mkdirSync(path.join(OUT, project.id), { recursive: true });
  // Seed a queue in a throwaway context, unthrottled, and keep only its session cookie.
  const seedCtx = await newContext(browser, project);
  const HS = new Harness(project, seedCtx, `${project.id}-seed`);
  HS.attachContext();
  const seedPage = await seedCtx.newPage();
  HS.attach(seedPage);
  let storageState;
  try {
    await scenario(HS, "perf: seed a queue (unthrottled)", async () => {
      await signIn(HS, seedPage);
      await freshQueue(HS, seedPage);
      storageState = await seedCtx.storageState();
    });
  } finally {
    await seedCtx.close().catch(() => undefined);
  }
  if (!storageState) return;
  // The measured context: cookie only, no service worker, no HTTP cache yet.
  const ctx = await newContext(browser, project, { storageState: { cookies: storageState.cookies, origins: [] } });
  const H = new Harness(project, ctx);
  H.attachContext();
  await ctx.addInitScript(() => {
    window.__lcp = 0;
    window.__queueAt = null;
    try {
      new PerformanceObserver((l) => {
        for (const e of l.getEntries()) window.__lcp = e.startTime;
      }).observe({ type: "largest-contentful-paint", buffered: true });
    } catch {
      /* no LCP */
    }
    const mark = () => {
      if (!window.__queueAt && document.querySelector(".card, .ledger, .parked")) window.__queueAt = performance.now();
    };
    new MutationObserver(mark).observe(document, { childList: true, subtree: true });
  });
  const page = await ctx.newPage();
  H.attach(page);
  perf.throttle = { cpu: "4x (CDP Emulation.setCPUThrottlingRate)", network: "slow 4G (Lighthouse devtools preset: 562.5 ms RTT, 1.47 Mbps down, 675 kbps up)" };
  try {
    await scenario(H, "perf: LCP + time-to-queue under 4x CPU + slow 4G", async () => {
      const s = await ctx.newCDPSession(page);
      await s.send("Network.enable");
      await s.send("Network.setCacheDisabled", { cacheDisabled: true });
      await s.send("Emulation.setCPUThrottlingRate", { rate: 4 });
      await s.send("Network.emulateNetworkConditions", SLOW_4G);
      const measure = async (label) => {
        const t0 = Date.now();
        await page.goto(`${BASE}/`, { waitUntil: "load", timeout: 60_000 });
        await page.waitForSelector(".card, .ledger", { timeout: 60_000 });
        await page.waitForTimeout(1500);
        const m = await page.evaluate(() => ({ lcp: Math.round(window.__lcp), queue: Math.round(window.__queueAt ?? -1), nav: Math.round(performance.getEntriesByType("navigation")[0]?.duration ?? -1) }));
        perf[label] = { lcpMs: m.lcp, timeToQueueMs: m.queue, loadEventMs: m.nav, wallMs: Date.now() - t0 };
        if (m.lcp > LCP_TARGET_MS) defect("P2", project.id, `/ [${label}]`, "lcp-over-target", `LCP ${m.lcp} ms under 4x CPU + slow 4G`, `LCP < ${LCP_TARGET_MS} ms`);
      };
      await measure("cold-first-visit");
      await s.send("Network.setCacheDisabled", { cacheDisabled: false });
      await measure("second-visit");
      await page.waitForTimeout(2000); // let the service worker warm its static cache
      await measure("warm-sw-and-http-cache");
      await s.send("Emulation.setCPUThrottlingRate", { rate: 1 });
      await s.send("Network.emulateNetworkConditions", { offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
    });
  } finally {
    await ctx.close().catch(() => undefined);
  }
}

// ---------------------------------------------------------------------------------------------
// Reduced motion: one phone pass
// ---------------------------------------------------------------------------------------------

async function runReducedMotion(browser) {
  const project = { id: "reduced-motion-iphone-390", device: DEVICES["iphone-390"], colorScheme: "dark", reducedMotion: "reduce" };
  fs.mkdirSync(path.join(OUT, project.id), { recursive: true });
  const ctx = await newContext(browser, project);
  const H = new Harness(project, ctx);
  await H.guardNetwork();
  H.attachContext();
  const page = await ctx.newPage();
  H.attach(page);
  const moving = () =>
    page.evaluate(() =>
      document
        .getAnimations()
        .filter((a) => a.playState === "running" && Number(a.effect?.getComputedTiming?.().duration ?? 0) > 10)
        .map((a) => `${a.animationName || a.transitionProperty || a.constructor.name} on ${a.effect?.target?.className || a.effect?.target?.tagName || "?"}`),
    );
  try {
    await scenario(H, "reduced motion: sign-in, queue, decide, sub-pages", async () => {
      await page.goto(`${BASE}/`, { waitUntil: "load" });
      await H.audit(page, "rm-signin");
      await signIn(H, page);
      await freshQueue(H, page);
      const m1 = await moving();
      for (const a of m1) defect("P3", project.id, "/ [reduced motion]", "motion-under-reduce", a, "no running animation over 10 ms under prefers-reduced-motion");
      await H.audit(page, "rm-queue");
      const v = await pendingOf(page);
      const d = pickKinds(v, H).reply || v.pending[0];
      await openCard(H, page, d);
      await decideVia(H, page, d, "kill", "button");
      const m2 = await moving();
      for (const a of m2) defect("P3", project.id, "/ [reduced motion, after kill]", "motion-under-reduce", a, "no running animation over 10 ms under prefers-reduced-motion");
      await H.audit(page, "rm-after-kill");
      for (const p of ["/settings", "/receipt"]) {
        await page.goto(`${BASE}${p}`, { waitUntil: "load" });
        await H.audit(page, `rm-${p.slice(1)}`);
      }
    });
  } finally {
    await ctx.close().catch(() => undefined);
  }
}

// ---------------------------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------------------------

function groupDefects(list) {
  const map = new Map();
  for (const d of list) {
    const ev = d.evidence.replace(/\b\d+(\.\d+)?x\d+(\.\d+)?\b/g, "WxH").replace(/\d{2,}/g, "N");
    const key = `${d.kind}|${d.route.replace(/\?.*?(\s|$)/, "$1")}|${ev}`;
    const g = map.get(key);
    if (g) {
      if (!g.projects.includes(d.project)) g.projects.push(d.project);
      g.count++;
      if (d.severity < g.severity) g.severity = d.severity;
    } else map.set(key, { ...d, projects: [d.project], count: 1 });
  }
  return [...map.values()].sort((a, b) => a.severity.localeCompare(b.severity) || a.kind.localeCompare(b.kind));
}

// ---------------------------------------------------------------------------------------------
// Installability: a persistent (non-incognito) profile per device. Every ephemeral Playwright context
// is incognito, which Chromium always reports as "in-incognito", so the real check needs a profile.
// The profile lives under the run folder (outside the repo) and is deleted after.
// ---------------------------------------------------------------------------------------------

async function runInstallability(launch) {
  for (const dev of Object.keys(DEVICES)) {
    const d = DEVICES[dev];
    const project = { id: `install-${dev}`, device: d, colorScheme: "light" };
    fs.mkdirSync(path.join(OUT, project.id), { recursive: true });
    const dir = path.join(OUT, `profile-${dev}`);
    const opts = { headless: true, ...launch, viewport: d.viewport, deviceScaleFactor: d.deviceScaleFactor, isMobile: d.isMobile, hasTouch: d.hasTouch, serviceWorkers: "allow", colorScheme: "light", args: ["--no-first-run"] };
    if (d.userAgent) opts.userAgent = d.userAgent;
    const ctx = await chromium.launchPersistentContext(dir, opts);
    ctx.setDefaultTimeout(15_000);
    const H = new Harness(project, ctx);
    H.attachContext();
    const page = ctx.pages()[0] || (await ctx.newPage());
    H.attach(page);
    try {
      await scenario(H, "installability (persistent profile)", async () => {
        await signIn(H, page);
        if (!(await swReady(page)).controlled) {
          await page.reload({ waitUntil: "load" });
          await waitForConsole(page);
        }
        await page.waitForTimeout(1500);
        const n = await H.installability(page, "queue");
        perf[`installabilityErrors-${dev}`] = n;
        await H.press(page.getByRole("button", { name: "Sign out" }));
        await page.getByRole("button", { name: "Sign in as the test user" }).waitFor();
      });
    } finally {
      await ctx.close().catch(() => undefined);
      fs.rmSync(dir, { recursive: true, force: true });
    }
  }
}

async function main() {
  const started = new Date().toISOString();
  // Is the target up, and is it the production build?
  let res;
  try {
    res = await fetch(`${BASE}/`, { redirect: "manual" });
  } catch (e) {
    console.error(`target ${BASE} unreachable: ${e.message}`);
    process.exit(2);
  }
  const csp = res.headers.get("content-security-policy") || "";
  if (/unsafe-eval/.test(csp)) {
    console.error("target looks like `next dev` (CSP allows unsafe-eval). Run against `next start` of a fresh production build.");
    process.exit(2);
  }
  const want = (id) => !ONLY.length || ONLY.some((o) => id === o || id.startsWith(o));
  const launch = findChromium();
  const browser = await chromium.launch({ headless: true, ...launch, args: ["--disable-features=Translate", "--no-first-run"] });
  browserVersion = browser.version();
  log(`browser ${browserVersion} (${launch.executablePath || launch.channel}); target ${BASE}; out ${OUT}`);

  try {
    for (const dev of Object.keys(DEVICES)) {
      for (const scheme of ["dark", "light"]) {
        const id = `${dev}-${scheme}`;
        if (!want(id)) continue;
        log(`== ${id}`);
        await runProject(browser, { id, device: DEVICES[dev], colorScheme: scheme });
      }
    }
    if (want("g3")) {
      log("== g3");
      await runG3(browser);
    }
    if (want("reduced-motion")) {
      log("== reduced-motion");
      await runReducedMotion(browser);
    }
    if (want("perf")) {
      log("== perf");
      await runPerf(browser);
    }
  } catch (e) {
    harnessError = e.stack || String(e);
    console.error(harnessError);
  } finally {
    await browser.close().catch(() => undefined);
  }
  if (want("install")) {
    log("== install");
    await runInstallability(launch).catch((e) => {
      harnessError = e.stack || String(e);
      console.error(harnessError);
    });
  }

  notTestable.add("On-device only (never reported as passed): iOS 16.4+ home-screen install, a real push through APNs/FCM, the Gmail app hand-off, Google sign-in inside the installed app, safe areas on a notched phone, WebKit layout (this box drives Chromium with an iOS UA).");
  notTestable.add("Real-source Approve hand-off (Gmail compose URL, recipients from thread headers): the fixture account's decisions run on the fake executor and never hand off; the URL checker runs only if a hand-off URL appears.");
  notTestable.add("Onboarding screen: shown only to a Google account that has not started; the fixture login skips it.");

  const grouped = groupDefects(defects);
  const report = {
    runId: RUN_ID,
    startedAt: started,
    finishedAt: new Date().toISOString(),
    target: BASE,
    browser: browserVersion,
    playwrightCore: PW_PATH,
    only: ONLY,
    totals: {
      scenarios: scenarios.length,
      passed: scenarios.filter((s) => s.ok).length,
      defects: defects.length,
      defectGroups: grouped.length,
      bySeverity: Object.fromEntries(["P0", "P1", "P2", "P3"].map((s) => [s, grouped.filter((g) => g.severity === s).length])),
    },
    allowlist: ALLOWLIST,
    interpretations: INTERPRETATIONS,
    perf,
    scenarios,
    defectsGrouped: grouped,
    defects,
    notTestableHere: [...notTestable],
    harnessError,
  };
  fs.writeFileSync(path.join(OUT, "report.json"), JSON.stringify(report, null, 2));
  log(`scenarios ${report.totals.passed}/${report.totals.scenarios} passed; defects ${defects.length} (${grouped.length} groups: ${JSON.stringify(report.totals.bySeverity)})`);
  log(`report: ${path.join(OUT, "report.json")}`);
  process.exit(harnessError ? 2 : defects.length === 0 ? 0 : 1);
}

main().catch((e) => {
  console.error(e);
  process.exit(2);
});

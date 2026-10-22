// 390 px screenshots of the LOCAL preview (fake data only).
//   node tests/screenshot.mjs <baseUrl> <env file (.env.development.local)> <outDir>
// Mints a dev session cookie from the preview's own secret (the same code path
// as a real sign-in's output), then captures the board, one open drill-down
// sheet, and the locked screen. Uses playwright from JARVIS/mcp-servers.

import { readFileSync, mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const [base, envFile, outDir] = process.argv.slice(2);
const require = createRequire(import.meta.url);
const { chromium } = require("../../../../mcp-servers/node_modules/playwright");

const env = Object.fromEntries(
  readFileSync(envFile, "utf8").split(/\r?\n/).filter(Boolean).map((l) => [l.slice(0, l.indexOf("=")), l.slice(l.indexOf("=") + 1)]),
);
const { mintSession } = await import("../web/lib/session.ts");
const passkey = JSON.parse(env.COCKPIT_PASSKEY);
const cookie = await mintSession({ sessionSecret: env.COCKPIT_SESSION_SECRET, rpId: "localhost", origin: base, passkey, enrollToken: null }, passkey.id);

mkdirSync(outDir, { recursive: true });
// The mcp-servers playwright may expect a browser build that is not downloaded;
// SHOT_CHROMIUM points at any installed Chromium instead of fetching one.
const browser = await chromium.launch(process.env.SHOT_CHROMIUM ? { executablePath: process.env.SHOT_CHROMIUM } : {});
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: "dark", hasTouch: true, isMobile: true });

const locked = await ctx.newPage();
await locked.goto(base + "/login", { waitUntil: "networkidle" });
await locked.screenshot({ path: join(outDir, "cockpit-390-locked.png") });

// CDP refuses to plant a __Host- cookie on plain-http localhost, so send it as a header.
await ctx.setExtraHTTPHeaders({ cookie: `__Host-cockpit=${cookie}` });
const page = await ctx.newPage();
const errors = [];
page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
await page.goto(base + "/", { waitUntil: "networkidle" });
await page.screenshot({ path: join(outDir, "cockpit-390.png"), fullPage: true });
await page.screenshot({ path: join(outDir, "cockpit-390-fold.png") });

const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
const small = await page.evaluate(() =>
  [...document.querySelectorAll("button, a")].map((e) => e.getBoundingClientRect()).filter((r) => r.width > 0 && (r.height < 44 || r.width < 44)).length,
);

await page.getByRole("button", { name: /TORQUE: open details/ }).click();
await page.waitForTimeout(600);
await page.screenshot({ path: join(outDir, "cockpit-390-sheet.png") });

await browser.close();
console.log(JSON.stringify({ horizontalOverflowPx: overflow, targetsUnder44px: small, consoleErrors: errors }));

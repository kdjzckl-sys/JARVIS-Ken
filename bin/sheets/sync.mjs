#!/usr/bin/env node
/**
 * Push the recruiting projection into the Google Sheet.
 *
 *   node bin/sheets/sync.mjs                 # push every tab
 *   node bin/sheets/sync.mjs --dry-run       # write CSVs locally, push nothing
 *   node bin/sheets/sync.mjs --check         # health-check the endpoint only
 *   node bin/sheets/sync.mjs --tab People    # push one tab
 *
 * Class C: deterministic, no model, no LLM key, $0 per run.
 *
 * ## Configuration
 *
 * Two values, from the environment or from `bin/sheets/.env` (gitignored):
 *
 *   SHEETS_WEBAPP_URL    the Apps Script Web App deployment URL (/exec)
 *   SHEETS_SYNC_TOKEN    the shared secret, matching the script property
 *
 * With neither set the script runs `--dry-run` and says so, rather than
 * exiting 0 having done nothing — a sync that silently no-ops is how a board
 * goes stale for a month without anyone noticing.
 *
 * ## One tab per request, on purpose
 *
 * Apps Script caps a request body, and the Messages tab carries full message
 * bodies for every draft in the CRM. Posting tab by tab keeps every request
 * small and makes a failure name the tab it happened on. A partial sync is
 * reported as partial; it is never reported as success.
 */

import { promises as fs } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { buildWorkbook, REPO, todayET } from "./project.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ENV_FILE = path.join(HERE, ".env");
const EXPORT_DIR = path.join(REPO, "areas", "career", "sheet-export");

/** Read `KEY=value` pairs from bin/sheets/.env, if it exists. Env wins. */
async function loadConfig() {
  const cfg = {
    url: process.env.SHEETS_WEBAPP_URL || "",
    token: process.env.SHEETS_SYNC_TOKEN || "",
  };
  try {
    const text = await fs.readFile(ENV_FILE, "utf8");
    for (const line of text.split(/\r?\n/)) {
      const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
      if (!m) continue;
      const value = m[2].replace(/^["']|["']$/g, "").trim();
      if (m[1] === "SHEETS_WEBAPP_URL" && !cfg.url) cfg.url = value;
      if (m[1] === "SHEETS_SYNC_TOKEN" && !cfg.token) cfg.token = value;
    }
  } catch {
    /* no .env — env vars only */
  }
  return cfg;
}

/** RFC 4180 quoting. A message body full of commas and newlines is normal here. */
function csvCell(v) {
  const s = v === null || v === undefined ? "" : String(v);
  return /[",\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}

function toCsv(tab) {
  return [tab.headers, ...tab.rows].map((r) => r.map(csvCell).join(",")).join("\r\n");
}

function slugTab(name) {
  return name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

async function writeCsvs(workbook) {
  await fs.mkdir(EXPORT_DIR, { recursive: true });
  const written = [];
  for (const tab of workbook.tabs) {
    const file = path.join(EXPORT_DIR, `${slugTab(tab.name)}.csv`);
    await fs.writeFile(file, toCsv(tab), "utf8");
    written.push(path.relative(REPO, file));
  }
  return written;
}

async function postTab(url, token, tab, timeoutMs = 120_000) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ token, tabs: [tab] }),
      redirect: "follow",
      signal: ctrl.signal,
    });
    const text = await res.text();
    let parsed = null;
    try {
      parsed = JSON.parse(text);
    } catch {
      /* Apps Script returns an HTML error page when the deployment is wrong. */
    }
    if (!res.ok) return { ok: false, error: `HTTP ${res.status}`, detail: text.slice(0, 300) };
    if (!parsed) {
      return {
        ok: false,
        error: "endpoint did not return JSON",
        detail:
          "Usually means the Web App is deployed with the wrong access setting, or the URL is the /dev one rather than /exec. " +
          text.slice(0, 200),
      };
    }
    if (!parsed.ok) return { ok: false, error: parsed.error || "endpoint refused", detail: "" };
    return { ok: true, result: (parsed.tabs && parsed.tabs[0]) || null };
  } catch (err) {
    return { ok: false, error: err.name === "AbortError" ? "timed out" : String(err.message || err) };
  } finally {
    clearTimeout(timer);
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const has = (f) => argv.includes(f);
  const valueOf = (f) => {
    const i = argv.indexOf(f);
    return i >= 0 ? argv[i + 1] : "";
  };

  const cfg = await loadConfig();
  const today = todayET();

  if (has("--check")) {
    if (!cfg.url) {
      console.error("FAIL  SHEETS_WEBAPP_URL is not set. See bin/sheets/README.md.");
      process.exit(2);
    }
    // Send the token: without it the endpoint deliberately refuses to name the
    // spreadsheet or its tabs, so an unauthenticated check cannot tell you
    // whether the script is bound to the RIGHT sheet.
    const url = cfg.token
      ? `${cfg.url}${cfg.url.includes("?") ? "&" : "?"}token=${encodeURIComponent(cfg.token)}`
      : cfg.url;
    const res = await fetch(url, { redirect: "follow" });
    const text = await res.text();
    console.log(`HTTP ${res.status}`);
    console.log(text.slice(0, 600));
    if (cfg.token && !text.includes('"spreadsheet"')) {
      console.error(
        "\nFAIL  reached the endpoint but the token was rejected — SHEETS_SYNC_TOKEN does not match the SYNC_TOKEN script property.",
      );
      process.exit(2);
    }
    process.exit(res.ok && text.includes('"ok":true') ? 0 : 2);
  }

  const workbook = await buildWorkbook({ today });
  let tabs = workbook.tabs;
  const only = valueOf("--tab");
  if (only) {
    tabs = tabs.filter((t) => t.name.toLowerCase() === only.toLowerCase());
    if (!tabs.length) {
      console.error(`FAIL  no tab named "${only}". Tabs: ${workbook.tabs.map((t) => t.name).join(", ")}`);
      process.exit(2);
    }
  }

  console.log(`JARVIS recruiting sheet — ${today}`);
  for (const t of workbook.tabs) {
    console.log(`  ${String(t.rows.length).padStart(4)}  ${t.name}`);
  }

  const dry = has("--dry-run") || !cfg.url || !cfg.token;
  if (dry) {
    const written = await writeCsvs(workbook);
    console.log("");
    if (!cfg.url || !cfg.token) {
      console.log("NOT SYNCED — the endpoint is not configured yet.");
      console.log("  Missing: " + [!cfg.url && "SHEETS_WEBAPP_URL", !cfg.token && "SHEETS_SYNC_TOKEN"].filter(Boolean).join(" + "));
      console.log("  Setup is 4 minutes, one paste and one deploy: bin/sheets/README.md");
    } else {
      console.log("DRY RUN — nothing was pushed.");
    }
    console.log("  CSVs written:");
    written.forEach((w) => console.log(`    ${w}`));
    reportWarnings(workbook);
    // A dry run that ran because the endpoint is missing is not a success.
    process.exit(cfg.url && cfg.token ? 0 : 3);
  }

  console.log("");
  let failed = 0;
  for (const tab of tabs) {
    const res = await postTab(cfg.url, cfg.token, tab);
    if (res.ok) {
      const r = res.result || {};
      const extra = [
        r.carried ? `${r.carried} note row(s) preserved` : "",
        r.orphaned ? `${r.orphaned} archived` : "",
      ].filter(Boolean).join(", ");
      console.log(`  OK    ${tab.name} — ${tab.rows.length} rows${extra ? ` (${extra})` : ""}`);
    } else {
      failed++;
      console.error(`  FAIL  ${tab.name} — ${res.error}`);
      if (res.detail) console.error(`        ${res.detail}`);
    }
  }

  reportWarnings(workbook);

  if (failed) {
    console.error(`\n${failed} of ${tabs.length} tab(s) failed. The sheet is PARTIALLY updated.`);
    process.exit(1);
  }
  console.log(`\nSynced ${tabs.length} tab(s).`);
}

function reportWarnings(workbook) {
  if (!workbook.warnings.length) return;
  console.log("\nWARNINGS — these are findings about the data, not sync errors:");
  workbook.warnings.forEach((w) => console.log(`  ! ${w}`));
}

main().catch((err) => {
  console.error("FAIL " + (err && err.stack ? err.stack : err));
  process.exit(1);
});

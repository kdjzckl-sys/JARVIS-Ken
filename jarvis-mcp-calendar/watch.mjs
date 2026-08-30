#!/usr/bin/env node
/**
 * watch.mjs — run ONE change-detection pass across every calendar account.
 *
 *   node watch.mjs                 # poll, diff, print what changed, write state
 *   node watch.mjs --days 60       # look further ahead (default -7 .. +45)
 *   node watch.mjs --dry-run       # diff and print, write NOTHING
 *   node watch.mjs --accounts a,b  # only these accounts
 *   node watch.mjs --log           # print the recent ledger instead of polling
 *
 * Safe to run on a timer. It is read-only against every provider, holds no
 * credentials of its own, and writes only to the watch dir (outside the repo —
 * see lib/watch.mjs for why that is not negotiable).
 *
 * First run on an account establishes the baseline and reports NO changes. That
 * is correct: with nothing to compare against, "everything is new" would be a
 * lie dressed up as a hundred notifications.
 */
import process from "node:process";
import * as google from "./lib/google.mjs";
import * as microsoft from "./lib/microsoft.mjs";
import * as icsfeed from "./lib/icsfeed.mjs";
import { resolveAccounts, authStatus } from "./lib/accounts.mjs";
import {
  diffEvents, filterToWindow, loadSnapshot, saveSnapshot,
  appendLedger, readLedger, toRows, fingerprint, watchDir,
} from "./lib/watch.mjs";

const PROVIDERS = { google, microsoft, ics: icsfeed };

function arg(name, fallback = null) {
  const i = process.argv.indexOf(`--${name}`);
  return i === -1 ? fallback : (process.argv[i + 1] ?? true);
}
const has = (name) => process.argv.includes(`--${name}`);

/**
 * Read ONE account and say plainly whether the read succeeded.
 *
 * gather() in index.mjs classifies across a whole fan-out; for a single account
 * the same three failure routes (hard error, soft errors[], silent empty read on
 * an unauthorized account) collapse into one question, and the answer has to be
 * unambiguous — because "failed" here means "emit no diff at all", and getting
 * that wrong reports a whole calendar as deleted.
 */
async function readOne(account, opts) {
  if (account.provider === "ics" && !(account.url_env && process.env[account.url_env])) {
    return { state: "not_configured", why: `set ${account.url_env ?? "CAL_ICS_<NAME>"}` };
  }
  const provider = PROVIDERS[account.provider];
  if (!provider) return { state: "error", why: `unknown provider "${account.provider}"` };

  const st = authStatus(account);
  const neverConnected = !st.authorized && st.never_authorized === true;

  let r;
  try {
    r = await provider.listEvents(account, opts);
  } catch (e) {
    r = { ok: false, error: e?.message ?? "unknown" };
  }

  if (!r.ok) return neverConnected ? { state: "not_configured", why: st.why } : { state: "error", why: r.error };
  if (r.errors?.length) {
    return neverConnected ? { state: "not_configured", why: st.why } : { state: "error", why: r.errors.join("; ") };
  }
  if (!r.data.length && !st.authorized) {
    return neverConnected ? { state: "not_configured", why: st.why } : { state: "error", why: st.why };
  }
  return { state: "ok", events: r.data };
}

export async function runPass({ accounts, days = 45, back = 7, dryRun = false } = {}) {
  const now = new Date();
  const from = new Date(now.getTime() - back * 86400000);
  const to = new Date(now.getTime() + days * 86400000);
  const window = { from: from.toISOString(), to: to.toISOString() };
  const detected = now.toISOString();

  const out = { window, detected, changes: [], baselined: [], skipped: [], not_configured: [], errors: [] };

  for (const a of resolveAccounts(accounts)) {
    // Adapters take Date objects (see index.mjs `window()`), not ISO strings.
    const res = await readOne(a, { timeMin: from, timeMax: to, max: 2500 });

    if (res.state === "not_configured") { out.not_configured.push(`${a.id}: ${res.why}`); continue; }
    if (res.state === "error") {
      // SKIP, never diff. A failed read diffed against a good snapshot reports
      // every event on the calendar as deleted.
      out.errors.push(`${a.id}: ${res.why}`);
      out.skipped.push(a.id);
      continue;
    }

    const prev = loadSnapshot(a.id);
    const nextFps = res.events.map(fingerprint);

    if (!prev) {
      if (!dryRun) saveSnapshot(a.id, { window, events: res.events });
      out.baselined.push({ account: a.id, events: nextFps.length });
      continue;
    }

    const raw = diffEvents(prev.events, nextFps);
    const d = filterToWindow(raw, prev.window);
    const rows = toRows(a.id, d, detected);
    if (rows.length) out.changes.push(...rows);
    if (d.window_entered) out.skipped.push(`${a.id}: ${d.window_entered} event(s) merely entered the window`);
    if (!dryRun) saveSnapshot(a.id, { window, events: res.events });
  }

  if (!dryRun && out.changes.length) appendLedger(out.changes);
  return out;
}

function render(o) {
  console.log(`watch dir: ${watchDir()}`);
  console.log(`window: ${o.window.from.slice(0, 16)} -> ${o.window.to.slice(0, 16)}\n`);
  for (const b of o.baselined) console.log(`  baseline  ${b.account} (${b.events} events) - first run, no changes by design`);
  for (const c of o.changes) {
    const when = (c.event.start ?? "").slice(0, 16).replace("T", " ");
    const what = c.change === "changed" ? `changed [${c.fields.join(", ")}]` : c.change;
    console.log(`  ${what.padEnd(24)} ${c.account.padEnd(16)} ${when}  ${c.event.title ?? ""}`);
  }
  if (!o.changes.length && !o.baselined.length) console.log("  no changes.");
  if (o.skipped.length) console.log(`\nnot diffed: ${o.skipped.join(" | ")}`);
  if (o.errors.length) {
    console.log(`\nERRORS (these accounts were SKIPPED, not diffed - an unreadable calendar is not an empty one):`);
    for (const e of o.errors) console.log(`  ${e}`);
  }
  if (o.not_configured.length) console.log(`\nnot connected: ${o.not_configured.join(" | ")}`);
}

if (process.argv[1]?.endsWith("watch.mjs")) {
  if (has("log")) {
    const rows = readLedger({ limit: Number(arg("limit", 50)) });
    if (!rows.length) console.log("ledger is empty - no pass has recorded a change yet.");
    for (const r of rows) {
      console.log(`${r.detected.slice(0, 16)}  ${r.change.padEnd(8)} ${r.account.padEnd(16)} ${(r.event.start ?? "").slice(0, 16)}  ${r.event.title ?? ""}`);
    }
  } else {
    const accounts = arg("accounts") ? String(arg("accounts")).split(",").map((s) => s.trim()) : undefined;
    render(await runPass({
      accounts,
      days: Number(arg("days", 45)),
      back: Number(arg("back", 7)),
      dryRun: has("dry-run"),
    }));
  }
}

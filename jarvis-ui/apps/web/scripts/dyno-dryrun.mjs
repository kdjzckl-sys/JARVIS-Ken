// @ts-check
/**
 * dyno-dryrun.mjs — a REAL dyno pass over the live Auctus pipeline, dry-run.
 *
 *   1. Reads the live kanban (areas/auctus/lambo/deals.json).
 *   2. Filters to the outbound window — the first two stages only — using the
 *      SAME canonical filter the UI and the dyno contract use (outbound-window.mjs).
 *   3. Runs the SHARED outbound engine (lib/outbound-engine.mjs) over each
 *      in-window lead — the same verified/blocked/route logic the UI and the Run
 *      Dyno API use, so all three agree byte-for-byte.
 *   4. Writes the routing snapshot (incl. per_lead verdicts) to
 *      areas/auctus/bmw/outbound.json.
 *
 * DRY-RUN: sends NOTHING and moves NO cards — it only reads the board and writes
 * dyno's routing snapshot. The gate is heuristic (deal channels/qual/notes); it
 * does NO live deliverability/identity/consent verification — that's flagged in
 * the snapshot's `_engine.note`, not faked.
 *
 * Run:  node scripts/dyno-dryrun.mjs            (writes outbound.json)
 *       node scripts/dyno-dryrun.mjs --no-write (print only)
 *       node scripts/dyno-dryrun.mjs --force    (rewrite even if unchanged)
 */
import { fileURLToPath } from "node:url";
import { dirname, join, resolve } from "node:path";
import { readFileSync, writeFileSync } from "node:fs";
import { leadsInOutboundWindow, outboundWindowStages } from "../lib/outbound-window.mjs";
import { buildOutboundSnapshot } from "../lib/outbound-engine.mjs";

const __dirname = dirname(fileURLToPath(import.meta.url));
// scripts/ -> apps/web -> apps -> jarvis-ui -> JARVIS (vault root).
const VAULT = process.env.JARVIS_VAULT_PATH || resolve(__dirname, "..", "..", "..", "..");
const DEALS_PATH = join(VAULT, "areas/auctus/lambo/deals.json");
const OUT_PATH = join(VAULT, "areas/auctus/bmw/outbound.json");
const WRITE = !process.argv.includes("--no-write");

// First two stages of PIPELINES.auctus.stages (config/pipelines.ts), as a literal
// mirror so this script needs no TS import — run through the canonical function.
const WINDOW_KEYS = outboundWindowStages([{ key: "sourced" }, { key: "contacted" }]);

function main() {
  let dealsFile;
  try {
    dealsFile = JSON.parse(readFileSync(DEALS_PATH, "utf8"));
  } catch (e) {
    console.error(`dyno dry-run: cannot read ${DEALS_PATH}: ${(e && e.message) || e}`);
    process.exit(1);
  }
  const deals = Array.isArray(dealsFile.deals) ? dealsFile.deals : [];
  const window = leadsInOutboundWindow(deals, WINDOW_KEYS);
  // lambo owns every reply: a replied lead has left the outbound window.
  const handedToLambo = deals.filter((d) => d && d.stage === "replied").length;

  const snapshot = { updated: new Date().toISOString(), ...buildOutboundSnapshot(window, WINDOW_KEYS, handedToLambo) };

  // ── report ────────────────────────────────────────────────────────────────
  console.log(`\ndyno dry-run — Auctus outbound window (stages: ${WINDOW_KEYS.join(", ")})`);
  console.log(`  leads in window : ${window.length}  (of ${deals.length} total deals)`);
  console.log(`  verified        : ${snapshot.verified}`);
  console.log(`  blocked         : ${snapshot.blocked}`);
  console.log(`  → lambo (replied): ${handedToLambo}`);
  console.log(`  routed →`);
  for (const ch of ["cruise", "apex", "paddock", "spark"]) {
    console.log(`    ${ch.padEnd(7)}: ${snapshot.routed[ch].count}`);
  }
  console.log(`  blocked reasons →`);
  for (const [r, n] of Object.entries(snapshot._engine.blocked_reasons).sort((a, b) => b[1] - a[1])) {
    console.log(`    ${String(r).padEnd(12)}: ${n}`);
  }

  if (!WRITE) {
    console.log(`\n  --no-write: nothing written.\n`);
    return;
  }
  // Change-detection: ignore `updated` so a 24/7 cron doesn't churn the file when
  // nothing on the board moved.
  const stable = (o) => {
    const { updated, ...rest } = o;
    void updated;
    return JSON.stringify(rest);
  };
  let changed = true;
  try {
    changed = stable(JSON.parse(readFileSync(OUT_PATH, "utf8"))) !== stable(snapshot);
  } catch {
    changed = true;
  }
  if (changed || process.argv.includes("--force")) {
    writeFileSync(OUT_PATH, JSON.stringify(snapshot, null, 2) + "\n", "utf8");
    console.log(`\n  wrote ${OUT_PATH}\n`);
  } else {
    console.log(`\n  unchanged since last run — not rewritten (use --force to override).\n`);
  }
}

main();

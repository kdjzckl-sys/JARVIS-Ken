// Spend guard. spend.log = JSONL, append-only (contracts/queue.md section 7).
// Every paid call goes through guardedSpend(): precheck BEFORE the call, append AFTER it.
import fs from "node:fs";
import path from "node:path";
import { SPEND_LOG, etNow } from "./common.mjs";

export const CAP_TOTAL_USD = 150.0;        // launch-week cap
export const CAP_WINDOW_END = "2026-11-12T00:00:00-05:00";
export const CAP_REEL_USD = 3.0;           // shorts ceiling incl. retries

export function readSpend() {
  let txt = "";
  try { txt = fs.readFileSync(SPEND_LOG, "utf8"); } catch { return []; }
  const rows = [];
  for (const line of txt.split(/\r?\n/)) {
    if (!line.trim()) continue;
    try { rows.push(JSON.parse(line)); } catch { /* skip a torn line */ }
  }
  return rows;
}

export function totalUsd(rows = readSpend()) {
  const end = Date.parse(CAP_WINDOW_END);
  return rows.filter((r) => Date.parse(r.ts) < end).reduce((a, r) => a + (Number(r.usd) || 0), 0);
}

export function reelUsd(reelId, rows = readSpend()) {
  return rows.filter((r) => r.reel_id === reelId).reduce((a, r) => a + (Number(r.usd) || 0), 0);
}

/** Throws with a plain reason if spending `estUsd` more would break either cap. */
export function precheck(reelId, estUsd, { reelCap = CAP_REEL_USD } = {}) {
  // Fail closed (Ultron P1): past the cap window totalUsd() stops counting, so no total cap would apply.
  // Paid calls stay refused until a new decision sets a new window and cap here.
  if (estUsd > 0 && Date.now() >= Date.parse(CAP_WINDOW_END))
    throw new Error(`SPEND GUARD: cap window ended ${CAP_WINDOW_END}; paid calls refused until a new cap window is ratified`);
  // Kill switches (queue.md s3 "any -> held"): PAUSE or PAUSE.spend stops all paid generation.
  for (const k of ["PAUSE", "PAUSE.spend"]) if (estUsd > 0 && fs.existsSync(path.join(path.dirname(SPEND_LOG), "queue", k)))
    throw new Error(`SPEND GUARD: queue/${k} present; paid generation paused`);
  const rows = readSpend();
  const total = totalUsd(rows);
  const reel = reelUsd(reelId, rows);
  const isTest = /^abr-test-/.test(reelId);
  if (total + estUsd > CAP_TOTAL_USD + 1e-9)
    throw new Error(`SPEND GUARD: total $${total.toFixed(2)} + est $${estUsd.toFixed(2)} would exceed the $${CAP_TOTAL_USD} launch-week cap`);
  if (!isTest && reel + estUsd > reelCap + 1e-9)
    throw new Error(`SPEND GUARD: ${reelId} $${reel.toFixed(2)} + est $${estUsd.toFixed(2)} would exceed the $${reelCap.toFixed(2)} per-reel ceiling`);
  return { total, reel };
}

export function appendSpend(row) {
  const full = { ts: etNow(), ...row };
  fs.appendFileSync(SPEND_LOG, JSON.stringify(full) + "\n");
  return full;
}

/**
 * Run a paid call under the guard.
 *   fn() must resolve to { usd, request_id, units, ...rest }. The row is appended even for $0 free-tier
 *   calls only if `logZero` is set (free calls are not spend).
 */
export async function guardedSpend({ reelId, vendor, model, purpose, estUsd }, fn) {
  precheck(reelId, estUsd);
  let res;
  try {
    res = await fn();
  } catch (err) {
    // A vendor that billed and then failed still costs money: adapters set err.usd / err.request_id.
    if (Number(err?.usd) > 0) appendSpend({ vendor, model, reel_id: reelId, purpose: `${purpose}:failed`, units: err.units ?? "", usd: Number(Number(err.usd).toFixed(4)), request_id: err.request_id ?? null });
    throw err;
  }
  const usd = Number(res.usd ?? estUsd) || 0;
  if (usd > 0) {
    appendSpend({ vendor: res.provider ?? vendor, model: res.model ?? model, reel_id: reelId, purpose, units: res.units ?? "", usd: Number(usd.toFixed(4)), request_id: res.request_id ?? null });
  }
  return res;
}

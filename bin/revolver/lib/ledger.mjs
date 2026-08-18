/**
 * The revolver ledger.
 *
 * `runtime/agent-usage.log` answers "what did Claude cost." This answers "what
 * did Claude NOT cost, because a chamber took the call instead" - and, equally
 * important, "which calls the guard refused to let out."
 *
 * Append-only JSONL. One line per attempt, including blocked and failed ones.
 * A ledger that only records successes cannot tell you the pool is dying.
 *
 * The saving figure is an ESTIMATE and is labelled as one everywhere it is
 * shown. It prices the tokens actually used against the Claude route the
 * council named as this route's equivalent (chambers.json -> claude_equivalent,
 * priced from routing/catalog.json). It is not a measurement of a Claude call
 * that was never made, and it must never be reported as one.
 */

import fs from 'node:fs';
import path from 'node:path';
import { REPO_ROOT } from './keys.mjs';

export const LEDGER_DIR = path.join(REPO_ROOT, 'runtime', 'revolver');
export const LEDGER_FILE = path.join(LEDGER_DIR, 'usage.jsonl');

/** Load Claude prices from the routing catalog so there is one price table. */
export function claudePrices() {
  try {
    const raw = fs.readFileSync(path.join(REPO_ROOT, 'routing', 'catalog.json'), 'utf8');
    const cat = JSON.parse(raw);
    const out = {};
    for (const [name, spec] of Object.entries(cat.routes || {})) {
      if (spec && typeof spec === 'object' && typeof spec.in_per_mtok === 'number') {
        out[name] = { in: spec.in_per_mtok, out: spec.out_per_mtok };
      }
    }
    return out;
  } catch {
    return {};
  }
}

/**
 * Estimated USD the equivalent Claude call would have cost for the same token
 * counts. Returns null when the price table or the token counts are missing -
 * an unknown saving is reported as unknown, never as zero and never as a guess.
 */
export function estimateAvoidedUsd(claudeEquivalent, inTok, outTok) {
  const p = claudePrices()[claudeEquivalent];
  if (!p || typeof inTok !== 'number' || typeof outTok !== 'number') return null;
  return +(((inTok / 1e6) * p.in + (outTok / 1e6) * p.out).toFixed(6));
}

export function append(row) {
  fs.mkdirSync(LEDGER_DIR, { recursive: true });
  const line = JSON.stringify({ ts: new Date().toISOString(), ...row });
  fs.appendFileSync(LEDGER_FILE, line + '\n', { encoding: 'utf8' });
}

export function read({ sinceDays = 30 } = {}) {
  let raw;
  try {
    raw = fs.readFileSync(LEDGER_FILE, 'utf8');
  } catch {
    return [];
  }
  const cutoff = Date.now() - sinceDays * 24 * 60 * 60 * 1000;
  const rows = [];
  for (const line of raw.split(/\r?\n/)) {
    if (!line.trim()) continue;
    try {
      const r = JSON.parse(line);
      if (Date.parse(r.ts) >= cutoff) rows.push(r);
    } catch { /* a torn line is skipped, never fatal */ }
  }
  return rows;
}

export function summarize(rows) {
  const byChamber = {};
  let ok = 0, failed = 0, blocked = 0, avoided = 0, avoidedUnknown = 0;
  for (const r of rows) {
    if (r.outcome === 'ok') ok++;
    else if (r.outcome === 'blocked') blocked++;
    else failed++;

    const id = r.chamber || '(none)';
    byChamber[id] = byChamber[id] || { ok: 0, fail: 0, blocked: 0, avoidedUsd: 0, ms: [] };
    if (r.outcome === 'ok') {
      byChamber[id].ok++;
      if (typeof r.ms === 'number') byChamber[id].ms.push(r.ms);
      if (typeof r.avoidedUsd === 'number') { byChamber[id].avoidedUsd += r.avoidedUsd; avoided += r.avoidedUsd; }
      else avoidedUnknown++;
    } else if (r.outcome === 'blocked') byChamber[id].blocked++;
    else byChamber[id].fail++;
  }
  for (const v of Object.values(byChamber)) {
    v.medianMs = v.ms.length ? v.ms.slice().sort((a, b) => a - b)[Math.floor(v.ms.length / 2)] : null;
    delete v.ms;
    v.avoidedUsd = +v.avoidedUsd.toFixed(4);
  }
  return { calls: rows.length, ok, failed, blocked, estAvoidedUsd: +avoided.toFixed(4), avoidedUnknown, byChamber };
}

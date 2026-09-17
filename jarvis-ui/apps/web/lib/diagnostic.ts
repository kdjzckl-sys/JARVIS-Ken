import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

/**
 * Read side of the Cycle Diagnostic prospect sidecar
 * (`areas/auctus/gaas/prospects.json`, written by `os/auctus/gaas/prospect_gate.py`).
 *
 * Same decision, and the same reason, as the bosch enrichment sidecar: the gate
 * never writes `deals.json`. That store is lambo's, and a derived tier written
 * into it becomes a fact nobody can retract — it would also freeze bmw's next
 * pass. So the tier is computed out-of-band and joined here at read time. This
 * module is the ONLY path from a computed tier to the console; without it the
 * sidecar is a file nothing reads, which is the shape of the enricher-never-
 * fired bug this pipeline has already hit once.
 *
 * WHAT THE TIERS MEAN, AND WHY UNKNOWN IS THE BIG ONE
 *   PASS    — evidence the firm opens enough opportunities to fit a curve.
 *   LIKELY  — a multi-office footprint. Volume INFERRED, never stated.
 *   UNKNOWN — no size signal in the record at all. This is 433 of 488 firms,
 *             and it is the honest state of the book rather than a gap in the
 *             gate: only three records in the entire store mention a
 *             transaction count. It is a CALL QUEUE, not a reject pile.
 *   FAIL    — explicit evidence the firm is too small, or said so on a call.
 *
 * `evidence: "asked"` means a human answered discovery question 2 on a call.
 * That outranks everything parsed out of a note, including a parse that
 * disagrees, and it is the only mechanism that drains UNKNOWN.
 */

export type DiagnosticTier = "PASS" | "LIKELY" | "UNKNOWN" | "FAIL";
export type DiagnosticEvidence = "asked" | "parsed";

export interface DiagnosticFit {
  tier: DiagnosticTier;
  why: string;
  evidence: DiagnosticEvidence;
  /** ET date the discovery question was answered, when it was. */
  askedOn?: string;
  /** Opportunities opened last year, only ever present when `evidence` is "asked". */
  opportunities?: number;
  agents?: number;
  offices?: number;
  headcount?: number;
  transactions?: number;
}

const TIERS: ReadonlySet<string> = new Set(["PASS", "LIKELY", "UNKNOWN", "FAIL"]);

function num(v: unknown): number | undefined {
  return typeof v === "number" && Number.isFinite(v) ? v : undefined;
}

/**
 * Returns deal id -> diagnostic fit. Never throws: a missing or malformed
 * sidecar means "the gate has not run", which must degrade to a console with no
 * tier badges rather than taking the call queue down. A tier is a sorting aid;
 * the phone still works without it.
 */
export async function readDiagnosticFit(): Promise<Map<string, DiagnosticFit>> {
  const out = new Map<string, DiagnosticFit>();
  const abs = path.join(getVaultPath(), "areas/auctus/gaas/prospects.json");
  let raw: string;
  try {
    raw = await fs.readFile(abs, "utf8");
  } catch {
    return out;
  }
  let doc: { firms?: Record<string, Record<string, unknown>> };
  try {
    // Tolerate a BOM — a PowerShell-written store has broken a parse here
    // before and silently emptied a field.
    doc = JSON.parse(raw.replace(/^﻿/, ""));
  } catch {
    return out;
  }
  for (const [id, rec] of Object.entries(doc.firms || {})) {
    if (!rec || typeof rec !== "object") continue;
    const tier = String(rec.tier || "");
    if (!TIERS.has(tier)) continue;
    // An unrecognised evidence value must read as the weaker of the two. A
    // typo that silently promoted a guess to "asked" would put a firm nobody
    // has spoken to at the top of the call order.
    const evidence: DiagnosticEvidence = rec.evidence === "asked" ? "asked" : "parsed";
    out.set(id, {
      tier: tier as DiagnosticTier,
      why: typeof rec.why === "string" ? rec.why : "",
      evidence,
      askedOn: typeof rec.asked_on === "string" ? rec.asked_on : undefined,
      opportunities: evidence === "asked" ? num(rec.opportunities) : undefined,
      agents: num(rec.agents),
      offices: num(rec.offices),
      headcount: num(rec.headcount),
      transactions: num(rec.transactions),
    });
  }
  return out;
}

/**
 * Call order within the diagnostic view. PASS before LIKELY before UNKNOWN,
 * FAIL last and never in the default cold queue.
 *
 * A firm that ANSWERED outranks an equal-tier firm that was guessed at, because
 * one is a worked record and the other is an inference waiting to be checked.
 */
export function diagnosticRank(fit: DiagnosticFit | undefined): number {
  if (!fit) return 0;
  const base = { PASS: 3000, LIKELY: 2000, UNKNOWN: 1000, FAIL: 0 }[fit.tier];
  return base + (fit.evidence === "asked" ? 500 : 0);
}

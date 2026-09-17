/**
 * Types and pure formatting for the Rate Exposure Diagnostic.
 *
 * CLIENT-SAFE BY CONSTRUCTION -- no node imports, no @/lib/vault, nothing that
 * touches a filesystem. The reader lives in lib/rates.ts.
 *
 * This split is deliberate and load-bearing: on 2026-09-17 a server-only module
 * reached a client component through a shared import, `next build` failed with
 * UnhandledSchemeError, and both `tsc --noEmit` and per-file eslint stayed
 * green while the cockpit served pre-break bytes for an hour. Keep Node out of
 * this file.
 */

export interface ScenarioRow {
  outcome: string;
  move_bp: number;
  annual_cost: number;
  probability: number | null;
}

export interface Exposure {
  as_of: string;
  total_debt: number;
  floating_debt: number;
  exposed_12m: number;
  floating_share: number;
  rows: ScenarioRow[];
  expected_annual_cost: number | null;
  worst_case: number;
  best_case: number;
  spread: number;
  unparsed_count: number;
  capped_facilities: number;
  uncapped_floating: number;
}

export interface GateView {
  open: boolean;
  reason: string;
  caveats: string[];
  headline_direction: number | null;
  move_direction: number | null;
  momentum_baseline: number | null;
  /**
   * The free 1y-minus-fed-funds spread, measured on the same move rows.
   * The most important number on the page: it is what the client can get for
   * nothing, and on the 2026-09-17 record it beats the engine 91.7% to 65.3%.
   * Carried from the gate so the page never hardcodes it.
   */
  curve_on_moves: number | null;
  always_hold: number | null;
  edge_vs_momentum: number | null;
  n_meetings: number | null;
  n_moves: number | null;
  scored_from: string | null;
  scored_to: string | null;
  has_real_market_baseline: boolean;
}

/**
 * Something we supplied that the client's schedule did not. Computed once, in
 * exposure.assumptions(), and read by BOTH the markdown deliverable and this
 * page — because report.py disclosed these and the page did not, which showed
 * "repricing inside 12mo" as a measured fact when it is a default of 1.0.
 */
export interface Assumption {
  field: string;
  assumed: string;
  affects: string;
  n: number;
  why: string;
}

export interface Diagnostic {
  banner: string | null;
  synthetic: boolean;
  exposure: Exposure;
  assumptions: Assumption[];
  probabilities: Record<string, number> | null;
  probabilities_unavailable: string | null;
  gate: GateView;
  scope_note: string;
}

export function usd(n: number, sign = false): string {
  const s = Math.abs(n) >= 1000
    ? Math.round(Math.abs(n)).toLocaleString("en-US")
    : Math.abs(n).toFixed(0);
  const p = n < 0 ? "-$" : sign && n > 0 ? "+$" : "$";
  return p + s;
}

export function pct(n: number, digits = 0): string {
  return (100 * n).toFixed(digits) + "%";
}

export function bp(n: number): string {
  return (n > 0 ? "+" : "") + n.toFixed(0) + "bp";
}

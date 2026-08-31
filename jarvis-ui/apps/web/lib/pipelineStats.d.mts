/**
 * Types for the shared pipeline-metrics core. Implementation is .mjs so the
 * plain node test runner can load it directly (see pipelineStats.test.mjs).
 */
export interface PipelineStats {
  /** Non-terminal, not disqualified — the live book. NOT the dialable count. */
  open: number;
  hot: number;
  warm: number;
  /** next_touch strictly before `today` — callbacks already late. */
  overdue: number;
  dueToday: number;
  /** Deals carrying an explicit red/green manual flag. */
  flagged: number;
  pipelineAcv: number;
  /** Every deal in the file, including terminal and disqualified. */
  total: number;
}

/**
 * The only fields the metrics read. Declared structurally rather than as
 * `Record<string, unknown>` so `Deal` (an interface, so no index signature)
 * satisfies it — and so this file states exactly what the calculation depends
 * on, which is the point of having it.
 */
export interface StatLead {
  stage?: string;
  /** Derived on read (lib/segment.ts) — `corporate` is hidden by both surfaces. */
  segment?: string;
  next_touch?: string;
  priority?: string | null;
  acv?: number | null;
  qual?: { disqualified?: boolean; band?: string } | null;
}

export declare function stageTotals(
  deals: StatLead[],
  config: { stages: ReadonlyArray<{ key: string }> },
  opts?: { includeCorporate?: boolean },
): Record<string, number>;

export declare function pipelineStats(
  file: { deals: StatLead[] },
  // `terminal` is a truthy MARKER, not a boolean — StageDef types it as
  // "won" | "lost". Read for truthiness only, exactly as the board always did.
  config: { stages: ReadonlyArray<{ key: string; terminal?: unknown }> },
  today: string,
): PipelineStats;

/**
 * Compact money for a SUM — `$1.3M` / `$25k` / `$850` / `$0`.
 *
 * Accepts null/undefined/NaN because every caller reads it off an aggregate
 * that can legitimately be absent on an empty book, and `$undefined` on a
 * header is a worse failure than a `$0` that is honestly zero.
 *
 * Not for a single deal's ACV — a card shows the exact figure.
 */
export declare function fmtMoney(n: number | null | undefined): string;

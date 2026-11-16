/**
 * Types for the shared lead comparator. The implementation is .mjs so the plain
 * node test runner can load it directly (see leadOrder.test.mjs); this file is
 * what lets dialer.ts and PipelineBoard.tsx consume it without an implicit
 * `any`.
 */
export interface OrderableLead {
  title?: string;
  stage?: string;
  next_touch?: string;
  priority?: string | null;
  qual?: { disqualified?: boolean; score?: number } | null;
  /** Read by the focus-market tier (lib/market.mjs stateOf). */
  hq_state?: string;
  notes?: string;
}

export interface OrderContext<T> {
  hasPhone: (d: T) => boolean;
  attemptsOf: (d: T) => number;
  rankOf: (d: T) => number;
  /** Open-today rank (lib/openToday.mjs), lower first. Omit for the old order. */
  openRankOf?: (d: T) => number;
  /** Focus-market rank, 0 first. Defaults to lib/market.mjs focusRank. */
  focusOf?: (d: T) => number;
}

export declare const PRIORITY_RANK: Record<string, number>;
export declare const PRIORITY_UNSET: number;
export declare const QUAL_LED_STAGES: Set<string>;
export declare function priorityRankOf(p: string | null | undefined): number;
export declare function compareLeads<T extends OrderableLead>(
  a: T,
  b: T,
  ctx: OrderContext<T>,
): number;
export declare function sortLeads<T extends OrderableLead>(leads: T[], ctx: OrderContext<T>): T[];

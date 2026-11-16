/** Types for lib/market.mjs (focus market + per-lead calling clock). */
export interface MarketLead {
  hq_state?: unknown;
  notes?: unknown;
}

export interface LeadWindow {
  hour: number;
  minute: number;
  callable: boolean;
  polite: boolean;
  reason: string;
  /** "1:05 PM PT" in the lead's primary zone. */
  local: string;
  tz: string;
}

export declare const FOCUS_STATES: Set<string>;
export declare const US_STATES: Set<string>;
export declare const CA_AREA_CODES: Set<string>;
export declare const ET: string;
export declare const PT: string;
export declare const HARD: { open: number; close: number };
export declare const SOFT: { open: number; close: number };
export declare function stateOf(lead: MarketLead | null | undefined): string;
export declare function zoneOfState(st: string): string;
export declare function phoneZone(phone: unknown): string;
export declare function leadZones(lead: MarketLead | null | undefined, phone?: unknown): string[];
export declare function focusRank(lead: MarketLead | null | undefined): number;
export declare function zoneAbbr(tz: string): string;
export declare function localClock(
  tz: string,
  now?: Date,
): { hour: number; minute: number; min: number; weekday: string };
export declare function windowFor(zones: string[], now?: Date): LeadWindow;

/** Types for lib/dmReach.mjs (implementation is .mjs so `node --test` loads it; see dmReach.test.mjs). */
export type LineType =
  | "extension" | "direct" | "verified" | "unverified" | "guessed" | "main-line" | "shared" | "toll-free";

export interface DmReach {
  line: LineType;
  segment: string;
  pAnswer: number;
  pDm: number;
  /** pAnswer x pDm: expected decision-maker conversations per dial. The DM-first sort key. */
  pReach: number;
  basis: "prior" | "blended" | "observed";
  n: number;
  why: string[];
}

export interface TapeRow {
  date?: string;
  company?: string;
  disposition?: string;
  gk_outcome?: string;
  segment?: string;
  evidence?: string;
}

export interface Bucket {
  dials: number;
  human: number;
  dm: number;
  gk: number;
}

export interface DmModel {
  line: Record<string, Bucket>;
  seg: Record<string, Bucket>;
  all: Bucket;
  byLead: Map<string, Bucket & { ownVm: number; last: string }>;
  rows: number;
}

export interface LineInput {
  tollFree?: boolean;
  shared?: boolean;
  ext?: boolean;
  confidence?: string;
  notes?: string;
  subtitle?: string;
}

export interface ScorableLead {
  title: string;
  subtitle?: string;
  notes?: string;
  phoneConfidence?: string;
  phoneExt?: string;
  tollFree?: boolean;
  sharesNumberWith?: string[];
  priority?: string | null;
  openToday?: { s: string } | null;
  callback?: { status: string | null; label: string } | null;
  dmReach?: DmReach;
  /** lib/market.mjs: clocks that govern the call; outside its local window a row ranks "Closed now". */
  zones?: string[];
  /** In the focus market (CA): leads the DM-first view while callable. */
  focus?: boolean;
}

export declare const K: number;
export declare const LINE: Record<LineType, { answer: number; dm: number; label: string }>;
export declare const DM_TIER_LABEL: string[];
export declare function lineTypeOf(x: LineInput): LineType;
export declare function dealLineInput(deal: {
  channels?: { phone?: string; phone_verified?: boolean } | null;
  notes?: string;
  subtitle?: string;
}): LineInput;
export declare function segmentOf(title: string, subtitle?: string, notes?: string): string;
export declare function outcomeOf(row: TapeRow): "dm" | "gk" | "human" | "none" | null;
export declare function buildModel(
  rows: TapeRow[],
  leadOf?: (company: string | undefined) => { line: LineType; segment: string } | null,
): DmModel;
export declare function scoreLead(lead: ScorableLead, model: DmModel, now: { min: number; weekday: number }): DmReach;
export declare function dmTier(lead: ScorableLead): number;
export declare function orderDmFirst<T extends ScorableLead>(rows: T[], now?: Date): T[];

/**
 * Types for the pure call-tally core. The implementation is .mjs so the plain
 * node test runner can load it directly (see callTally.test.mjs); this file is
 * what lets deals.ts consume it without an implicit `any`.
 */
export interface CallTally {
  dials: number;
  connects: number;
  meetings: number;
  byDisposition: Record<string, number>;
  date: string;
}

export declare const CONNECTED_DISPOSITIONS: Set<string>;
export declare function dispositionOf(note: unknown): string;
export declare function parseCsvLine(line: string): string[];
export declare function emptyTally(date: string): CallTally;
export declare function tallyCalls(text: string, date: string): CallTally;
